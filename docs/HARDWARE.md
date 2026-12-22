# UV-21R (NRF) hardware notes

Measured on one radio in December 2026: factory firmware `UV21NRF v0.07`, main board `BF_UV21_HD_V1.1 2023-12-28`,
FCC ID 2AJGM-UV21R.

The board is wired like the Baofeng UV-K6/K61. A public copy of the
[UV-K6 vendor source](https://github.com/cnt7/BAOFENG-UV-K6-Firmware) (`BSP/Board.c`, `BSP/BoardFun.c`,
`Driver/keyboard.c`, `Driver/DevFD6818.c`) and
[bf-k61-firmware-aura](https://github.com/sophiel-meow/bf-k61-firmware-aura) are good references. The storage layout
is the UV-5RH family's.

## Chips

| Part | What it is | How we know |
|---|---|---|
| Processor | AT32F421C8, Cortex-M4, 64 KB flash, 16 KB RAM. Marked `S99?A-002` | CPUID `410FC241`, IDCODE `50020100` |
| RF | FD6818 | marking; chip ID `0x4819` |
| FM broadcast | RDA5807 | chip ID `0x5804` |
| Screen | ST7735S, 128x160, mounted upright (MADCTL `0x00`) | display ID `7C89F0` |
| Storage | 2 MB SPI NOR | JEDEC `C4 60 15` |

## Pin map

| Function | Pins |
|---|---|
| RF chip | SCK PB5, SDIO PB6, LE PB3 |
| FM chip | SCL PA4, SDA PB6 (shared with the RF chip) |
| Receive band switch | **PA14** below 300 MHz, **PA13** above |
| Transmit band switch | RF chip **GPIO3** below 300 MHz, **GPIO2** above (register `0x33`) |
| Red / green LED | RF chip GPIO5 / GPIO4 |
| Speaker amplifier | PB2, on when high |
| Light | PB7, on when high |
| Screen | SCK PB13, MOSI PB15, DC PC15, CS PB12, reset PB8, backlight PF7 |
| Storage | PA5, PA6, PA7, CS PA2 |
| Keypad columns (inputs, pull-up) | PB4, PB10, PB11, PB9, **PB0** |
| Keypad rows (pulled low in turn) | PC13, PC14, PB14, PF6 |
| Side keys | pull a row to ground: top PC14, middle PB14, bottom PF6 |
| PTT | PA10, low when pressed. Also the cable's data line and on the headset jack |
| Power knob | PA15, low when on |
| Power hold | PA8, high keeps the radio on |
| Cable | PA9 out, PA10 in |

| Row | PB4, PB10, PB11, PB9 | PB0 |
|---|---|---|
| PC13 | `1` `2` `3` `*` | VFO/MR |
| PC14 | `4` `5` `6` `0` | OK |
| PB14 | `7` `8` `9` `#` | A/B |
| PF6 | UP DOWN MENU EXIT | |

## The receive band switch

Turn off both receive switches before transmitting, and wait until transmit ends to turn one on again.
Everything is off in between.

PA13 and PA14 are also the debug pins. At power-on PA13 is pulled up and PA14 down, which leaves the VHF path
off. The radio still receives strong stations that way, so it's easy to miss. Level read from the RF chip,
averaged, in dB:

| Frequency | Both off | PA13 on | PA14 on |
|---|---|---|---|
| 88.0 MHz | 19.1 | 20.7 | **37.1** |
| 118.0 MHz | 18.7 | 21.3 | **39.4** |
| 156.0 MHz | 18.1 | 20.4 | **38.2** |
| 430.0 MHz | 21.0 | **26.9** | 25.7 |
| 446.0 MHz | 21.2 | **26.2** | 24.7 |

## Transmit

- **Power word** (register `0x36`): factory calibration byte in the top half. The bottom half is `0xFF` for High and Mid,
  and `0xD7` for Low, or `0xC3` from 155 to 175 MHz.
- **Calibration** is in storage at `0xF000` (High), `0xF040` (Mid) and `0xF080` (Low). `0x00` or `0xFF` there means blank, and
  the firmware then refuses to transmit.
- **Microphone gain** is RF chip register `0x7D`, bits 4:0. Keep the upper bits at Baofeng's `0xE940` (its start value is
  `0xE952`). With `0xE920`, as in v1.0.0 and v1.0.1, the carrier was sent without voice.
- **Battery table** at `0xF200`. Below its first entry the UV-K6 firmware refuses to transmit, and so does this one.
- **Tones** can put the RF chip in its transmit state on their own. The firmware allows them only after the
  normal transmit start, which turns the receive switches off.

## Bootloader

Baofeng's usual KDH bootloader fills the first 4 KB, and firmware starts at `0x08001000`. Flashing doesn't
write the bootloader. It takes the same `.BF` files and frames as the UV-5RH family.

**Flash mode:** battery out for 10 seconds, then hold both side keys while turning on. Without taking the battery out,
the radio didn't reach the bootloader once custom firmware was running.

## Storage used by the firmware

Channels are at `0x0000`, settings at `0x9000`, and factory calibration from `0xF000`. The nine app slots start at
`0x14C000`, 32 KB each.

Apps are linked to run at `0x200001D0`. If a firmware change moves that memory, every app crashes, so `memory.x`
checks the address when the firmware is linked.
