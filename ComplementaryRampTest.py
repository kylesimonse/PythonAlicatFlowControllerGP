import SerialPort
import AlicatControllerGP
from ComplementaryRamp import ComplementaryRampComplete

if __name__ == "__main__":
    port = SerialPort.SerialPort()
    MFCA = AlicatControllerGP.AlicatControllerGP(serial_port=port)
    MFCB = AlicatControllerGP.AlicatControllerGP(unit_id="B", max_flow_rate=100, serial_port=port)
    SPA = [80, 0]
    SPB = [0, 80]
    time = 120
    ComplementaryRampComplete(MFCA, MFCB, SPA, SPB, time)
