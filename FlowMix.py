import FlowScheduler
import time

def FlowMix(alicats, flowSp, compositions, duration, timestep = 1):
    # Computes and commands the necessary flow rates for each alicat to obtain a desired blended composition at a given flow rate
    # Inputs:
    #   alicats: list of AlicatControllerGP objects
    #   flowSP: int/float of the molar flow of gas in SmLm
    #   composition: list of mole fractions for each alicat (in same order)
    # Notes: Should only be used with Alicats that have previously commanded flow rates; at least until I can get the flow readback message properly decoded.
    mixedSetpoints = composition.copy()
    for i in range(len(compositions)):
        mixedSetpoints[i] = flowSp * compositions[i]
    flowSchedulers = []
    for i in range(len(alicats)):
        # This would work great if last_flow_cmd is known; which isn't necessarily true
        if alicat[i].last_flow_cmd is not None:
            SPi = [alicat[i].last_flow_cmd, mixedSetpoints[i]]
            flowSchedulers.append(FlowScheduler.FlowScheduler(SPi, [duration]))
        # If last_flow_cmd is None, then no flow has been commanded to the Alicat yet. Try recovering its current flow rate by polling.
        else:
            try:
                data = alicat[i].PollInfo()
                # 3rd element should be current flow rate
                SPi = [data[3], mixedSetpoints[i]]
                flowSchedulers.append(FlowScheduler.FlowScheduler(SPi, [duration]))
            except exception as e:
                throw(e)
    # I could wrap this in a function.
    elapsed_time = 0.0
    start_time = time.monotonic()
    while elapsed_time < duration:
        elapsed_time = time.monotonic() - start_time
        for i in range(len(alicats)):
            flow_command = flowSchedulers[i].InterpolateFlow(elapsed_time)
            alicat[i].FlowCommand(flow_command)
        time.sleep(timestep)
    print("Mix composition complete.")