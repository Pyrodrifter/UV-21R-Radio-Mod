"""Build UV-21R_CPS.html from the AR-5RM Radio Mod CPS page.

  build_cps.py PATH/TO/AR-5RM_CPS.html

The page comes from https://github.com/Pyrodrifter/AR-5RM-Radio-Mod at SOURCE_COMMIT. This edition starts set to the
UV-21R, carries the nine apps from apps/ and the startup pictures from cps/pictures/, and offers this project's firmware. Everything else is that page as it is.
"""

import base64
import hashlib
import json
import sys
from pathlib import Path

SOURCE_COMMIT = "e42fad6"
SOURCE_SHA256 = "6e7da741e12dd69593e070ccba6804025fcc736c9e5883621f6529f47e69a990"
VERSION, DATE = "v1.0.2", "2026-12-22"
FIRMWARE_COMMIT = "4a40f0217adb1263dba4e9cfc1c70bddffa309a8"
OLD_FIRMWARE = {"48ca2a1c7e9ef856cbda028bcc13ecb23a9e033138df227d0bbefac6e1ea91b2": "UV-21R Radio Mod v1.0.1, which transmits without voice"}
PICTURES = {"sunset-tower": "Sunset tower", "carrier": "Carrier", "radar": "Radar", "night-pass": "Night pass", "beacon": "Beacon"}
APPS = ["settings", "text", "chan mgr", "search qt scan", "radio watch", "satellite rx", "arcade", "puzzles", "fm"]

root = Path(__file__).resolve().parent.parent
source = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(source).hexdigest() != SOURCE_SHA256:
    sys.exit(f"That isn't AR-5RM_CPS.html from commit {SOURCE_COMMIT}. Check the edits below still fit, then update both values.")
page = source.decode("utf-8")


def swap(old, new):
    global page
    assert page.count(old) == 1, (page.count(old), old[:90])
    page = page.replace(old, new)


firmware = root / "firmware" / f"UV-21R_NRF_{VERSION}.BF"
raw = firmware.read_bytes()
sha = hashlib.sha256(raw).hexdigest()
apps = [(root / "apps" / f"{name}.app").read_bytes() for name in APPS]
b64 = [base64.b64encode(app).decode("ascii") for app in apps]

swap("<title>Radio Mod CPS</title>", "<title>UV-21R Radio Mod CPS</title>")

# The nine apps, in place of SETTINGS alone.
swap(f'const UV21R_SETTINGS = "{b64[0]}";', f"const UV21R_APPS = {json.dumps(b64)};")
start = page.index("/* Only SETTINGS, which has to be there. The UV-21R's other apps")
end = page.index("const catalogApp = ", start)
page = page[:start] + """/* The UV-21R's nine apps, in the order its installer uses. */
let uv21rCache = null;
function uv21rBundle() {
  return uv21rCache ??= UV21R_APPS.map(b64 => {
    const bytes = fromBase64(b64), info = parsePackage(bytes);
    return { ...info, bytes, tail: APP_DATA_TAIL[info.name] || 0, about: APP_ABOUT[info.name] || "" };
  });
}
const uv21rApps = () => [...uv21rBundle()];
""" + page[end:]
swap('has: ["background", "fourThemes", "sideKey2"] },', 'has: ["background", "fourThemes", "sideKey2", "allApps"] },')
# There is no SSTV app for the UV-21R, so its page goes.
swap('layout: "uv21r", pages: pagesWithout("drafts", "watch", "satellite")', 'layout: "uv21r", pages: pagesWithout("drafts", "watch", "satellite", "picture")')
swap('<button id="slotsStandard" data-has="bundled">', '<button id="slotsStandard" data-has="bundled allApps">')
swap("presetSlots(STANDARD_APPS)", 'presetSlots(radioId() === "uv21r" ? uv21rBundle().map(app => app.name) : STANDARD_APPS)')

# This project's firmware: offered on the Apps & firmware page, and refused for any other radio.
known = {sha: f"UV-21R Radio Mod {VERSION}", **OLD_FIRMWARE}
swap("const KNOWN_FIRMWARE = {\n", "const KNOWN_FIRMWARE = {\n" + "".join(f'  "{k}": ["uv21r", {json.dumps(v)}],\n' for k, v in known.items()))
entry = {"id": "uv21r", "name": f"UV-21R Radio Mod {VERSION}", "by": "Pyrodrifter", "date": DATE, "about": "For the NRF board only. Its apps are included in this CPS.",
         "file": firmware.name, "size": len(raw), "sha": sha, "repo": "Pyrodrifter/UV-21R-Radio-Mod", "commit": FIRMWARE_COMMIT, "path": f"firmware/{firmware.name}"}
swap("const FIRMWARE_FILES = [\n", f"const FIRMWARE_FILES = [\n  {json.dumps(entry)},\n")
project = {"id": "uv21r", "name": "UV-21R Radio Mod", "by": "Pyrodrifter", "fits": "UV-21R with the NRF board", "url": "https://github.com/Pyrodrifter/UV-21R-Radio-Mod",
           "about": "The firmware and apps this edition of the CPS is for."}
swap("const OTHER_FIRMWARE = [\n", f"const OTHER_FIRMWARE = [\n  {json.dumps(project)},\n")

# Ready-made startup pictures. They go through the same code as a picture the user opens.
gallery = "".join(f"""
              <button type="button" data-picture="{name}"><img src="data:image/png;base64,{base64.b64encode((root / "cps" / "pictures" / f"{name}.png").read_bytes()).decode("ascii")}" width="64" height="80" alt=""><span>{title}</span></button>"""
                  for name, title in PICTURES.items())
swap("""<label class="filebtn">Choose picture<input id="startupFile" type="file" accept="image/*,.rgb565"></label></div>
""", f"""<label class="filebtn">Choose picture<input id="startupFile" type="file" accept="image/*,.rgb565"></label></div>
            <div data-has="allApps">
              <p class="muted ready-title" id="readyTitle">Or use one made for the UV-21R</p>
              <div id="readyPictures" class="ready-pictures" role="group" aria-labelledby="readyTitle">{gallery}
              </div>
            </div>
""")
swap(".artwork .muted { overflow-wrap: anywhere; }\n", """.artwork .muted { overflow-wrap: anywhere; }
.artwork .ready-title { margin: 16px 0 8px; }
.ready-pictures { display: grid; grid-template-columns: repeat(auto-fit, minmax(78px, 1fr)); gap: 8px; }
.ready-pictures button { display: grid; justify-items: center; gap: 6px; height: auto; padding: 8px 2px; font-size: 12px; }
.ready-pictures img { display: block; border-radius: 4px; }
""")
swap('onFile("appearanceBackup", appearanceStatus,', """for (const button of $("readyPictures").querySelectorAll("button")) button.addEventListener("click", async () => {
  if (busy) return;
  try {
    const blob = new Blob([fromBase64(button.querySelector("img").src.split(",")[1])], { type: "image/png" }), name = button.textContent.trim();
    pendingArt.startup = { name, bytes: await loadArtwork(new File([blob], button.dataset.picture + ".png", { type: "image/png" }), "fit") };
    appearanceStatus(`${name} is ready. ${appearance ? "Write and verify puts it on the radio." : "Read appearance, then write it."}`);
  } catch (error) { appearanceStatus(describeError(error), "err"); }
  renderAppearance();
});
onFile("appearanceBackup", appearanceStatus,""")

# Start set to the UV-21R, and remember a change separately from the AR-5RM page.
swap('const RADIO_SAVED = "cps-radio";', 'const RADIO_SAVED = "cps-radio-uv21r";')
swap('localStorage.getItem(RADIO_SAVED) ?? "auto"; localStorage', 'localStorage.getItem(RADIO_SAVED) ?? "uv21r"; localStorage')
swap("may not keep it */ }\n  return \"auto\";", "may not keep it */ }\n  return \"uv21r\";")

out = root / "UV-21R_CPS.html"
out.write_text(page, encoding="utf-8", newline="\n")
print(f"Wrote {out}: {len(page.encode('utf-8')):,} bytes, {len(apps)} apps, firmware {VERSION} {sha[:16]}")
