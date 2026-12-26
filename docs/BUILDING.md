# Building from source

[Back to the README](../README.md)

For developers.

Needs [Rust](https://rustup.rs) 1.99.1 with the `thumbv7em-none-eabi` target:

```
sh tools/build.sh C:/t/uv21 C:/t/uv21/out PATH_TO_FACTORY_IMAGES
```

`firmware-source` is the AR-5RM firmware with a `uv21r-nrf` feature. The port itself left its AR-5RM
and UV-5RM builds byte for byte the same. The last argument is a folder of Baofeng `.BF` files, such as the ones in
[Baofeng-UV-5RM-5RH-RE](https://github.com/amoxu/Baofeng-UV-5RM-5RH-RE/tree/main/factory_firmware), which the packer
checks itself against. The firmware builds to the same bytes from any folder. Some apps don't, because the folder's
path changes the order of their code.

- [UI builder](../tools/build_uis.py): makes the firmware and pictures for every UI.
- [Screen emulator](../tools/emulator/README.md): run the screens and apps on a PC.
- [Hardware notes](HARDWARE.md): the pin map and how it was found.
- [BaoForge](https://github.com/Pyrodrifter/Radio-Mod-CPS): the CPS for this radio and the others. It takes the firmware, apps and pictures from here.
- [Release list](../tools/make_update_manifest.py): writes `updates.json`, which the CPS's **Updates** page reads from a release.
