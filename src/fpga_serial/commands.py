# src/fpga_serial/commands.py
from pathlib import Path
from .macros import load_macros
from .protocol import encode_ascii
from .serial_link import SerialLink
import time

class FPGA:
    def __init__(self, serial: SerialLink, macro_file: Path):
        self.serial = serial
        self.macros = load_macros(macro_file)

    def send(self, name: str) -> None:
        cmd = self.macros[name]
        self.serial.send(encode_ascii(cmd))

    def query(self, name: str, decode: bool = True, flush: bool = True):
        """
        Send a macro command and read the FPGA response.
        Returns a string if decode=True, else raw bytes.
        """
        cmd = self.macros[name]
        if flush:
            self.serial.flush()
            
        print(f'sending: {encode_ascii(cmd)}')
        
        self.serial.send(encode_ascii(cmd))
        time.sleep(0.05)
        # Read response (line-based)
        raw = self.serial.readline()
        decoded = raw.decode('utf-8', errors='ignore').strip()
        if decode:
            return raw.decode('utf-8', errors='ignore').strip()
        return raw
