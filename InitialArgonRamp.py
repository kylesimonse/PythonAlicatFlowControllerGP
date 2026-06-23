import AlicatControllerGP
import FlowScheduler
import time

flow_setpoints = list(range(1, 80, 2))
flow_setpoints.append(80)

flow_dwell_times = [120, 120, 100, 100, 80, 80, 60, 60]
flow_dwell_times.extend([40] * (len(flow_setpoints) - 1 - 8))

if __name__ == "__main__":
    ArMFC = AlicatControllerGP.AlicatControllerGP()
    flow_scheduler = FlowScheduler.FlowScheduler(flow_setpoints, flow_dwell_times, start_setpoint=1)
    elapsed_time = 0.0
    # Open MFC to a small value (500+ max flow Alicats might not actually reach 1 SmLm)
    ArMFC.FlowCommand(1)
    time.sleep(30)
    start_time = time.monotonic()
    while elapsed_time < flow_scheduler.total_time:
        elapsed_time = time.monotonic() - start_time
        flow_cmd = flow_scheduler.InterpolateFlow(elapsed_time)
        print(str(flow_cmd) + " SmLm commanded. " + str(elapsed_time) + " s elapsed.")
        ArMFC.FlowCommand(flow_cmd)
        time.sleep(1)
    print("Ramp Complete.")