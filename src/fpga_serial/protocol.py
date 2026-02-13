# src/fpga_serial/protocol.py
CR = "\n"

def encode_ascii(cmd: str) -> bytes:
    return (cmd + CR).encode("ascii")
