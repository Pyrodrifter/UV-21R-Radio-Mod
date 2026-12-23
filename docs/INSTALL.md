# Installing from the command line

[Back to the README](../README.md)

The [CPS](../README.md#install) is the easy way. These commands do the same job.

You need:

- a Baofeng programming cable
- [Python](https://www.python.org/downloads/) with pyserial: `python -m pip install pyserial`
- this project: **Code** → **Download ZIP** on the [project page](https://github.com/Pyrodrifter/UV-21R-Radio-Mod), then unpack it

Run everything from the unpacked folder, and change `COM7` to your port.

## Back up a factory radio

Do this while it still runs the factory firmware. Turn it on normally. This only reads:

```
python tools/radio_read.py COM7 backup/factory_memory.img
```

This saves the channels and settings, not the factory firmware.

## Enter flash mode

Take the battery out for 10 seconds and put it back. Hold **both side keys below PTT** and
turn the radio on. The screen stays dark and the light comes on. Check that it answers (this writes nothing):

```
python tools/bootloader_probe.py COM7
```

## Flash the firmware

```
python tools/flash_bf.py firmware/UV-21R_NRF_v1.0.3.BF COM7 0fda0d6da593f7ae
```

## Install the apps

Wait for the home screen, then:

```
python tools/install_apps.py COM7 apps backup/slots
```

To update later, repeat this from flash mode on, with a new name for the `backup/slots` folder. Your channels,
settings, messages and scores stay.

> [!IMPORTANT]
> **Unplug the cable before you transmit**, and always have an antenna or a dummy load fitted.
