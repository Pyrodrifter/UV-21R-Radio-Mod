"""Changes to the CPS that let you choose the radio's UI and see each one in any theme.

The AR-5RM Radio Mod CPS has the same picker with its own UIs. The code here is until SOURCE_COMMIT in build_cps.py is a
commit that has it; the UIs themselves are this radio's, made by tools/build_uis.py.
"""
import base64
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Name, whose design it is, the theme it is shown in, and what is different about it.
UIS = {
    "current": ("Current", "this project, December 2026", "NIGHT OPS", "The channel name as large as it fits, symbols for power, bandwidth and tones, and a numbered signal meter."),
    "clean": ("Clean", "this project, November 2026", "CLEAN BLUE", "Plain panels with tall, thin letters. Power, tone and shift are written out."),
    "rounded": ("Rounded", "this project, November 2026", "CLASSIC RED", "Bold rounded letters, filled labels and a solid bar for the selected row."),
    "original": ("Original", "jakegarrett13-afk, UV-5RM Radio Mod", "ORIGINAL RED", "The UI this firmware started with: both sides always shown at the same size, and your startup picture behind the menus."),
    "yetifeng": ("Yetifeng", "bryceroyal, Yetifeng5RM", "YETIFENG", "The side in use fills the screen, with its band, step and tones below, and menus are in large letters."),
    "kestrel": ("Kestrel", "polystirenman, UV-5RM-Kestrel", "KESTREL", "A card for each side. With dual watch off, the second card shows six settings instead."),
}
THEMES = """  // The colors the older UIs had: jakegarrett13-afk's, then this project's from November 2026.
  { name: "ORIGINAL RED", colors: { bg: [0, 0, 0], card: [40, 0, 0], card_hi: [128, 0, 0], line: [48, 48, 48],
    text: [255, 255, 255], dim: [104, 104, 104], accent: [192, 32, 32], ok: [0, 220, 48], warn: [248, 200, 0], alert: [248, 32, 32] } },
  { name: "CLASSIC RED", colors: { bg: [0, 0, 0], card: [8, 8, 10], card_hi: [28, 20, 24], line: [64, 48, 54],
    text: [255, 255, 255], dim: [160, 150, 155], accent: [240, 32, 48], ok: [0, 220, 50], warn: [255, 200, 0], alert: [255, 40, 40] } },
  { name: "BLUE", colors: { bg: [0, 4, 12], card: [4, 12, 24], card_hi: [8, 28, 52], line: [24, 64, 100],
    text: [230, 242, 250], dim: [140, 170, 195], accent: [0, 205, 250], ok: [80, 230, 170], warn: [255, 200, 90], alert: [255, 80, 96] } },
  { name: "PURPLE", colors: { bg: [8, 0, 16], card: [18, 6, 30], card_hi: [38, 14, 60], line: [84, 40, 120],
    text: [242, 230, 255], dim: [185, 158, 205], accent: [220, 40, 235], ok: [60, 240, 220], warn: [255, 200, 80], alert: [255, 70, 120] } },
  { name: "CLEAN BLUE", colors: { bg: [11, 13, 16], card: [20, 23, 28], card_hi: [38, 43, 51], line: [64, 72, 84],
    text: [242, 244, 247], dim: [124, 133, 145], accent: [79, 179, 255], ok: [61, 220, 132], warn: [255, 194, 75], alert: [255, 80, 80] } },
  // The colors of bryceroyal's Yetifeng5RM and polystirenman's Kestrel.
  { name: "YETIFENG", colors: { bg: [0, 0, 0], card: [24, 14, 0], card_hi: [40, 24, 0], line: [58, 28, 0],
    text: [206, 110, 0], dim: [150, 80, 0], accent: [255, 162, 0], ok: [52, 252, 48], warn: [255, 200, 0], alert: [255, 32, 32] } },
  { name: "KESTREL", colors: { bg: [0, 0, 0], card: [0, 8, 32], card_hi: [16, 28, 52], line: [52, 56, 60],
    text: [255, 255, 255], dim: [112, 116, 120], accent: [33, 146, 255], ok: [0, 222, 48], warn: [255, 203, 0], alert: [255, 60, 48] } },
"""
CSS = """.ui-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(300px, 100%), 1fr)); gap: 14px; margin: 12px 0 0; padding: 0; list-style: none; }
.ui-list li { display: flex; flex-direction: column; gap: 10px; padding: 12px; border: 1px solid var(--line); border-radius: 2px; }
.ui-list li.chosen { border-color: var(--accent); background: var(--sunken, rgba(0, 0, 0, .18)); }
.ui-list h3 { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 8px; font-size: 14.5px; }
.ui-list small { color: var(--muted); font: 400 12.5px var(--font); }
.ui-list p { margin: 2px 0 0; font-size: 13px; }
.ui-list .actions { margin: auto 0 0; }
.ui-shots { display: grid; grid-template-columns: repeat(2, minmax(0, 128px)); justify-content: center; gap: 6px; }
.ui-shots canvas { width: 100%; height: auto; image-rendering: pixelated; }
.ui-colors { display: inline-flex; align-items: center; gap: 8px; font-size: 13px; }
"""
PANEL = """      <section id="uiPanel" class="panel pad" aria-labelledby="uiTitle" hidden>
        <div class="panel-head">
          <h2 id="uiTitle">Choose your UI</h2>
          <label class="ui-colors">Show in <select id="uiColors"></select></label>
        </div>
        <p class="muted">Each is this project's firmware with a different set of screens. Apps keep their own look, in the same colors. Changing the UI means flashing. In all of them the centre key opens the mode menu, and there are two more keys: hold <b>7</b> for dual watch and hold <b>9</b> for brightness.</p>
        <ul id="uiList" class="ui-list"></ul>
      </section>
"""


def choices(version):
    """The UIs for the page, and what the CPS calls each file."""
    shots = json.loads((ROOT / "cps/ui_shots.json").read_text(encoding="utf-8"))
    out, known = [], {}
    for ui, (name, by, theme, about) in UIS.items():
        raw = (ROOT / f"firmware/UV-21R_UI_{ui.upper()}.BF").read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        out.append({"id": ui, "name": name, "by": by, "theme": theme, "about": about, "shots": shots[ui], "sha256": sha,
                    "b64": base64.b64encode(raw).decode("ascii")})
        known[sha] = f"UV-21R Radio Mod {version} with the {name} UI"
    return out, known


def edits(uis):
    script = f"/* This firmware with each UI, and their screenshots (tools/build_uis.py). */\nconst BUNDLED_UIS = {json.dumps(json.dumps(uis))};\n"
    script += (ROOT / "cps/ui_picker.js").read_text(encoding="utf-8")
    return [
        ("];\nconst THEME_SET_ADDR", THEMES + "];\nconst THEME_SET_ADDR"),
        (".fw-more { margin", CSS + ".fw-more { margin"),
        ('      <section class="panel pad" aria-labelledby="fwTitle">', PANEL + '      <section class="panel pad" aria-labelledby="fwTitle">'),
        ("function showBundledFirmware() {", script + "\nfunction showBundledFirmware() {"),
        ('  renderFirmwareList();\n  for (const id of ["slotsAdd"', '  renderFirmwareList();\n  renderUiChoices();\n  for (const id of ["slotsAdd"'),
        ('  $("fwPick").addEventListener("click"', '  $("uiColors").addEventListener("change", e => { uiColors = e.target.value; renderUiChoices(); });\n  $("fwPick").addEventListener("click"'),
        ('"sideKey2", "allApps"] },', '"sideKey2", "allApps", "uiChoices"] },'),
    ]
