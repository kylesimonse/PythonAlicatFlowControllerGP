import serial

import SerialPort
import AlicatControllerGP
import FlowScheduler
import time

# Program to be run when MFCA is already at 80 SmLm

SPA = [79, 0]
SPB = [1, 80]
schedule = [632]
if __name__ == "__main__":
    port = SerialPort.SerialPort()
    MFCA = AlicatControllerGP.AlicatControllerGP(serial_port=port)
    MFCB = AlicatControllerGP.AlicatControllerGP(unit_id="B", max_flow_rate=100, serial_port=port)
    flow_schedulerA = FlowScheduler.FlowScheduler(SPA, schedule)
    flow_schedulerB = FlowScheduler.FlowScheduler(SPB, schedule)

    # TODO: Make this smoother. Could probably implement a flow schedule to ramp MFCA down from 80.
    MFCB.FlowCommand(1)
    time.sleep(45)
    MFCA.FlowCommand(79.5)
    time.sleep(5)
    MFCA.FlowCommand(79)

    elapsed_time = 0.0
    start_time = time.monotonic()
    while elapsed_time < flow_schedulerA.total_time:
        elapsed_time = time.monotonic() - start_time
        flow_cmdA = flow_schedulerA.InterpolateFlow(elapsed_time)
        flow_cmdB = flow_schedulerB.InterpolateFlow(elapsed_time)
        print(str(flow_cmdB) + " SmLm commanded to MFCB. " + str(elapsed_time) + " s elapsed.")
        MFCA.FlowCommand(flow_cmdA)
        MFCB.FlowCommand(flow_cmdB)
        time.sleep(2)
    print("Ramp Complete.")

