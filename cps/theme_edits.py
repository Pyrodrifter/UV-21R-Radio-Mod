"""Changes to the CPS's Themes page: pick and edit themes before reading the radio, and edit any theme from its place.

The AR-5RM Radio Mod CPS has the same changes. They are here until SOURCE_COMMIT in build_cps.py is a commit that has them.
"""
SLOTS = [(f'            <label>{name} <canvas id="themePreview{i}" width="160" height="128" aria-hidden="true"></canvas><select id="themeSlot{i}" disabled></select></label>\n',
          f'            <div class="theme-slot"><label>{name} <canvas id="themePreview{i}" width="160" height="128" aria-hidden="true"></canvas><select id="themeSlot{i}"></select></label>'
          f'<button id="themeEdit{i}" type="button" aria-label="Edit {name}" disabled>Edit</button></div>\n')
         for i, name in enumerate(["Theme 1", "Theme 2", "Theme 3", "Day theme"])]
EDITS = SLOTS + [
    ('<select id="radioTheme" disabled>', '<select id="radioTheme">'),
    (".theme-slots select { width: 100%; }\n", ".theme-slots select { width: 100%; }\n.theme-slot { display: grid; gap: 7px; align-content: start; }\n"),
    # Picks made before the radio is read.
    ("let pendingThemes = null;\n", """let pendingThemes = null;
/* Themes picked before the radio's own were read: one for each place, or null to keep what is there. */
let themePicks = Array(THEME_SLOTS).fill(null);
const havePicks = () => themePicks.some(Boolean);
"""),
    ("...(appearance?.themes ?? []), ...(pendingThemes ?? [])];", "...(appearance?.themes ?? []), ...(pendingThemes ?? []), ...themePicks.filter(Boolean)];"),
    ("""// Puts a theme in one of the four places. One that is loaded already trades places instead of doubling up.
function chooseTheme(slot, key) {
  const now = [...(pendingThemes ?? appearance.themes)];
  const chosen = themeRecords().find(record => themeKey(record) === key);
  if (!chosen) return;
  const other = now.findIndex(record => themeKey(record) === key);
  if (other >= 0) now[other] = now[slot];
  now[slot] = chosen;
  pendingThemes = sameThemes(now, appearance.themes) ? null : now;
}
""", """// Puts a theme in one of the four places. One that is loaded already trades places instead of doubling up.
function placeTheme(themes, slot, chosen) {
  const now = [...themes], other = now.findIndex(record => record && themeKey(record) === themeKey(chosen));
  if (other >= 0) now[other] = now[slot];
  now[slot] = chosen;
  return now;
}
const withPicks = themes => themePicks.reduce((now, pick, slot) => pick ? placeTheme(now, slot, pick) : now, themes);
function chooseTheme(slot, key) {
  const chosen = themeRecords().find(record => themeKey(record) === key);
  if (!appearance) {
    if (chosen) themePicks = placeTheme(themePicks, slot, chosen); else themePicks[slot] = null;
    return;
  }
  if (!chosen) return;
  const now = placeTheme(pendingThemes ?? appearance.themes, slot, chosen);
  pendingThemes = sameThemes(now, appearance.themes) ? null : now;
}
"""),
    ("  const now = pendingThemes ?? loaded;\n", "  const now = pendingThemes ?? loaded ?? (appearance ? null : themePicks);\n"),
    ('''!appearance ? "Read appearance to see the four themes on the radio and change them."
''', '''!appearance ? (havePicks() ? "Ready to write. The places you leave alone keep the themes they have."
      : "Pick a theme for any of the four places, or make your own below. Read appearance shows what the radio has now.")
'''),
    ("(_, i) => now ? themeLabel(now[i]) :", "(_, i) => now?.[i] ? themeLabel(now[i]) :"),
    ('''    select.disabled = busy || !loaded;
    select.innerHTML = now ? [...choices].map(([key, label]) => `<option value="${key}">${label}</option>`).join("") : "";
    select.value = now ? themeKey(now[slot]) : "";
''', '''    select.disabled = busy || !now;
    select.innerHTML = now ? (appearance ? "" : '<option value="">Keep the radio\\'s</option>') + [...choices].map(([key, label]) => `<option value="${key}">${label}</option>`).join("") : "";
    select.value = now?.[slot] ? themeKey(now[slot]) : "";
    $("themeEdit" + slot).disabled = busy || !now?.[slot];
'''),
    ('  $("appearanceWrite").disabled = busy || !serial || !appearance || !pendingAppearance().length;\n',
     '  $("appearanceWrite").disabled = busy || !serial || !pendingAppearance().length || !appearance && !onlyThemes();\n'),
    ("  theme.disabled = busy || !supported;\n", "  theme.disabled = busy || Boolean(appearance) && !supported;\n"),
    ('  if (pendingThemes || yetiPlan) names.push("Themes");', '  if (pendingThemes || havePicks() || yetiPlan) names.push("Themes");'),
    ('const pendingSlots = () =>', '/* These can be written without reading the pictures first. */\nconst onlyThemes = () => has("fourThemes") && pendingAppearance().every(name => name === "Themes" || name === "Theme in use");\nconst pendingSlots = () =>'),
    ('pendingBackgroundClear || pendingThemes || yetiPlan || $("radioTheme")', 'pendingBackgroundClear || pendingThemes || havePicks() || yetiPlan || $("radioTheme")'),
    ('  $("themeUse").disabled = busy || !appearance?.themes;\n  $("themeUse").title = appearance?.themes ? "" : "Read appearance first";\n',
     '  $("themeUse").disabled = busy || Boolean(appearance) && !appearance.themes;\n  $("themeUse").title = appearance && !appearance.themes ? "This radio\'s firmware can\'t load themes" : "";\n'),
    ("function themeStatus(message", """/* Puts the theme from one of the four places in the editor. A library theme becomes a copy with its own name. */
function editTheme(slot) {
  const record = (pendingThemes ?? appearance?.themes ?? themePicks)[slot];
  if (!record) return;
  const mine = sessionThemes.find(theme => themeKey(themeRecord(theme)) === themeKey(record));
  const known = mine ?? themeLibrary().find(theme => themeKey(themeRecord(theme)) === themeKey(record)) ?? themeFromRecord(record);
  const taken = new Set([...THEME_LIBRARY, ...YETI_AS_AR5RM].map(theme => theme.name));
  let name = known.name || "MY THEME";
  for (let n = 2; taken.has(name); n++) name = `${known.name.slice(0, 11 - String(n).length).trim()} ${n}`;
  themeDraft = { name, colors: { ...known.colors } };
  $("themeTarget").value = String(slot);
  themeUnsaved = false;
  renderThemeEditor();
  $("themeNameField").value = name;
  themeStatus(`Editing ${themeLabel(record)}. Change its colors, then choose Use this theme.`);
}
function themeStatus(message"""),
    ("    pendingThemes = null;\n    appearance = { themes, startup,", "    pendingThemes = null;\n    const picked = themes && havePicks() ? withPicks(themes) : null;\n    themePicks = Array(THEME_SLOTS).fill(null);\n    appearance = { themes, startup,"),
    ("    takeSettings(settings);\n    appearanceStatus(\"Read complete.", "    if (picked && !sameThemes(picked, themes)) pendingThemes = picked;\n    takeSettings(settings);\n    appearanceStatus(\"Read complete."),
    ("function writeAppearance() {\n", """/* Themes picked without reading the pictures: only the themes and the theme in use are touched. */
function writePickedThemes() {
  const theme = $("radioTheme").value;
  return radioAction("appearanceStatus", "Backing up and writing the radio's themes…", async link => {
    const old = await readThemes(link);
    if (!old) throw new Error("This radio's firmware can't load themes, so nothing was written. Install the current baseline from Apps & firmware first.");
    const next = withPicks(old), themesChanged = !sameThemes(next, old);
    const settings = theme === "" ? null : await readThemeSettings(link), was = settings?.[BOOT_THEME_BYTE];
    if (settings) {
      const dark = Number(theme) < 3 ? Number(theme) : was >> 4 & 3;
      settings[BOOT_THEME_BYTE] = was & 0xC3 | Number(theme) << 2 | dark << 4;
    }
    const themeChanged = Boolean(settings) && settings[BOOT_THEME_BYTE] !== was;
    if (themesChanged || themeChanged) {
      const saved = await saveFile(`radio-appearance-${stamp()}.json`, packAppearanceBackup({}, themeChanged ? was >> 2 & 3 : undefined, undefined, undefined,
        undefined, themeChanged ? Math.min(2, was >> 4 & 3) : undefined, themesChanged ? old : undefined), "application/json");
      if (saved === false) throw new Error("The backup wasn't saved, so nothing was written.");
    }
    try {
      if (themesChanged) {
        await link.send(CMD_WRITE, THEME_SET_ADDR, packThemeSet(next), 5000);
        const stored = await readThemes(link);
        if (!stored || !sameThemes(stored, next)) throw new Error("Themes failed read-back.");
      }
      if (themeChanged) {
        await link.send(CMD_WRITE, SETTINGS_ADDR, settings);
        if (!sameBytes(await readThemeSettings(link), settings)) throw new Error("Startup settings failed read-back.");
      }
    } catch (e) {
      throw new Error(`${describeError(e)} A write may have been interrupted. The CPS saved the themes backup first.`);
    }
    themePicks = Array(THEME_SLOTS).fill(null);
    $("radioTheme").value = "";
    if (settings) takeSettings(settings);
    appearanceStatus("Themes written and verified. The radio is restarting.", "ok");
  });
}

function writeAppearance() {
  if (!appearance) return writePickedThemes();
"""),
    ("appearance = null; pendingArt = {}; pendingThemes = null;", "appearance = null; pendingArt = {}; pendingThemes = null; themePicks = Array(THEME_SLOTS).fill(null);"),
    # Wiring.
    ('$("radioTheme").addEventListener("change",', '''for (let slot = 0; slot < THEME_SLOTS; slot++) $("themeEdit" + slot).addEventListener("click", () => {
  editTheme(slot);
  document.querySelector(".theme-editor").scrollIntoView({ block: "center" });
  $("swatch-bg").querySelector("input").focus({ preventScroll: true });
});
$("radioTheme").addEventListener("change",'''),
    ("""    themeStatus(`${theme.name} is chosen for ${$("themeTarget").selectedOptions[0].textContent}. Write and verify to send it.`, "ok");""",
     """    const shown = $("radioTheme").value === "" ? appearance?.theme : Number($("radioTheme").value);
    themeStatus(`${theme.name} is chosen for ${$("themeTarget").selectedOptions[0].textContent}. Write and verify to send it.${shown === slot ? "" : " To see it on the radio, set Theme in use to it as well."}`, "ok");"""),
]
