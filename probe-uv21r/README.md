# UV-21R bring-up probe

A small ARMv6-M program for the application slot (0x08001000) that reports over the programming
cable (USART1 PA9/PA10, 115200 8N1). `src/main.rs` is round 15: it lights the
LED through the RF chip's GPIOs, then drops pins one at a time with the knob off to find the power hold.
Earlier rounds were not kept as separate files; their helpers are still in `main.rs` and their results are
in `../docs/HARDWARE.md`.

It writes only the RF chip's GPIO register (0x33), never the NOR, and never transmits.

```
cargo +1.99.1 build --release --offline --target thumbv6m-none-eabi --target-dir C:/t/diag-tgt
python ../tools/elf2bin.py C:/t/diag-tgt/thumbv6m-none-eabi/release/uv21diag diag.bin
python ../tools/wrap_bf.py diag.bin DIAG.BF PATH_TO_FACTORY_IMAGES
```

Build with `RUSTFLAGS="-C link-arg=-Tlink.x"`. Flash it with `flash_bf.py` like any `.BF`, then
listen on the port.
