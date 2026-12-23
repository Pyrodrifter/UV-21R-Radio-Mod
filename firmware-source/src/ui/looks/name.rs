//! Large text for the UV-21R's narrow screen, where a channel name is the
//! largest thing: as wide as fits, and on two lines if it is long.

use super::list::fill;
use embedded_graphics::image::GetPixel;
use embedded_graphics::mono_font::MonoFont;
use embedded_graphics::pixelcolor::{BinaryColor, Rgb565};
use embedded_graphics::prelude::*;

/// `s` from `x`, its capitals centred on `mid`, each pixel of the font `sx`
/// halves wide and `sy` halves tall, and `bold` wider. Returns the x after it.
#[inline(never)]
pub(super) fn line<D>(lcd: &mut D, s: &str, font: &MonoFont, mut x: i32, mid: i32, (sx, sy, bold): (i32, i32, i32), color: Rgb565) -> i32
where
    D: DrawTarget<Color = Rgb565>,
{
    let (w, h) = (font.character_size.width as i32, font.character_size.height as i32);
    // The rows capitals fill: 1 to 7 in 6x10, 3 to 13 in 9x18, 0 to 13 in digits of 15.
    let middle = font.baseline as i32 + 1 + match h { 10 => 1, 18 => 3, _ => 0 };
    let top = mid - middle * sy / 4;
    let columns = font.image.size().width as i32 / w;
    for c in s.chars() {
        let glyph = font.glyph_mapping.index(c) as i32;
        let corner = Point::new(glyph % columns * w, glyph / columns * h);
        for at in 0..w * h {
            let (px, py) = (at % w, at / w);
            if font.image.pixel(corner + Point::new(px, py)) == Some(BinaryColor::On) {
                let (l, t) = (px * sx / 2, py * sy / 2);
                fill(lcd, x + l, top + t, (px + 1) * sx / 2 - l + bold, (py + 1) * sy / 2 - t, color);
            }
        }
        x += w * sx / 2;
    }
    x
}

/// `name` as one line up to `fits` letters, else as two, split at the space nearest its middle.
#[inline(never)]
#[allow(dead_code)]
pub(super) fn split(name: &str, fits: usize) -> [&str; 2] {
    let len = name.len();
    if len > fits {
        // From the middle outwards.
        for d in 0..len {
            let at = if d & 1 == 0 { (len + d) / 2 } else { (len - d) / 2 };
            if let (Some(a), Some(b)) = (name.get(..at), name.get(at + 1..)) {
                if name.as_bytes()[at] == b' ' {
                    return [a, b];
                }
            }
        }
    }
    [name, ""]
}

/// Where the lines of a name start in the room they have.
#[derive(Clone, Copy, PartialEq)]
#[allow(dead_code)]
pub(super) enum Align {
    Left,
    Centre,
    Right,
}

/// The lines of a name around `mid`, `gap` pixels from one's middle to the
/// next, each letter up to twice (three times for the 6x10 font) as wide.
#[inline(never)]
#[allow(dead_code)]
pub(super) fn draw<D>(lcd: &mut D, lines: [&str; 2], font: &MonoFont, (x, w): (i32, i32), (mid, gap): (i32, i32), (sy, bold): (i32, i32), align: Align, color: Rgb565)
where
    D: DrawTarget<Color = Rgb565>,
{
    let letter = font.character_size.width as i32;
    let longest = lines[0].len().max(lines[1].len()).max(1) as i32;
    let mut sx = 2 * w / (letter * longest);
    // The 6x10 font's strokes are a pixel wide: only whole sizes keep them even.
    sx = if letter == 6 { (sx & !1).clamp(2, sy) } else { sx.clamp(2, 4) };
    let two = !lines[1].is_empty();
    for (n, s) in lines.into_iter().enumerate() {
        let room = w - s.len() as i32 * (letter * sx / 2);
        let x = x + match align { Align::Left => 0, Align::Centre => (room + sx / 2) / 2, Align::Right => room };
        let mid = if !two { mid } else if n == 0 { mid - gap / 2 } else { mid + gap - gap / 2 };
        line(lcd, s, font, x, mid, (sx, sy, bold), color);
    }
}
