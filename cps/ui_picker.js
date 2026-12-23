/* ---------- choosing a UI ---------- */
const UI_PAGES = { home: "Home screen", vfo: "Home screen on a frequency", dual: "Home screen with dual watch", menu: "Menu" };
const uiChoices = () => JSON.parse(BUNDLED_UIS);
let uiColors = "";                // the key of the theme the UIs are shown in, or "" for each one's own

/* A screenshot in a theme's colors. Its pixels are runs of [length, index]: a theme color, a mix of two
   (the same ones as MIXES in build_uis.py), or a fixed color of the startup picture, which light themes hide. */
function uiPixels(shots, page, record) {
  const theme = THEME_KEYS.map((_, i) => record[i * 2] | record[i * 2 + 1] << 8);
  const mix = (a, b) => {
    const [x, y] = [a, b].map(key => theme[THEME_KEYS.indexOf(key)]);
    return (x >> 11) + (y >> 11) >> 1 << 11 | (x >> 5 & 63) + (y >> 5 & 63) >> 1 << 5 | (x & 31) + (y & 31) >> 1;
  };
  const look = [...theme, mix("text", "dim"), mix("card", "card_hi"), mix("dim", "accent")];
  look.push(...shots.fixed.map(color => theme[0] >> 15 ? theme[0] : color));
  const runs = fromBase64(shots.pages[page]), pixels = new Uint16Array(artSize().width * artSize().height);
  for (let i = 0, at = 0; i < runs.length; at += runs[i], i += 2) pixels.fill(look[runs[i + 1]], at, at + runs[i]);
  return pixels;
}
function drawUi(canvas, shots, page, record) {
  const ctx = canvas.getContext("2d"), { width, height } = artSize(), image = ctx.createImageData(width, height);
  uiPixels(shots, page, record).forEach((word, i) => {
    image.data.set([Math.round((word >> 11) * 255 / 31), Math.round((word >> 5 & 63) * 255 / 63), Math.round((word & 31) * 255 / 31), 255], i * 4);
  });
  ctx.putImageData(image, 0, 0);
}
const uiTheme = ui => themeRecords().find(record => themeKey(record) === uiColors)
  ?? themeRecord(THEME_LIBRARY.find(theme => theme.name === ui.theme));

/* Only chooses the file. It is flashed with the button below, like any other firmware. */
async function chooseUi(id) {
  if (!has("uiChoices")) throw new Error(`These UIs are for the UV-21R, and the CPS is set to ${profile().name}.`);
  const ui = uiChoices().find(choice => choice.id === id);
  const bytes = fromBase64(ui.b64);
  if (await sha256Hex(bytes) !== ui.sha256) throw new Error(`The ${ui.name} UI in this CPS is damaged, so it wasn't chosen.`);
  await chooseFirmware(bytes, `${ui.name} UI`);
  appsStatus(`${ui.name} UI chosen. Follow the flashing steps below. Your channels, settings and apps stay as they are.`, "ok");
}
/* Puts a UI's colors in the first of the radio's four theme places and makes it the one in use. */
function useUiColors(ui) {
  if (appearance && !appearance.themes) throw new Error("The firmware on this radio can't load colors. Flash the UI first, then read Appearance and pick the colors.");
  const record = uiTheme(ui);
  chooseTheme(0, themeKey(record));
  $("radioTheme").value = "0";
  renderAppearance();
  appsStatus(`${themeLabel(record)} is ready for theme place 1. Flash the UI first, then open Appearance and choose Write appearance.`, "ok");
}
function renderUiChoices() {
  const list = $("uiList"), choices = has("uiChoices") ? uiChoices() : [];
  $("uiPanel").hidden = !choices.length;
  if (!choices.length || !list.replaceChildren || !document.createElement || !globalThis.Option) return;   // test harness stand-in
  const colors = $("uiColors"), focused = document.activeElement?.dataset?.ui;
  colors.replaceChildren(new Option("Each UI's own colors", ""), ...[...themeChoices()].map(([key, label]) => new Option(label, key)));
  colors.value = uiColors;
  if (colors.selectedIndex < 0) colors.value = uiColors = "";
  colors.disabled = busy;
  const make = (tag, props = {}, ...children) => { const e = Object.assign(document.createElement(tag), props); e.append(...children); return e; };
  const button = (ui, kind, text, run, off) => {
    const b = make("button", { type: "button", textContent: text, disabled: busy || off });
    b.dataset.ui = `${kind} ${ui.id}`;
    b.setAttribute("aria-label", `${text}: ${ui.name}`);
    b.addEventListener("click", async () => { try { await run(); } catch (error) { appsStatus(describeError(error), "err"); } });
    return b;
  };
  list.replaceChildren(...choices.map(ui => {
    const chosen = firmwareChoice?.sha === ui.sha256, record = uiTheme(ui);
    const shots = Object.entries(UI_PAGES).map(([page, label]) => {
      const canvas = make("canvas", artSize());
      canvas.setAttribute("role", "img");
      canvas.setAttribute("aria-label", `${label} of the ${ui.name} UI in ${themeLabel(record)}`);
      drawUi(canvas, ui.shots, page, record);
      return canvas;
    });
    return make("li", { className: chosen ? "chosen" : "" },
      make("div", { className: "ui-shots" }, ...shots),
      make("div", {}, make("h3", {}, ui.name, make("small", { textContent: ui.by })), make("p", { className: "muted", textContent: ui.about })),
      make("div", { className: "actions" }, button(ui, "use", chosen ? "Chosen" : "Use this UI", () => chooseUi(ui.id), chosen),
        button(ui, "colors", `Use ${themeLabel(record)} colors`, () => useUiColors(ui), false)));
  }));
  if (focused) [...list.querySelectorAll("button")].find(b => b.dataset.ui === focused)?.focus();
}
