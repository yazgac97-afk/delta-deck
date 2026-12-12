package com.yazgac.deltadeck;

import android.content.Context;
import android.content.SharedPreferences;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.Base64;

import com.getcapacitor.JSArray;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

/**
 * Native side of the Delta Deck AI assistant on Android.
 * The Anthropic API key is encrypted with an AES-GCM key held in the Android Keystore and is only ever
 * read here, on the native side, to make the HTTPS request. It is never returned to the web layer,
 * and app data is excluded from cloud backup and device transfer (see data_extraction_rules.xml).
 */
@CapacitorPlugin(name = "DeltaAI")
public class DeltaAIPlugin extends Plugin {
    private static final String API_URL = "https://api.anthropic.com/v1/messages";
    private static final String MODELS_URL = "https://api.anthropic.com/v1/models?limit=100";
    private static final String KS_ALIAS = "deltadeck_ai_key";
    private static final String PREFS = "deltadeck_ai";
    private final Map<String, HttpURLConnection> running = new ConcurrentHashMap<>();

    // ---------- key storage ----------
    private SecretKey secretKey() throws Exception {
        KeyStore ks = KeyStore.getInstance("AndroidKeyStore");
        ks.load(null);
        if (ks.containsAlias(KS_ALIAS)) return ((KeyStore.SecretKeyEntry) ks.getEntry(KS_ALIAS, null)).getSecretKey();
        KeyGenerator kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
        kg.init(new KeyGenParameterSpec.Builder(KS_ALIAS, KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256)
                .build());
        return kg.generateKey();
    }

    private SharedPreferences prefs() {
        return getContext().getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    private void writeKey(String key) throws Exception {
        if (key == null || key.isEmpty()) { prefs().edit().clear().apply(); return; }
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(Cipher.ENCRYPT_MODE, secretKey());
        byte[] ct = c.doFinal(key.getBytes(StandardCharsets.UTF_8));
        prefs().edit()
                .putString("iv", Base64.encodeToString(c.getIV(), Base64.NO_WRAP))
                .putString("ct", Base64.encodeToString(ct, Base64.NO_WRAP))
                .apply();
    }

    private String readKey() {
        try {
            String iv = prefs().getString("iv", null), ct = prefs().getString("ct", null);
            if (iv == null || ct == null) return null;
            Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
            c.init(Cipher.DECRYPT_MODE, secretKey(), new GCMParameterSpec(128, Base64.decode(iv, Base64.NO_WRAP)));
            return new String(c.doFinal(Base64.decode(ct, Base64.NO_WRAP)), StandardCharsets.UTF_8);
        } catch (Exception e) {
            return null;
        }
    }

    private JSObject status() {
        String k = readKey();
        JSObject o = new JSObject();
        o.put("has", k != null);
        if (k != null && k.length() >= 4) o.put("tail", k.substring(k.length() - 4));
        return o;
    }

    @PluginMethod
    public void keyStatus(PluginCall call) { call.resolve(status()); }

    @PluginMethod
    public void setKey(PluginCall call) {
        try { writeKey(call.getString("key", "").trim()); call.resolve(status()); }
        catch (Exception e) { call.reject("Could not store the key: " + e.getMessage()); }
    }

    @PluginMethod
    public void abort(PluginCall call) {
        HttpURLConnection c = running.remove(call.getString("id", ""));
        if (c != null) c.disconnect();
        call.resolve();
    }

    @PluginMethod
    public void models(PluginCall call) {
        final String key = readKey();
        if (key == null) { JSObject o = new JSObject(); o.put("models", new JSArray()); call.resolve(o); return; }
        new Thread(() -> {
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(MODELS_URL).openConnection();
                c.setRequestProperty("x-api-key", key);
                c.setRequestProperty("anthropic-version", "2023-06-01");
                c.setConnectTimeout(20000);
                c.setReadTimeout(30000);
                int code = c.getResponseCode();
                String body = readAll(code >= 400 ? c.getErrorStream() : c.getInputStream());
                if (code >= 400) { call.reject("HTTP " + code); return; }
                JSONArray data = new JSONObject(body).optJSONArray("data");
                JSArray out = new JSArray();
                if (data != null) for (int i = 0; i < data.length(); i++) {
                    JSONObject m = data.getJSONObject(i);
                    JSObject x = new JSObject();
                    x.put("id", m.optString("id"));
                    x.put("display_name", m.optString("display_name", m.optString("id")));
                    out.put(x);
                }
                JSObject o = new JSObject(); o.put("models", out); call.resolve(o);
            } catch (Exception e) { call.reject(String.valueOf(e.getMessage())); }
        }).start();
    }

    private void emit(String id, String type, Object data) {
        JSObject m = new JSObject();
        m.put("id", id);
        m.put("type", type);
        m.put("data", data);
        notifyListeners("aiEvent", m);
    }

    @PluginMethod
    public void start(PluginCall call) {
        final String id = call.getString("id", "");
        final String bodyText = call.getString("body", "{}");
        final String key = readKey();
        call.resolve();
        if (key == null) { JSObject d = new JSObject(); d.put("code", "nokey"); emit(id, "error", d); return; }
        new Thread(() -> {
            HttpURLConnection c = null;
            try {
                JSONObject body = new JSONObject(bodyText);
                body.put("stream", true);
                c = (HttpURLConnection) new URL(API_URL).openConnection();
                running.put(id, c);
                c.setRequestMethod("POST");
                c.setDoOutput(true);
                c.setConnectTimeout(20000);
                c.setReadTimeout(120000);
                c.setRequestProperty("content-type", "application/json");
                c.setRequestProperty("x-api-key", key);
                c.setRequestProperty("anthropic-version", "2023-06-01");
                try (OutputStream os = c.getOutputStream()) { os.write(body.toString().getBytes(StandardCharsets.UTF_8)); }
                int code = c.getResponseCode();
                if (code >= 400) {
                    String err = readAll(c.getErrorStream());
                    String msg = "";
                    try { msg = new JSONObject(err).getJSONObject("error").optString("message"); } catch (Exception ignored) { }
                    JSObject d = new JSObject(); d.put("status", code); d.put("message", msg);
                    emit(id, "error", d);
                    return;
                }
                BufferedReader r = new BufferedReader(new InputStreamReader(c.getInputStream(), StandardCharsets.UTF_8));
                String line;
                StringBuilder data = new StringBuilder();
                while ((line = r.readLine()) != null) {
                    if (line.startsWith("data:")) { data.append(line.substring(5).trim()); continue; }
                    if (line.isEmpty() && data.length() > 0) { handle(id, data.toString()); data.setLength(0); }
                }
                if (data.length() > 0) handle(id, data.toString());
                emit(id, "done", new JSObject());
            } catch (Exception e) {
                boolean aborted = !running.containsKey(id);
                JSObject d = new JSObject(); d.put("aborted", aborted); d.put("message", aborted ? "aborted" : String.valueOf(e.getMessage()));
                emit(id, "error", d);
            } finally {
                running.remove(id);
                if (c != null) c.disconnect();
            }
        }).start();
    }

    private void handle(String id, String json) {
        try {
            JSONObject ev = new JSONObject(json);
            String type = ev.optString("type");
            if ("content_block_start".equals(type)) {
                JSONObject b = ev.optJSONObject("content_block");
                if (b == null) return;
                if ("server_tool_use".equals(b.optString("type"))) {
                    JSONObject in = b.optJSONObject("input");
                    emit(id, "search", in != null ? in.optString("query", "") : "");
                } else if ("web_search_tool_result".equals(b.optString("type"))) {
                    JSONArray arr = b.optJSONArray("content");
                    JSArray out = new JSArray();
                    if (arr != null) for (int i = 0; i < arr.length(); i++) {
                        JSONObject x = arr.optJSONObject(i);
                        if (x != null && x.has("url")) { JSObject s = new JSObject(); s.put("url", x.optString("url")); s.put("title", x.optString("title")); out.put(s); }
                    }
                    emit(id, "results", out);
                }
            } else if ("content_block_delta".equals(type)) {
                JSONObject d = ev.optJSONObject("delta");
                if (d == null) return;
                if ("text_delta".equals(d.optString("type"))) emit(id, "text", d.optString("text"));
                else if ("citations_delta".equals(d.optString("type"))) {
                    JSONObject ct = d.optJSONObject("citation");
                    if (ct != null && ct.has("url")) { JSObject s = new JSObject(); s.put("url", ct.optString("url")); s.put("title", ct.optString("title")); emit(id, "cite", s); }
                }
            } else if ("message_delta".equals(type)) {
                JSONObject d = ev.optJSONObject("delta");
                if (d != null && d.has("stop_reason") && !d.isNull("stop_reason")) emit(id, "stop", d.optString("stop_reason"));
            } else if ("error".equals(type)) {
                JSONObject e = ev.optJSONObject("error");
                JSObject d = new JSObject(); d.put("message", e != null ? e.optString("message") : "stream error");
                emit(id, "error", d);
            }
        } catch (Exception ignored) { }
    }

    private static String readAll(InputStream in) throws Exception {
        if (in == null) return "";
        StringBuilder sb = new StringBuilder();
        try (BufferedReader r = new BufferedReader(new InputStreamReader(in, StandardCharsets.UTF_8))) {
            String l;
            while ((l = r.readLine()) != null) sb.append(l).append('\n');
        }
        return sb.toString();
    }
}
