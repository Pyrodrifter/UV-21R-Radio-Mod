// Run with: node --test cps/cps_tests.js     Checks what this edition changes. No radio needed.
const assert = require("node:assert/strict"), fs = require("node:fs"), path = require("node:path"), vm = require("node:vm"), test = require("node:test");
const root = path.resolve(__dirname, "..");
const page = fs.readFileSync(path.join(root, "UV-21R_CPS.html"), "utf8");
const script = page.match(/<script>([\s\S]*?)<\/script>/)[1].split("/* ---------- wiring")[0];
const file = name => new Uint8Array(fs.readFileSync(path.join(root, name)));
function run(body) {
  const controls = new Map(), stored = {};
  const document = { getElementById: id => { if (!controls.has(id)) controls.set(id, { classList: { toggle() {}, add() {}, remove() {} } }); return controls.get(id); } };
  const localStorage = { getItem: k => stored[k] ?? null, setItem: (k, v) => { stored[k] = v; } };
  return vm.runInContext(`${script}\n(async () => { ${body} })()`, vm.createContext({ assert, document, localStorage, file, fs, navigator: {}, performance, setTimeout, clearTimeout,
    TextEncoder, TextDecoder, atob, btoa, crypto: globalThis.crypto }));
}
test("starts set to the UV-21R and remembers another choice", () => run(`
  assert.equal(savedRadio(), "uv21r"); savedRadio("ar5rm"); assert.equal(savedRadio(), "ar5rm");
`));
test("carries exactly the apps in apps/, all for this firmware", () => run(`
  radioChoice = "uv21r";
  const names = ["settings", "text", "chan mgr", "search qt scan", "radio watch", "satellite rx", "arcade", "puzzles", "fm"];
  assert.equal(appCatalog().length, 9);
  appCatalog().forEach((app, i) => { assert.ok(sameBytes(app.bytes, file("apps/" + names[i] + ".app")), names[i]); assert.equal(app.hash, profile().abi); assert.ok(app.size + app.tail <= SLOT_BYTES); });
  assert.equal(appCatalog()[4].tail, 512); assert.ok(!profile().pages.includes("picture"));
`));
test("the nine-app button plans nine slots and keeps an installed app in its slot", () => run(`
  radioChoice = "uv21r";
  const names = uv21rBundle().map(a => a.name), state = Array(9).fill(null).map(() => ({ name: "", empty: true }));
  state[4] = { name: "SETTINGS" };
  const plan = presetPlan(names, state);
  assert.equal(plan[4], "app:SETTINGS"); assert.deepEqual([...plan].sort(), names.map(n => "app:" + n).sort());
`));
test("offers this project's firmware for this radio only", () => run(`
  radioChoice = "uv21r";
  const { mine } = firmwareChoices(); assert.equal(mine.length, 1);
  const f = mine[0], bytes = file(f.path);
  assert.equal(bytes.length, f.size); assert.equal(await sha256Hex(bytes), f.sha);
  await chooseFirmware(bytes, f.file); assert.equal(firmwareChoice.madeFor, "uv21r");
  for (const id of ["ar5rm", "uv5rm", "plus", "uv25"]) {
    radioChoice = id; assert.ok(firmwareChoices().others.some(o => o.id === "uv21r"));
    await assert.rejects(chooseFirmware(bytes, f.file), /made for the UV-21R/);
    assert.throws(() => addAppFile(file("apps/arcade.app"), "arcade.app"), /made for the UV-21R/);
  }
`));
test("the AR-5RM keeps its own apps", () => run(`
  radioChoice = "ar5rm"; assert.ok(appCatalog().some(a => a.name === "SPECTRUM"));
  radioChoice = "uv21r"; assert.throws(() => addAppFile(bundledApps()[0].bytes, "x.app"), /made for the AR-5RM/);
`));
test("offers the startup pictures in cps/pictures, for this radio only", () => {
  const gallery = page.match(/<div data-has="allApps">\s*<p[^>]*id="readyTitle"[\s\S]*?<div id="readyPictures"[\s\S]*?<\/div>/)[0];
  const offered = [...gallery.matchAll(/data-picture="([^"]+)"><img src="data:image\/png;base64,([^"]+)"/g)];
  const files = fs.readdirSync(path.join(root, "cps", "pictures")).sort();
  assert.deepEqual(offered.map(m => m[1] + ".png").sort(), files);
  for (const [, name, data] of offered) {
    const png = Buffer.from(data, "base64");
    assert.ok(png.equals(fs.readFileSync(path.join(root, "cps", "pictures", name + ".png"))), name);
    assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], [128, 160], name);
  }
  return run(`radioChoice = "uv21r"; assert.ok(has("allApps")); assert.equal(artSize().width, 128); assert.equal(artSize().height, 160); radioChoice = "ar5rm"; assert.ok(!has("allApps"));`);
});
