# Optical Switch Controller

Python CLI for sending commands to an FPGA-based optical switch controller over USB-UART serial.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)

## Install

```bash
uv sync
```

## Usage

```bash
uv run src/main.py [port]
```

`port` defaults to `/dev/ttyUSB0`. On Windows use e.g. `COM3`.

```
Available commands: Version, Help, Size, Csum, Readtick, Readstatus, ReadFPGAV,
                    Writepre, Writefir, Writedwell, Writesec, WriteCon, MonOp,
                    Aux, ReadParam, LoadDef, EepromEr, EepromWr

Enter command (h=help, e=exit): Version
```

- `h` — list available commands
- `e` — exit (also Ctrl+C)

## Serial settings

| Parameter | Value |
|-----------|-------|
| Baud rate | 115200 |
| Data bits | 8 |
| Parity    | None |
| Stop bits | 1 |

## Macro file format

Commands are defined in `assets/terminal_macros.txt`. Each command follows the format:

```
@CommandName=0xHH,0xHH#010
```

`#010` is the terminal macro file terminator. The controller strips it and sends `@CommandName=0xHH,0xHH\n` over serial.

To add a new command, add a line in that format to the macro file — no code changes needed.