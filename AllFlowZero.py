import AlicatControllerGP
import SerialPort

if __name__ == "__main__":
    port = SerialPort.SerialPort()
    MFCA = AlicatControllerGP.AlicatControllerGP(unit_id="A", max_flow_rate=500, serial_port=port)
    MFCB = AlicatControllerGP.AlicatControllerGP(unit_id="B",max_flow_rate=500, serial_port=port)
    MFCC = AlicatControllerGP.AlicatControllerGP(unit_id="C", max_flow_rate=200, serial_port=port)
    MFCA.FlowCommand(0)
    MFCB.FlowCommand(0)
    MFCC.FlowCommand(0)