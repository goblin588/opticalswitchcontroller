from pathlib import Path
from fpga_serial.serial_link import SerialLink
from fpga_serial.commands import FPGA
import sys

def main():
    port = sys.argv[1] if len(sys.argv) > 1 else '/dev/ttyUSB0'
    root = Path(__file__).resolve().parents[1]
    macro_file = root / "assets" / "terminal_macros.txt"

    ser = SerialLink(port=port, baud_rate=115200)
    ser.connect()

    fpga = FPGA(ser, macro_file)

    def show_commands():
        print("Available commands:", ", ".join(fpga.macros.keys()))

    show_commands()
    try:
        while True:
            n = input("\nEnter command (h=help, e=exit): ").strip()
            if n.lower() == 'h':
                show_commands()
            elif n.lower() == 'e':
                break
            elif n in fpga.macros:
                r = fpga.query(n)
                print(r)
            else:
                print(f"'{n}' is not a valid command")
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        ser.disconnect()

if __name__ == "__main__":
    main()