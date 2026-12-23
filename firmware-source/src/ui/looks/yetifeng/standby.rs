//! The home screen of bryceroyal's Yetifeng5RM firmware (GPL-3.0), with its
//! colours taken from the theme. Text sits on a grid of 5x8 cells, 25 across
//! and 20 down. The side you're on is 13 rows of it and the other side two.

use super::font::{mix, quiet, text, text_right};
use super::list::fill;
use super::theme;
use super::{ascii_str, freq_text, icons, name, num, TextBuf, SCREEN_H, SCREEN_W};
use crate::app::{self, ChannelDisplayMode};
use crate::device::radio::{Modulation, Power, SubAudio};
use core::fmt::Write as _;
use embedded_graphics::pixelcolor::Rgb565;
use embedded_graphics::prelude::*;

const CW: i32 = 5;
const RH: i32 = 8;

const BAND_BIG: i32 = 13 * RH;
const BAND_SMALL: i32 = 2 * RH;
/// Columns in a band: the RX/TX badge, the side and channel, and the other side's name.
const LABEL_X: i32 = 3 * CW;
const NAME_X: i32 = 9 * CW;

const MARGIN: i32 = 4;
const METER_RULE_Y: i32 = 139;
const METER_TOP: i32 = METER_RULE_Y + 2;
const METER_H: i32 = 17;
const SEG_PITCH: i32 = 5;
const S_METER_SEGS: u8 = 13;
const S_METER_X: i32 = SCREEN_W - MARGIN - S_METER_SEGS as i32 * SEG_PITCH + 1;
const MIC_BAR_SEGS: u8 = 18;
const MIC_BAR_X: i32 = MARGIN + 20;

#[derive(Clone, Copy, PartialEq)]
struct Snapshot {
    transmitting: bool,
    /// The status line's flags, and the seconds since PTT was pressed.
    flags: [bool; 4],
    seconds: u32,
    master: usize,
    /// How much of a number is typed: DTMF (0 when not dialling), channel, frequency.
    typed: [usize; 3],
    notice: [bool; 2],
    sides: [Side; 2],
}

#[derive(Clone, Copy, PartialEq)]
struct Side {
    freq_hz: u32,
    channel: Option<u16>,
    modulation: Modulation,
    power: Power,
    tones: [SubAudio; 2],
    offset_hz: u32,
    dir: u8,
    wide: bool,
    reversed: bool,
}

impl Snapshot {
    fn capture(app: &app::App) -> Self {
        let side = |i: usize| Side {
            freq_hz: shown_hz(app, i),
            channel: app.side_is_channel_mode(i).then(|| app.side_channel_num(i)),
            modulation: app.side_modulation(i),
            power: app.side_power(i),
            tones: [app.side_subaudio_tx(i), app.side_subaudio_rx(i)],
            offset_hz: app.side_offset_hz(i),
            dir: app.side_freq_dir(i),
            wide: app.side_wide_band(i),
            reversed: app.side_reversed(i),
        };
        Snapshot {
            transmitting: app.is_transmitting(),
            flags: [app.power_save_active(), app.dual_standby_enabled(), app.vox_enabled(), app.is_key_locked()],
            seconds: if app.is_transmitting() { app.tx_elapsed_seconds() } else { 0 },
            master: app.master_index(),
            typed: [
                if app.dtmf_dial_active() { 1 + app.dtmf_dial_len() } else { 0 },
                app.channel_input_len(),
                app.freq_input_len(),
            ],
            notice: [app.tx_prohibited(), app.no_channels_notice()],
            sides: [side(0), side(1)],
        }
    }
}

#[derive(Clone, Copy, PartialEq)]
enum Badge {
    None,
    Rx,
    Tx,
    LastSignal,
}

#[derive(Clone, Copy, PartialEq)]
pub(super) struct Meter {
    tx: bool,
    live: bool,
    level: u8,
    dbm: Option<i32>,
    side: Option<usize>,
}

pub(super) struct Cache {
    snap: Option<Snapshot>,
    battery: (u8, u16),
    badges: [Badge; 2],
    meter: Option<Meter>,
}

impl Cache {
    pub fn new() -> Self {
        Cache { snap: None, battery: (0, 0), badges: [Badge::None; 2], meter: None }
    }
}

/// Side `i`'s frequency: the one it is transmitting on, if it is.
fn shown_hz(app: &app::App, i: usize) -> u32 {
    if app.is_transmitting() && i == app.master_index() {
        app.side_tx_freq_hz(i)
    } else {
        app.side_freq_hz(i)
    }
}

fn band_top(master: usize, i: usize) -> i32 {
    match (i, master) {
        (0, _) => RH,
        (_, 0) => RH + BAND_BIG + 1,
        _ => RH + BAND_SMALL + 1,
    }
}

pub fn draw_standby<D>(lcd: &mut D, app: &app::App, cache: &mut Cache)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    let snap = Snapshot::capture(app);
    let noticed = snap.notice != [false; 2];
    // Changing sides moves both bands; a notice covers them.
    let prev = cache.snap.filter(|p| p.master == snap.master && p.notice == snap.notice);
    let fresh = prev.is_none();
    if fresh {
        fill(lcd, 0, 0, SCREEN_W, SCREEN_H, t.bg);
        fill(lcd, 0, band_top(snap.master, 1) - 1, SCREEN_W, 1, t.line);
        meter_rule(lcd);
    }
    if fresh || !noticed {
        let status = |s: &Snapshot| (s.flags, s.transmitting, s.seconds);
        if prev.as_ref().map(status) != Some(status(&snap)) {
            draw_flags(lcd, app, &snap);
        }
        for i in 0..2 {
            if prev.map(|p| (p.sides[i], p.typed)) != Some((snap.sides[i], snap.typed)) {
                let top = band_top(snap.master, i);
                if i == snap.master {
                    draw_big_band(lcd, app, i, top);
                } else {
                    draw_small_band(lcd, app, i, top);
                }
            }
        }
        if noticed {
            let (label, color) = if snap.notice[0] { ("TX PROHIBITED", t.alert) } else { ("NO CHANNELS", t.warn) };
            draw_notice(lcd, label, color);
        }
        cache.snap = Some(snap);
    }

    let battery = (app.battery_bars(), app.battery_voltage_cv());
    if fresh || cache.battery != battery {
        cache.battery = battery;
        draw_battery(lcd, battery);
    }
    for i in 0..2 {
        let badge = badge(app, i);
        if fresh || cache.badges[i] != badge {
            cache.badges[i] = badge;
            draw_badge(lcd, badge, band_top(snap.master, i));
        }
    }
    draw_meter(lcd, app, &mut cache.meter, fresh);
}

fn draw_notice<D>(lcd: &mut D, label: &str, color: Rgb565)
where
    D: DrawTarget<Color = Rgb565>,
{
    let bg = theme::t().bg;
    const W: i32 = 22 * CW;
    let x = (SCREEN_W - W) / 2;
    fill(lcd, x, 7 * RH, W, 6 * RH, bg);
    icons::draw_outline(lcd, Point::new(x, 7 * RH), Size::new(W as u32, 6 * RH as u32), color);
    for (n, line) in name::split(label, 0).into_iter().enumerate() {
        text(lcd, line, (SCREEN_W - line.len() as i32 * 2 * CW) / 2, (8 + 2 * n as i32) * RH, 2, color, bg);
    }
}

// the status line

const FLAGS_W: i32 = 80;

fn draw_flags<D>(lcd: &mut D, app: &app::App, snap: &Snapshot)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    fill(lcd, 0, 0, FLAGS_W, RH, t.bg);
    let [saving, dual, vox, locked] = snap.flags;
    let mut x = 0;
    if snap.transmitting {
        let mut time: TextBuf<8> = TextBuf::new();
        num(&mut time, snap.seconds / 60, 2);
        time.write_str(":").ok();
        num(&mut time, snap.seconds % 60, 2);
        x = text(lcd, time.as_str(), x, 0, 1, t.alert, t.bg) + CW;
    }
    let mode = app.chan_mode_short();
    let mode_x = FLAGS_W - 1 - mode.len() as i32 * CW;
    if locked {
        for (dx, y, w, h) in [(1, 0, 5, 1), (0, 1, 1, 2), (6, 1, 1, 2), (0, 3, 7, 4)] {
            fill(lcd, x + dx, y, w, h, t.warn);
        }
        x += 2 * CW;
    }
    for (on, label, color) in [
        (dual && !snap.transmitting, "DW", t.accent),
        (vox, "VOX", t.warn),
        (saving && !snap.transmitting, "PS", t.dim),
    ] {
        // Those that fit.
        if on && x + label.len() as i32 * CW < mode_x {
            x = text(lcd, label, x, 0, 1, color, t.bg) + CW;
        }
    }
    text(lcd, mode, mode_x, 0, 1, t.accent, t.bg);
}

fn draw_battery<D>(lcd: &mut D, (bars, cv): (u8, u16))
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    const W: i32 = 18;
    let x = SCREEN_W - W;
    fill(lcd, FLAGS_W, 0, SCREEN_W - FLAGS_W, RH, t.bg);
    let mut volts: TextBuf<8> = TextBuf::new();
    num(&mut volts, cv as u32 / 100, 1);
    volts.write_str(".").ok();
    num(&mut volts, cv as u32 / 10 % 10, 1);
    volts.write_str("V").ok();
    text(lcd, volts.as_str(), x - CW - volts.as_str().len() as i32 * CW, 0, 1, t.dim, t.bg);
    icons::draw_outline(lcd, Point::new(x, 0), Size::new(W as u32 - 2, 7), t.dim);
    fill(lcd, x + W - 2, 2, 2, 3, t.dim);
    for slot in 0..bars.min(4) as i32 {
        fill(lcd, x + 2 + slot * 3, 2, 2, 3, if bars < 2 { t.alert } else { t.ok });
    }
}

// the two sides

fn badge(app: &app::App, i: usize) -> Badge {
    if app.is_transmitting() && i == app.master_index() {
        Badge::Tx
    } else if i == app.watching_index() && (app.is_monitor() || app.rssi_open()) {
        if app.rx_blink_on() { Badge::Rx } else { Badge::None }
    } else if app.last_signal_side() == Some(i) {
        Badge::LastSignal
    } else {
        Badge::None
    }
}

fn draw_badge<D>(lcd: &mut D, badge: Badge, top: i32)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    let (label, fg, bg) = match badge {
        Badge::None => ("  ", t.bg, t.bg),
        Badge::Rx => ("RX", t.accent, t.bg),
        Badge::Tx => ("TX", t.bg, t.alert),
        Badge::LastSignal => (">>", t.accent, t.bg),
    };
    text(lcd, label, 0, top, 1, fg, bg);
}

/// "A 001", "B VFO", or the channel number being typed.
fn draw_label<D>(lcd: &mut D, app: &app::App, i: usize, top: i32)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    let mut label: TextBuf<8> = TextBuf::new();
    label.write_str(if i == 0 { "A " } else { "B " }).ok();
    let typed = if i == app.master_index() { app.channel_input_len().min(3) } else { 0 };
    if typed > 0 {
        for at in 0..3 {
            if at + typed < 3 {
                label.write_str("-").ok();
            } else {
                num(&mut label, app.freq_input_digit(at + typed - 3) as u32, 1);
            }
        }
    } else if app.side_is_channel_mode(i) {
        num(&mut label, app.side_channel_num(i) as u32 + 1, 3);
    } else {
        label.write_str("VFO").ok();
    }
    text(lcd, label.as_str(), LABEL_X, top, 1, if typed > 0 { t.warn } else { t.dim }, t.bg);
}

/// The channel name, where the display mode shows it.
fn shown_name<'a>(app: &'a app::App, i: usize) -> &'a str {
    if app.channel_display_mode() != ChannelDisplayMode::Frequency && app.side_is_channel_mode(i) {
        app.side_name_str(i)
    } else {
        ""
    }
}

/// The side you're not on: its name and frequency, or the DTMF number being typed.
fn draw_small_band<D>(lcd: &mut D, app: &app::App, i: usize, top: i32)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    fill(lcd, LABEL_X, top, SCREEN_W - LABEL_X, RH, t.bg);
    fill(lcd, 0, top + RH, SCREEN_W, RH, t.bg);
    if app.dtmf_dial_active() {
        let mut number: TextBuf<17> = TextBuf::new();
        number.write_str(">").ok();
        for at in 0..app.dtmf_dial_capacity() {
            let digit = if at < app.dtmf_dial_len() { app.dtmf_dial_digit(at).min(16) } else { 17 };
            number.write_str(ascii_str(&[b"0123456789ABCD*#?-"[digit as usize]])).ok();
        }
        text(lcd, number.as_str(), LABEL_X, top, 1, t.warn, t.bg);
        return;
    }
    draw_label(lcd, app, i, top);
    let name = shown_name(app, i);
    text(lcd, name, NAME_X, top, 1, t.text, t.bg);
    if name.is_empty() || app.channel_display_mode() == ChannelDisplayMode::NameFreq {
        let mut freq: TextBuf<12> = TextBuf::new();
        freq_text(&mut freq, app.side_freq_hz(i), 5);
        text_right(lcd, freq.as_str(), if name.is_empty() { top } else { top + RH }, 1, quiet(), t.bg);
    }
}

/// The side you're on: tags, the name or frequency, and two lines about it.
fn draw_big_band<D>(lcd: &mut D, app: &app::App, i: usize, top: i32)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    fill(lcd, LABEL_X, top, SCREEN_W - LABEL_X, RH, t.bg);
    fill(lcd, 0, top + RH, SCREEN_W, RH + 3, t.bg);
    draw_label(lcd, app, i, top);
    draw_tags(lcd, app, i, top + RH + 2);

    // Six rows for the name or the frequency.
    let y = top + 3 * RH + 4;
    fill(lcd, 0, top + 2 * RH + 2, SCREEN_W, 8 * RH, t.bg);
    let name = shown_name(app, i);
    let hz = shown_hz(app, i);
    let mode = Some(mod_label(app.side_modulation(i)));
    if app.freq_input_len() > 0 {
        // "146.5--", where the big digits go.
        let mut typed: TextBuf<8> = TextBuf::new();
        for at in 0..6 {
            typed.write_str(if at == 3 { "." } else { "" }).ok();
            if at < app.freq_input_len() {
                num(&mut typed, app.freq_input_digit(at) as u32, 1);
            } else {
                typed.write_str("-").ok();
            }
        }
        text(lcd, typed.as_str(), 0, y + RH, 3, t.warn, t.bg);
    } else if name.is_empty() {
        draw_freq(lcd, hz, y + RH, true, mode, t.accent);
    } else {
        // As large as fits: two lines of up to three times the small font, or one of four.
        let both = app.channel_display_mode() == ChannelDisplayMode::NameFreq;
        let lines = name::split(name, if both { 12 } else { 8 });
        let two = !lines[1].is_empty();
        let longest = lines[0].len().max(lines[1].len()).max(1) as i32;
        let size = (SCREEN_W / CW / longest).clamp(2, if two || both { 3 } else { 4 });
        let mut at = if two || both { y } else { y + 3 * RH - 4 * size };
        for line in lines {
            text(lcd, line, 0, at, size, t.accent, t.bg);
            at += RH * size;
        }
        if both {
            draw_freq(lcd, hz, y + 4 * RH, false, mode, t.text);
        }
    }
    draw_info(lcd, app, i, top + 10 * RH + 4);
}

/// Power, width, tone mode, offset direction and reverse, as solid blocks.
fn draw_tags<D>(lcd: &mut D, app: &app::App, i: usize, top: i32)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    let power = match app.side_power(i) {
        Power::Low => ("LOW", t.ok),
        Power::Mid => ("MID", t.warn),
        Power::High => ("HIGH", t.alert),
    };
    let mut x = 0;
    for (label, color) in [
        power,
        (if app.side_wide_band(i) { "WIDE" } else { "NAR" }, quiet()),
        (tone_mode(app.side_subaudio_tx(i), app.side_subaudio_rx(i)), t.accent),
        (shift(app, i), quiet()),
        (if app.side_reversed(i) { "R" } else { "" }, t.alert),
    ] {
        if !label.is_empty() {
            // A pixel of the block to the left of the first letter.
            fill(lcd, x, top, 1, RH, color);
            let end = text(lcd, label, x + 1, top, 1, t.bg, color);
            // And one below, or the feet of the letters would be lost in the black.
            fill(lcd, x, top + RH, end - x, 1, color);
            x = end + CW - 1;
        }
    }
}

/// The way a repeater's input is shifted from its output.
fn shift(app: &app::App, i: usize) -> &'static str {
    match app.side_freq_dir(i) {
        1 if app.side_offset_hz(i) != 0 => "+",
        2 if app.side_offset_hz(i) != 0 => "-",
        _ => "",
    }
}

fn tone_mode(tx: SubAudio, rx: SubAudio) -> &'static str {
    match (tx, rx) {
        (SubAudio::None, SubAudio::None) => "",
        (SubAudio::Ctcss(_), SubAudio::None) => "TONE",
        (SubAudio::Ctcss(_), _) if tx == rx => "TSQL",
        (SubAudio::Dcs { .. }, _) if tx == rx => "DTCS",
        (SubAudio::None, SubAudio::Dcs { .. }) => "DTCS-R",
        (SubAudio::None, _) => "TSQL-R",
        _ => "CROSS",
    }
}

/// Bands by frequency in kHz; the first that fits is the narrowest.
static BANDS: [(u32, u32, &str); 9] = [
    (88_000, 108_000, "FM BC "),
    (108_000, 137_000, "AIR "),
    (144_000, 148_000, "2M "),
    (162_400, 162_551, "WX "),
    (222_000, 225_000, "1.25M "),
    (446_000, 446_200, "PMR446 "),
    (420_000, 450_000, "70CM "),
    (462_550, 462_726, "GMRS "),
    (467_550, 467_726, "GMRS "),
];

/// The band and step, and the transmit frequency where it differs; then the
/// tones and the offset.
fn draw_info<D>(lcd: &mut D, app: &app::App, i: usize, y: i32)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    fill(lcd, 0, y, SCREEN_W, 2 * RH, t.bg);
    let rx = app.side_freq_hz(i);
    let mut line: TextBuf<24> = TextBuf::new();
    if let Some(band) = BANDS.iter().find(|b| (b.0..b.1).contains(&(rx / 1000))) {
        line.write_str(band.2).ok();
    }
    // The step, in 10 Hz: "25K", "12.5K", "6.25K".
    let step = app.range_step_deci_hz();
    num(&mut line, step / 100, 1);
    if step % 100 != 0 {
        line.write_str(".").ok();
        if step % 10 != 0 {
            num(&mut line, step % 100, 2);
        } else {
            num(&mut line, step % 100 / 10, 1);
        }
    }
    line.write_str("K").ok();
    text(lcd, line.as_str(), 0, y, 1, t.dim, t.bg);

    let shift = shift(app, i);
    let tx = app.side_tx_freq_hz(i);
    if !shift.is_empty() && tx != rx {
        let mut line: TextBuf<12> = TextBuf::new();
        line.write_str("TX ").ok();
        freq_text(&mut line, tx, 3);
        text_right(lcd, line.as_str(), y, 1, t.text, t.bg);
    }

    let mut tones: TextBuf<24> = TextBuf::new();
    for (label, tone) in [("T ", app.side_subaudio_tx(i)), ("R ", app.side_subaudio_rx(i))] {
        if tone != SubAudio::None {
            tones.write_str(label).ok();
            put_tone(&mut tones, tone);
            tones.write_str(" ").ok();
        }
    }
    text(lcd, tones.as_str(), 0, y + RH, 1, t.text, t.bg);
    if !shift.is_empty() {
        let mut line: TextBuf<12> = TextBuf::new();
        line.write_str(shift).ok();
        freq_text(&mut line, app.side_offset_hz(i), 3);
        text_right(lcd, line.as_str(), y + RH, 1, t.dim, t.bg);
    }
}

/// "100.0", or "D023N" for DCS.
pub(super) fn put_tone(w: &mut dyn core::fmt::Write, tone: SubAudio) {
    match tone {
        SubAudio::None => {}
        SubAudio::Ctcss(v) => {
            num(w, v as u32 / 10, 1);
            w.write_str(".").ok();
            num(w, v as u32 % 10, 1);
        }
        SubAudio::Dcs { code, inverted } => {
            w.write_str("D").ok();
            for shift in [6, 3, 0] {
                num(w, code as u32 >> shift & 7, 1);
            }
            w.write_str(if inverted { "I" } else { "N" }).ok();
        }
    }
}

pub(super) fn mod_label(modulation: Modulation) -> &'static str {
    match modulation {
        Modulation::Fm => "FM",
        Modulation::Am => "AM",
        Modulation::Usb => "USB",
        Modulation::Cw => "CW",
        Modulation::Cwf => "CWF",
    }
}

/// A frequency across the screen's right, from `top`. Big: three rows high, its
/// last two digits smaller, under the mode. Else two rows, with the last two
/// digits over the mode. Covers what was there.
#[inline(never)]
pub(super) fn draw_freq<D>(lcd: &mut D, hz: u32, top: i32, big: bool, mode: Option<&str>, color: Rgb565)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    let mut head: TextBuf<8> = TextBuf::new();
    head.write_str(if hz < 100_000_000 { " " } else { "" }).ok();
    freq_text(&mut head, hz, 3);
    let mut tail: TextBuf<4> = TextBuf::new();
    num(&mut tail, hz / 10 % 100, 2);
    let (size, tail_size, tail_y, mode_y) = if big { (3, 2, top + RH, top) } else { (2, 1, top, top + RH) };
    let tail_x = SCREEN_W - 2 * CW * tail_size;
    text(lcd, head.as_str(), tail_x - 7 * CW * size, top, size, color, t.bg);
    text(lcd, tail.as_str(), tail_x, tail_y, tail_size, color, t.bg);
    if big {
        fill(lcd, tail_x, top, SCREEN_W - tail_x, RH, t.bg);
    } else {
        fill(lcd, tail_x, mode_y, SCREEN_W - tail_x, RH, t.bg);
    }
    text_right(lcd, mode.unwrap_or(""), mode_y, 1, t.dim, t.bg);
}

// the meter

pub(super) fn meter_rule<D>(lcd: &mut D)
where
    D: DrawTarget<Color = Rgb565>,
{
    fill(lcd, MARGIN, METER_RULE_Y, SCREEN_W - 2 * MARGIN, 1, theme::t().line);
}

fn meter(app: &app::App) -> Meter {
    if app.is_transmitting() {
        let level = (app.mic_level() as u32 * MIC_BAR_SEGS as u32 + 127) / 255;
        return Meter { tx: true, live: true, level: level as u8, dbm: None, side: None };
    }
    let dual = app.dual_standby_enabled();
    let (live, heard) = if app.audio_open() {
        (true, Some((app.watching_index(), app.rssi_dbm())))
    } else {
        (false, app.last_signal_peak())
    };
    Meter {
        tx: false,
        live,
        level: if live { app.s_meter_level() } else { heard.map_or(0, |h| app::s_meter_level_of(h.1)) },
        dbm: heard.map(|h| h.1),
        side: heard.filter(|_| dual).map(|h| h.0),
    }
}

/// The signal, or the microphone while transmitting, in the strip under the
/// rule. The scan page has it too.
#[inline(never)]
pub(super) fn draw_meter<D>(lcd: &mut D, app: &app::App, last: &mut Option<Meter>, fresh: bool)
where
    D: DrawTarget<Color = Rgb565>,
{
    let t = theme::t();
    let meter = meter(app);
    let prev = last.filter(|_| !fresh);
    if prev == Some(meter) {
        return;
    }
    *last = Some(meter);
    let moved = prev.map(|p| p.tx) != Some(meter.tx);
    if moved {
        fill(lcd, 0, METER_TOP, SCREEN_W, METER_H, t.bg);
    }

    // How strong it is over the level, padded to the bar, over the old text.
    let mut first: TextBuf<10> = TextBuf::new();
    let mut line: TextBuf<10> = TextBuf::new();
    if meter.tx {
        first.write_str("MIC").ok();
    } else {
        first.write_str(["", "A ", "B "][meter.side.map_or(0, |i| 1 + (i & 1))]).ok();
        first.write_str(if meter.live { "" } else { "LAST" }).ok();
        if let Some(dbm) = meter.dbm {
            line.write_str(if dbm < 0 { "-" } else { "" }).ok();
            num(&mut line, dbm.unsigned_abs(), 1);
            line.write_str("dBm").ok();
            if meter.live {
                let over = app.s_meter_over_s9_dbm();
                first.write_str(if over > 0 { "S9+" } else { "S" }).ok();
                num(&mut first, if over > 0 { over as u32 } else { app.s_meter_s_number() as u32 }, 1);
            }
        } else {
            line.write_str("--").ok();
        }
        first.write_str("          ").ok();
        line.write_str("          ").ok();
    }
    let color = match meter {
        Meter { tx: true, .. } => t.alert,
        Meter { live: true, .. } => t.text,
        _ => t.dim,
    };
    if moved || !meter.tx {
        text(lcd, first.as_str(), MARGIN, METER_TOP, 1, color, t.bg);
        text(lcd, line.as_str(), MARGIN, METER_TOP + 9, 1, color, t.bg);
    }

    let (x, segs) = if meter.tx { (MIC_BAR_X, MIC_BAR_SEGS) } else { (S_METER_X, S_METER_SEGS) };
    if !moved && prev.map(|p| (p.level, p.live)) == Some((meter.level, meter.live)) {
        return;
    }
    for i in 0..segs {
        // Live, everything up to the level; the last signal heard is one mark.
        let on = if meter.live { i < meter.level } else { i + 1 == meter.level };
        let color = match i as i32 * S_METER_SEGS as i32 / segs as i32 {
            _ if !on => t.line,
            0..=3 => t.dim,
            4..=7 => mix(t.dim, t.accent),
            8..=10 => t.accent,
            _ => t.ok,
        };
        let h = (i as i32 + 1).min(10);
        fill(lcd, x + i as i32 * SEG_PITCH, METER_TOP + METER_H - 1 - h, SEG_PITCH - 1, h, color);
    }
}
