//! What apps draw on the UV-21R's upright 128x160 screen, in its own pixels.
//! Apps must be built with `--cfg uv21r` and laid out for it; there is no
//! scaling from 160x128. The emulator compiles this file too.

use embedded_graphics::{
    geometry::{Point, Size},
    image::GetPixel,
    mono_font::MonoFont,
    pixelcolor::{raw::RawU16, BinaryColor, Rgb565},
    prelude::*,
    primitives::Rectangle,
};

fn area(x: i32, y: i32, w: i32, h: i32) -> Rectangle {
    Rectangle::new(Point::new(x, y), Size::new(w as u32, h as u32))
}

pub fn fill_rect<D: DrawTarget<Color = Rgb565>>(
    lcd: &mut D, x: i16, y: i16, w: u16, h: u16, color: Rgb565,
) {
    lcd.fill_solid(&area(x as i32, y as i32, w as i32, h as i32), color).ok();
}

pub fn line<D: DrawTarget<Color = Rgb565>>(
    lcd: &mut D, x0: i16, y0: i16, x1: i16, y1: i16, color: Rgb565,
) {
    let (dx, dy) = (x1 as i32 - x0 as i32, y1 as i32 - y0 as i32);
    let steps = dx.abs().max(dy.abs()).clamp(1, 512);
    for i in 0..=steps {
        let at = |from: i16, d: i32| (from as i32 + (2 * d * i + steps).div_euclid(2 * steps)) as i16;
        fill_rect(lcd, at(x0, dx), at(y0, dy), 1, 1, color);
    }
}

pub fn circle<D: DrawTarget<Color = Rgb565>>(
    lcd: &mut D, x: i16, y: i16, r: u16, color: Rgb565, filled: bool,
) {
    let d = 2 * r as i32;
    let (left, top) = (x as i32 - r as i32, y as i32 - r as i32);
    for p in area(left, top, d, d).points() {
        let (a, b) = (2 * (p.x - left) + 1 - d, 2 * (p.y - top) + 1 - d);
        let far = a * a + b * b;
        if far < d * d && (filled || far >= (d - 2) * (d - 2)) {
            fill_rect(lcd, p.x as i16, p.y as i16, 1, 1, color);
        }
    }
}

pub fn blit<D: DrawTarget<Color = Rgb565>>(
    lcd: &mut D, x: i16, y: i16, w: u16, h: u16, px: &[u16],
) {
    lcd.fill_contiguous(
        &area(x as i32, y as i32, w as i32, h as i32),
        px.iter().map(|&raw| Rgb565::from(RawU16::new(raw))),
    )
    .ok();
}

/// `big` is the 9x18 font, `mid` the 6x10 and `small` the 5x8 one. Returns the
/// x after the text.
pub fn text<D: DrawTarget<Color = Rgb565>>(
    lcd: &mut D, s: &str, x: i16, y: i16, font: u8, fg: Rgb565, bg: Rgb565,
    big: &MonoFont<'_>, mid: &MonoFont<'_>, small: &MonoFont<'_>,
) -> u16 {
    let f = match font {
        2 => big,
        1 => mid,
        _ => small,
    };
    let (w, h) = (f.character_size.width as i32, f.character_size.height as i32);
    let per_row = f.image.size().width as i32 / w;
    let mut x = x as i32;
    for c in s.chars() {
        let index = f.glyph_mapping.index(c) as i32;
        let from = Point::new(index % per_row * w, index / per_row * h);
        let cell = area(x, y as i32, w, h);
        lcd.fill_contiguous(&cell, cell.points().map(|p| {
            if f.image.pixel(p - cell.top_left + from) == Some(BinaryColor::On) { fg } else { bg }
        }))
        .ok();
        x += w;
    }
    x as u16
}
