import serial
import time
from pathlib import Path
import re

# Matches: @Command=0x00#010
MACRO_RE = re.compile(
    r"@(?P<name>\w+)=(?P<body>[^#]+)#010"
)

def load_macros(path: Path) -> dict[str, str]:
    macros: dict[str, str] = {}

    for line in path.read_text().splitlines():
        line = line.strip()
        if not line.startswith("@"):
            continue

        match = MACRO_RE.match(line)
        if not match:
            continue

        name = match.group("name")
        body = match.group("body")

        # Store the full macro string, including the command name
        full_cmd = f"@{name}={body}"
        macros[name] = full_cmd

    return macros

root = Path(__file__).resolve().parents[1]
macro_file = root / "opticalswitchcontroller" / "assets" / "terminal_macros.txt"
m = load_macros(macro_file)
# print("keys:", *m.keys())



# # Open the port
# ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=2)
# print(f"Port open? {ser.is_open}")

# # Flush any old data
# ser.reset_input_buffer()
# ser.reset_output_buffer()

# # Send the Help macro exactly as FPGA expects
# print(m["Help"])
# # help_cmd = f'{m["Help"]}' + "\n"   # \n is real newline
# help_cmd = "@Help=0x00" + "\n"   # \n is real newline
# print(f'sending: {help_cmd.encode('ascii')}')
# ser.write(help_cmd.encode('ascii'))
# time.sleep(0.50)  

# # Read whatever the FPGA sent back
# data = ser.read(ser.in_waiting or 1024)  # read all available
# print("RAW BYTES:", data)
# print("DECODED:", data.decode('utf-8', errors='ignore'))

# ser.close()
