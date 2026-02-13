"""
File: 
"""
import serial

class SerialLink():
    def __init__(self, port :str, baud_rate: int =115200, data_bits=serial.EIGHTBITS, parity=serial.PARITY_NONE, stop_bits=serial.STOPBITS_ONE, handshaking=None):
        self._port = port
        self._baud_rate = baud_rate
        self._data_bits = data_bits
        self._parity = parity
        self._stop_bits = stop_bits
        # self._handshaking = handshaking
        self.ser = None

    def connect(self):
        if self.ser == None:
            self.ser = serial.Serial(
                    port=self._port, 
                    baudrate=self._baud_rate,
                    parity=self._parity,
                    stopbits=self._stop_bits, 
                    timeout=2
                )
            print(f'Opened serial port {self._port}')
        else:
            print(f'Serial port {self._port} may already be open')

    def disconnect(self):
        if self.ser is not None:
            self.ser.close()
        else:
            print(f'Not currently connected to serial port {self.ser}')

    def send(self, cmd: bytes) -> None:
        self.ser.write(cmd)

    def read(self, n: int = 256) -> bytes:
        return self.ser.read(n)

    def readline(self, max_bytes: int = 256) -> bytes:
        """Read until newline or timeout"""
        if self.ser is None:
            raise RuntimeError("Serial port not connected")
        return self.ser.readline(max_bytes)

    def flush(self):
        """Flush input/output buffers"""
        if self.ser is not None:
            self.ser.reset_input_buffer()
            self.ser.reset_output_buffer() 