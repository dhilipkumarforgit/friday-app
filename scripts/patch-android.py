import pathlib
import re

manifest = pathlib.Path("android/app/src/main/AndroidManifest.xml")
txt = manifest.read_text()

perms = [
    '<uses-permission android:name="android.permission.INTERNET" />',
    '<uses-permission android:name="android.permission.RECORD_AUDIO" />',
    '<uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />',
]
for perm in perms:
    if perm not in txt:
        txt = txt.replace("</manifest>", f"    {perm}\n</manifest>")

queries_block = (
    "    <queries>\n"
    "        <intent>\n"
    '            <action android:name="android.intent.action.TTS_SERVICE" />\n'
    "        </intent>\n"
    "        <intent>\n"
    '            <action android:name="android.speech.RecognitionService" />\n'
    "        </intent>\n"
    '        <package android:name="com.google.android.tts" />\n'
    '        <package android:name="com.google.android.googlequicksearchbox" />\n'
    "    </queries>"
)
if "android.intent.action.TTS_SERVICE" not in txt:
    txt = txt.replace("</manifest>", f"{queries_block}\n</manifest>")

manifest.write_text(txt)

bg_xml = pathlib.Path("android/app/src/main/res/values/ic_launcher_background.xml")
bg_xml.write_text(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    "<resources>\n"
    '    <color name="ic_launcher_background">#040812</color>\n'
    "</resources>\n"
)

colors_xml = pathlib.Path("android/app/src/main/res/values/colors.xml")
if colors_xml.exists():
    c = colors_xml.read_text()
    c = re.sub(r'(<color name="colorPrimaryDark">).*?(</color>)', r"\1#02060f\2", c)
    c = re.sub(r'(<color name="colorPrimary">).*?(</color>)', r"\1#040812\2", c)
    c = re.sub(r'(<color name="colorAccent">).*?(</color>)', r"\1#00e5ff\2", c)
    colors_xml.write_text(c)

print("AndroidManifest, TTS/STT queries, icons & dark theme configured!")
print(txt)
