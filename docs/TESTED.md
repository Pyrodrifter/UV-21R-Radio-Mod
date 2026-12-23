# What has been tested

[Back to the README](../README.md)

What has run on a real radio, and what hasn't.

| Status | What |
|---|---|
| **Checked on the radio** | FM, VHF and UHF receive, airband AM, FM broadcast, transmit with voice on VHF and UHF, every key, the light, the red and green LEDs, switching off, and saving settings and channels |
| **Checked on the radio** | The CPS: reading and writing channels, settings, themes, the startup picture, a startup animation and an app, each read back and compared, and flashing the firmware |
| **Checked on the radio** | All six UIs, each flashed in turn: the screens, the centre key and the hold keys work, and channels, settings and apps read back intact |
| **With PTT, into a dummy load** | The airband block, in v1.0.3: the radio refuses to transmit on 136-137 and 225-260 MHz, and an SDR saw nothing there. The check in the finished firmware was also run on 480,000 frequencies from 0 to 1,200 MHz |
| **Not measured** | **Transmit power.** Low, Mid and High use the radio's own factory calibration and Baofeng's drive settings, but nobody has put a power meter on it. Only Low has been listened to |
| **Not tested** | **The low-battery limit.** Below about 6.0 V the radio shows `TX PROHIBITED` instead of transmitting, by the same rule as Baofeng's UV-K6 firmware. It hasn't been tried with a flat battery |
| **Not tested** | TEXT, RADIO WATCH and SATELLITE RX on the air |
