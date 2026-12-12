"""Android emulator acceptance run (used by the release workflow).
Clean install in airplane mode → launch → Today → Start Study → Reveal → Good → screenshots →
in-place upgrade to a higher versionCode → relaunch → confirm the graded card survived.
Usage: python3 emulator_test.py <apk_v1> <apk_v2> <out_dir> <label>"""
import re, subprocess, sys, time, xml.etree.ElementTree as ET
from pathlib import Path

APK1, APK2, OUT, LABEL = sys.argv[1], sys.argv[2], Path(sys.argv[3]), sys.argv[4]
PKG = "com.yazgac.deltadeck"
OUT.mkdir(parents=True, exist_ok=True)
log = []

def adb(*a, check=True):
    r = subprocess.run(["adb", *a], capture_output=True, text=True)
    if check and r.returncode:
        raise SystemExit(f"adb {' '.join(a)} failed: {r.stderr}")
    return r.stdout

def shot(name):
    time.sleep(3)  # give the (software-rendered) WebView time to paint before capturing
    with open(OUT / f"{LABEL}_{name}.png", "wb") as f:
        f.write(subprocess.run(["adb", "exec-out", "screencap", "-p"], capture_output=True).stdout)

def nodes():
    adb("shell", "uiautomator", "dump", "/sdcard/ui.xml", check=False)
    xml = adb("shell", "cat", "/sdcard/ui.xml", check=False)
    try:
        root = ET.fromstring(xml[xml.index("<?xml"):] if "<?xml" in xml else xml)
    except Exception:
        return []
    out = []
    for n in root.iter("node"):
        t = (n.get("text") or "") + " " + (n.get("content-desc") or "")
        b = re.findall(r"\d+", n.get("bounds") or "")
        if len(b) == 4:
            out.append((t.strip(), [int(x) for x in b]))
    return out

def dismiss_system_dialogs(ns):
    # Slow CI emulators sometimes show "<System app> isn't responding"; it covers the screen, not our app.
    if any("isn't responding" in t for t, _ in ns):
        for t, b in ns:
            if t.strip() in ("Wait", "Close app"):
                adb("shell", "input", "tap", str((b[0] + b[2]) // 2), str((b[1] + b[3]) // 2))
                log.append("dismissed a system 'isn't responding' dialog")
                time.sleep(2)
                return True
    return False

def find(pattern, timeout=25):
    end = time.time() + timeout
    while time.time() < end:
        ns = nodes()
        if dismiss_system_dialogs(ns):
            continue
        for t, b in ns:
            if re.search(pattern, t):
                return t, b
        time.sleep(1.5)
    return None

def diagnose(tag):
    shot("diag_" + tag)
    texts = [t for t, b in nodes() if t]
    print(f"--- {LABEL} {tag}: {len(texts)} accessibility texts ---")
    print("\n".join(texts[:60]))
    lc = subprocess.run(["adb", "logcat", "-d"], capture_output=True, text=True).stdout.splitlines()
    keep = [l for l in lc if re.search(r"chromium|Capacitor|Console|AndroidRuntime|FATAL|deltadeck|WebView", l)]
    print("--- logcat (filtered, last 120) ---")
    print("\n".join(keep[-120:]))
    print("--- top activity ---")
    print(adb("shell", "dumpsys", "activity", "activities", check=False)[:1500])

def tap(pattern, what):
    hit = find(pattern)
    if not hit:
        diagnose("missing_" + what)
        raise SystemExit(f"{LABEL}: could not find {what} ({pattern})")
    x1, y1, x2, y2 = hit[1]
    adb("shell", "input", "tap", str((x1 + x2) // 2), str((y1 + y2) // 2))
    log.append(f"tapped {what}: {hit[0][:60]}")
    time.sleep(1.5)

def launch():
    adb("shell", "monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1")
    time.sleep(6)

time.sleep(20)  # let the freshly booted system settle
dismiss_system_dialogs(nodes())
adb("logcat", "-c", check=False)
adb("uninstall", PKG, check=False)
adb("shell", "cmd", "connectivity", "airplane-mode", "enable", check=False)
adb("install", APK1)
log.append("clean install v1 (airplane mode on)")
launch()
if not find(r"Çalışmaya başla|Start Study", 60):
    diagnose("no_today"); raise SystemExit(f"{LABEL}: Today screen did not appear offline")
shot("01_today")
tap(r"Çalışmaya başla|Start Study", "start study")
shot("02_question")
tap(r"Cevabı göster|Reveal Answer", "reveal")
shot("03_answer_dock")
tap(r"İyi|Good", "grade good")
shot("04_next_card")
if LABEL == "fold":
    # unfold the device mid-session: the current card and session must survive the configuration change
    adb("emu", "unfold", check=False)
    time.sleep(5)
    still = find(r"Cevabı göster|Reveal Answer", 30)
    shot("04b_unfolded_same_card")
    log.append("unfolded mid-session: " + ("same session kept" if still else "SESSION LOST"))
    adb("emu", "fold", check=False)
    time.sleep(4)
    if not still:
        raise SystemExit("fold: session lost on unfold")
adb("shell", "input", "keyevent", "4")  # Back → leaves the session for Today
time.sleep(2)
adb("shell", "input", "keyevent", "4")
time.sleep(2)
adb("install", "-r", APK2)
log.append("in-place upgrade to v2")
launch()
ok = find(r"1 öğrenme|1 learning", 40)
shot("05_after_upgrade")
log.append("progress after upgrade: " + ("kept" if ok else "NOT FOUND"))
adb("shell", "cmd", "connectivity", "airplane-mode", "disable", check=False)
ver = re.findall(r"versionCode=(\d+)", adb("shell", "dumpsys", "package", PKG))
log.append("installed versionCode " + (ver[0] if ver else "?"))
(OUT / f"{LABEL}_log.txt").write_text("\n".join(log) + "\n")
print("\n".join(log))
if not ok:
    raise SystemExit(f"{LABEL}: progress not found after upgrade")
