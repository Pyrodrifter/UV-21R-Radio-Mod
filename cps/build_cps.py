"""Build UV-21R_CPS.html from the AR-5RM Radio Mod CPS page.

This is the old builder. The CPS is now made in https://github.com/Pyrodrifter/Radio-Mod-CPS,
and running this makes a UV-21R_CPS.html from before that. It is kept for reference only.

  build_cps.py PATH/TO/AR-5RM_CPS.html

The page comes from https://github.com/Pyrodrifter/AR-5RM-Radio-Mod at SOURCE_COMMIT. This edition starts set to the
UV-21R, carries the nine apps from apps/, the startup pictures from cps/pictures/ and the
animations from cps/animations/, and offers this project's firmware. Everything else is that page as it is.
"""

import base64
import hashlib
import json
import sys
from pathlib import Path

from startup_tones import MORSE_NAME, tones
from theme_edits import EDITS as THEME_EDITS
from tx_edits import EDITS as TX_EDITS
from ui_edits import choices as ui_choices, edits as ui_edits

SOURCE_COMMIT = "e42fad6"
SOURCE_SHA256 = "6e7da741e12dd69593e070ccba6804025fcc736c9e5883621f6529f47e69a990"
VERSION, DATE = "v1.0.3", "2026-12-23"
FIRMWARE_COMMIT = "d43b685a0fb314a82c412b5cb34150ff6ebdcfb1"
OLD_FIRMWARE = {"e91726c85b839ce5499269c0d9a81b473ce183d62f6a7b195a24d78eb895ad38": "UV-21R Radio Mod v1.0.2, which can transmit on part of the airband",
                "48ca2a1c7e9ef856cbda028bcc13ecb23a9e033138df227d0bbefac6e1ea91b2": "UV-21R Radio Mod v1.0.1, which transmits without voice"}
PICTURES = {"sunset-tower": "Sunset tower", "carrier": "Carrier", "radar": "Radar", "night-pass": "Night pass", "beacon": "Beacon",
            "city-lights": "City lights", "aurora": "Aurora", "ground-station": "Ground station", "terminal": "Terminal", "operator": "Operator",
            "handheld": "Handheld", "sky-island": "Sky island", "vacuum-tubes": "Vacuum tubes", "dish-array": "Dish array",
            "rover": "Rover", "table-radio": "Table radio", "meadow": "Meadow", "aquarium": "Aquarium", "eco-city": "Eco city", "arcade-cabinet": "Arcade cabinet",
            "submarine": "Submarine", "lava-lamps": "Lava lamps"}
ANIMATIONS = {"liftoff": "Liftoff", "campfire": "Campfire", "visitors": "Visitors", "lighthouse": "Lighthouse", "blocks": "Blocks",
              "night-drive": "Night drive", "orbit": "Orbit", "power-on": "Power on", "strike": "Strike", "aero": "Aero",
              "turkey": "Turkey", "pipes": "Pipes", "dolphin": "Dolphin", "warp": "Warp",
              "silk": "Silk", "liquid": "Liquid", "ripple": "Ripple", "letters": "Letters", "mobile": "Mobile", "tiles": "Tiles", "crane": "Crane", "one-line": "One line", "hologram": "Hologram", "ink": "Ink", "kaleidoscope": "Kaleidoscope",
              "paper-sea": "Paper sea", "starry": "Starry", "boogie": "Boogie", "op-art": "Op art", "cut-outs": "Cut outs", "koi": "Koi", "threads": "Threads",
              "bloom": "Bloom", "stairs": "Stairs", "fuji": "Fuji", "pop-art": "Pop art", "zen": "Zen", "jellyfish": "Jellyfish", "golden-tree": "Golden tree",
              "deco": "Deco", "circles": "Circles", "lanterns": "Lanterns", "whale": "Whale", "soft-clock": "Soft clock"}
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

for old, new in THEME_EDITS + TX_EDITS:
    swap(old, new)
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
uis, ui_firmware = ui_choices(VERSION)
known = {sha: f"UV-21R Radio Mod {VERSION}", **ui_firmware, **OLD_FIRMWARE}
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

# The startup animation page, for this screen too: the same number of pixels and bytes, but 128 wide and 160 tall.
swap('has: ["background", "fourThemes", "sideKey2", "allApps"] },', 'has: ["background", "fourThemes", "animation", "sideKey2", "allApps"] },')
swap("const ANIM_W = 160, ANIM_H = 128, ANIM_COLORS = 16;", "let ANIM_W = 160, ANIM_H = 128;                    // the chosen radio's screen, set by animFit()\nconst ANIM_COLORS = 16;")
swap('const ANIM_FILE = "ar-5rm-startup-animation-v1";', """const animFile = () => ANIM_W === 128 ? "uv-21r-startup-animation-v1" : "ar-5rm-startup-animation-v1";
/* True if the screen's shape changed. */
function animFit() {
  const { width, height } = artSize();
  if (width === ANIM_W && height === ANIM_H) return false;
  ANIM_W = width; ANIM_H = height;
  return true;
}""")
swap("JSON.stringify({ format: ANIM_FILE,", "JSON.stringify({ format: animFile(),")
swap("if (doc?.format !== ANIM_FILE) throw new Error(\"Choose a startup animation file saved by this CPS.\");", "if (doc?.format !== animFile()) throw new Error(`Choose a startup animation file saved by this CPS for the ${profile().name}.`);")
swap("/* One frame as the radio's 160x128 RGB565 pixels. */", "/* One frame as the radio's RGB565 pixels. */")
swap("""  const button = (text, run, className = "") => animEl(""", """  animFit();
  const button = (text, run, className = "") => animEl(""")
swap('[[1, "Full", "160 × 128, up to 16 frames"], [2, "Half", "80 × 64, up to 64 frames"]]', '[[1, "Full", `${ANIM_W} × ${ANIM_H}, up to 16 frames`], [2, "Half", `${ANIM_W / 2} × ${ANIM_H / 2}, up to 64 frames`]]')
swap("  element.replaceChildren(animEl(\"div\", { className: \"anim-panel\" },", "  element.replaceChildren(animEl(\"div\", { className: \"anim-panel\" + (ANIM_H > ANIM_W ? \" anim-tall\" : \"\") },")
swap("  return { refresh: sync, dirty: () => changed };\n}", """  /* Another radio with another screen: the open animation can't be used there, so start over. */
  const refresh = () => {
    if (active || building || !animFit()) return sync();
    clearTimeout(buildTimer);
    source?.close();
    modules.animation = mountAnimation(element, host);
  };
  return { refresh, dirty: () => changed, open: openMedia };
}""")
swap(".anim-empty { position: absolute;", ".anim-tall .anim-main { grid-template-columns: 262px minmax(0, 1fr); }\n.anim-panel.anim-tall .anim-screen { aspect-ratio: 262 / 324; }\n.anim-panel.anim-tall .anim-strip canvas { width: 32px; height: 40px; }\n.anim-empty { position: absolute;")
swap("@container anim (max-width: 680px) { .anim-main { grid-template-columns: minmax(0, 1fr); }", "@container anim (max-width: 680px) { .anim-main, .anim-tall .anim-main { grid-template-columns: minmax(0, 1fr); } .anim-tall .anim-stage { max-width: 262px; }")
moving = "".join(f"""
            <button type="button" data-animation="{name}"><img src="data:image/gif;base64,{base64.b64encode((root / "cps" / "animations" / f"{name}.gif").read_bytes()).decode("ascii")}" width="64" height="80" alt=""><span>{title}</span></button>"""
                 for name, title in ANIMATIONS.items())
swap('<div id="animationPane" hidden><div id="animationPanel" class="panel pad"></div></div>', f"""<div id="animationPane" hidden>
        <section class="artwork" data-has="allApps" aria-labelledby="readyAnimationsTitle">
          <h3 id="readyAnimationsTitle">Made for the UV-21R</h3>
          <div id="readyAnimations" class="ready-pictures ready-animations" role="group" aria-labelledby="readyAnimationsTitle">{moving}
          </div>
        </section>
        <div id="animationPanel" class="panel pad"></div>
      </div>""")
swap(".ready-pictures img { display: block; border-radius: 4px; }\n", """.ready-pictures img { display: block; border-radius: 4px; image-rendering: pixelated; }
#animationPane .artwork:not([hidden]) + .panel { margin-top: 16px; }
.ready-animations { grid-template-columns: repeat(auto-fill, minmax(104px, 1fr)); }
""")
swap('for (const id of ["updatesPanel", "animationPanel"]) for', """for (const button of $("readyAnimations").querySelectorAll("button")) button.addEventListener("click", () => {
  if (!busy) modules.animation.open?.([new File([fromBase64(button.querySelector("img").src.split(",")[1])], button.textContent.trim() + ".gif", { type: "image/gif" })]);
});
for (const id of ["updatesPanel", "animationPanel"]) for""")

# The tones that go with them, in the tune list and beside the pictures.
art_tones = tones()
assert sorted(art_tones) == sorted([*PICTURES, *ANIMATIONS])
options = "".join(f'        <optgroup label="{label}">' + "".join(
    f'<option value="{name}">{title}{f" ({MORSE_NAME} in Morse code)" if name == "beacon" else ""}</option>' for name, title in titles.items()) + "</optgroup>\n"
    for label, titles in [("Made for the startup animations", ANIMATIONS), ("Made for the startup pictures", PICTURES)])
swap('        <option value="">Choose a tune</option>\n', '        <option value="">Choose a tune</option>\n' + options)
swap("// The library the radio's four themes are picked from:", """// The tones made for the ready-made startup pictures and animations, as "note.length" pairs.
const ART_TUNES = { %s };
const artTune = name => ART_TUNES[name].replaceAll(".", ", ").replaceAll(/ (?=\\d+,)/g, "\\n");
// The library the radio's four themes are picked from:""".replace("%s", ", ".join(f'"{name}": "{tune}"' for name, tune in art_tones.items())))
swap("""  const preset = TUNE_PRESETS[$("tunePreset").value];
  if (!preset) {""", """  const chosen = $("tunePreset").value, preset = TUNE_PRESETS[chosen];
  if (ART_TUNES[chosen]) { loadTune(artTune(chosen), "Tune loaded. Play it, then write it to the radio."); return; }
  if (!preset) {""")
box = '<label class="check ready-tone"><input type="checkbox" data-ready-tone> With its startup tone</label>'
swap("""              </div>
            </div>
          </section>
          <section class="artwork picture" aria-labelledby="backgroundTitle\"""", f"""              </div>
              {box}
            </div>
          </section>
          <section class="artwork picture" aria-labelledby="backgroundTitle\"""")
swap("""          </div>
        </section>
        <div id="animationPanel\"""", f"""          </div>
          {box}
          <p id="readyToneNote" class="muted" role="status"></p>
        </section>
        <div id="animationPanel\"""")
swap(".artwork .ready-title { margin: 16px 0 8px; }\n", ".artwork .ready-title { margin: 16px 0 8px; }\n.ready-tone { margin-top: 12px; }\n")
swap('for (const button of $("readyPictures")', """/* Loads the tone that goes with a ready-made picture or animation, if that is asked for. */
const toneBoxes = document.querySelectorAll?.("[data-ready-tone]") ?? [];
let readyChosen = "";
for (const box of toneBoxes) box.addEventListener("change", () => {
  for (const other of toneBoxes) other.checked = box.checked;
  $("readyToneNote").textContent = readyChosen ? readyTone(readyChosen) : "";
});
function readyTone(name) {
  readyChosen = name;
  if (![...toneBoxes].some(box => box.checked)) return "";
  if (!settingsRecord || !settingsRecord[BOOT_SOUND_BYTE]) $("bootSound").value = "1";
  $("tunePreset").value = name;
  loadTune(artTune(name), "");
  return "Its tone is ready too. Write it from the Startup tone page.";
}
for (const button of $("readyPictures")""")
swap("""    appearanceStatus(`${name} is ready. ${appearance ? "Write and verify puts it on the radio." : "Read appearance, then write it."}`);""",
     """    const tone = readyTone(button.dataset.picture);
    appearanceStatus(`${name}${tone ? " and its tone are" : " is"} ready. ${appearance ? "Write and verify puts " + (tone ? "them" : "it") + " on the radio." : "Read appearance, then write " + (tone ? "them." : "it.")}`);""")
swap("  if (!busy) modules.animation.open?.([new File([", """  if (busy) return;
  $("readyToneNote").textContent = readyTone(button.dataset.animation);
  modules.animation.open?.([new File([""")

# The UI picker on the Apps & firmware page.
for old, new in ui_edits(uis):
    swap(old, new)

# Start set to the UV-21R, and remember a change separately from the AR-5RM page.
swap('const RADIO_SAVED = "cps-radio";', 'const RADIO_SAVED = "cps-radio-uv21r";')
swap('localStorage.getItem(RADIO_SAVED) ?? "auto"; localStorage', 'localStorage.getItem(RADIO_SAVED) ?? "uv21r"; localStorage')
swap("may not keep it */ }\n  return \"auto\";", "may not keep it */ }\n  return \"uv21r\";")

out = root / "UV-21R_CPS.html"
out.write_text(page, encoding="utf-8", newline="\n")
print(f"Wrote {out}: {len(page.encode('utf-8')):,} bytes, {len(apps)} apps, firmware {VERSION} {sha[:16]}")
