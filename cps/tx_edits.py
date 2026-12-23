"""Changes to the CPS: the band lock can be set here, and "TX blocked" follows it instead of a fixed US plan.

The AR-5RM Radio Mod CPS has the same changes. They are here until SOURCE_COMMIT in build_cps.py is a commit that has them.
"""
EDITS = [
    ("// Transmit plan built into the firmware. Outside it the radio shows TX PROHIBITED.\n", "// The transmit plan of firmwares whose band lock this CPS doesn't set. Outside it the radio shows TX PROHIBITED.\n"),
    ("[151.82e6, 151.94e6], [154.57e6, 154.6e6]];\n", """[151.82e6, 151.94e6], [154.57e6, 154.6e6]];
// The AR-5RM and UV-21R transmit wherever the factory calibrated their power, except on airband (tx_bands.rs), unless the band lock narrows it (BandLock in radio.rs).
const TX_BANDS = [[137e6, 174e6], [220e6, 224.999999e6], [400e6, 520e6]], UNLOCKED = 9;
const BAND_LOCKS = [
  ["CE amateur", [[144e6, 146e6], [430e6, 440e6]]],
  ["FCC amateur, FRS, GMRS and MURS", TX_PLAN],
  ["UK amateur", [[144e6, 148e6], [430e6, 440e6]]],
  ["137-174 and 400-430 MHz", [[137e6, 174e6], [400e6, 430e6]]],
  ["137-174 and 400-438 MHz", [[137e6, 174e6], [400e6, 438e6]]],
  ["PMR446", [[446.00625e6, 446.19375e6]]],
  ["GMRS, FRS and MURS", [[462.55e6, 462.725e6], [467.55e6, 467.725e6], ...[151.82e6, 151.88e6, 151.94e6, 154.57e6, 154.6e6].map(hz => [hz, hz])]],
  ["Canadian amateur", [[144e6, 148e6], [430e6, 450e6]]],
  ["No transmitting", []],
  ["Unlocked", TX_BANDS],
];
"""),
    ("const txAllowed = c => { const hz = txHz(c); return hz === null || TX_PLAN.some(", """function txPlan() {
  if (!settingFields().some(field => field.key === "bandlock")) return TX_PLAN;
  return BAND_LOCKS[settingsRecord || "bandlock" in settingEdits ? currentSetting("bandlock") : UNLOCKED][1];
}
const txAllowed = c => { const hz = txHz(c); return hz === null || txPlan().some("""),
    ("""t.title = "Outside the radio's transmit plan";""", """t.title = "Outside the bands this radio can transmit on";"""),
    ("""about: "The radio only receives, on every channel." },\n""", """about: "The radio only receives, on every channel." },
  { key: "bandlock", at: 29, group: 1, min: 0, max: 9, options: BAND_LOCKS.map(([name]) => name), label: "Transmit bands", about: "Unlocked is 137-174, 220-225 and 400-520 MHz. Airband is always blocked. The others limit it to one plan." },\n"""),
    ("Battery calibration, the band lock and the device ID can only", "Battery calibration and the device ID can only"),
    ("  else settingEdits[key] = value;\n  renderSettings();\n", "  else settingEdits[key] = value;\n  if (key === \"bandlock\") render();\n  renderSettings();\n"),
    ("  settingsRecord = record.slice();\n", "  const plan = txPlan();\n  settingsRecord = record.slice();\n"),
    ("if (settingValue(key, settingsRecord) === value) delete settingEdits[key];\n  if (!tuneDirty", "if (settingValue(key, settingsRecord) === value) delete settingEdits[key];\n  if (txPlan() !== plan) render();\n  if (!tuneDirty"),
    ("/* The AR-5RM's settings with some left out, changed or added, and its keys limited to the codes there are. */\nfunction settingsLike({ without = [], change = {}, add = [], keys }) {",
     "/* The AR-5RM's settings with some left out, changed or added, and its keys limited to the codes there are.\n   The band lock is left out unless asked for: other firmwares may have other plans. */\nfunction settingsLike({ without = [], change = {}, add = [], keys, bandlock = false }) {"),
    ("SETTING_FIELDS.filter(f => !without.includes(f.key))", "SETTING_FIELDS.filter(f => !without.includes(f.key) && (bandlock || f.key !== \"bandlock\"))"),
    ("settings: settingsLike({ keys: KEY_FUNCTIONS.filter(f => f.code !== 12) }),", "settings: settingsLike({ keys: KEY_FUNCTIONS.filter(f => f.code !== 12), bandlock: true }),"),
]
