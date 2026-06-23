import serial
# There is no real need for this class. It just wraps serial.Serial, with small exception handling.
class SerialPort:
    def __init__(self, port="COM4", baudrate = 19200, timeout = 1):
        self.port = port
        try:
            self.serial_port = serial.Serial(
            port=port,
            baudrate=baudrate,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=timeout
        )
        except serial.SerialException as e:
            print(f"Error opening port {port}: {e}")