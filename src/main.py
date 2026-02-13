from pathlib import Path
from fpga_serial.serial_link import SerialLink
from fpga_serial.commands import FPGA
import sys

def main():
    root = Path(__file__).resolve().parents[1]
    macro_file = root / "assets" / "terminal_macros.txt"
    ser = SerialLink(
            port='/dev/ttyUSB0', 
            baud_rate=115200, 
            )
    # ser.connect()

    fpga = FPGA(ser, macro_file)

    print(f'Available FPGA Commands: ',fpga.macros.keys())
    try:
        while True:
            n = input("Enter cmd to send, type 'h' to see command list again or 'e' to exit program: \n")        
            if n.lower() == 'h':
                print(f"Available FPGA Commands: {fpga.macros.keys()}")
            elif n.lower() == 'e':
                break
            elif n in fpga.macros:
                r = fpga.query(n)
                print(r)
            else:
                print(f"'{n}' is not a valid command")
    except KeyboardInterrupt:
        print("\nExiting...")
    # finally:
    #     ser.disconnect()

if __name__ == "__main__":
    main()
