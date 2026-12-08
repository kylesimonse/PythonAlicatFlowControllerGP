import FlowScheduler
import time
import AlicatControllerGP
import SerialPort

def FlowMix(alicats, flowSp, compositions, duration, timestep = 1):
    # Computes and commands the necessary flow rates for each alicat to obtain a desired blended composition at a given flow rate
    # Inputs:
    #   alicats: list of AlicatControllerGP objects
    #   flowSP: int/float of the molar flow of gas in SmLm
    #   composition: list of mole fractions for each alicat (in same order)
    # Notes: Should only be used with Alicats that have previously commanded flow rates; at least until I can get the flow readback message properly decoded.
    error_check = 0.0
    for composition in compositions:
        error_check += composition
    if abs(error_check - 1.0) > 1E-6:
        raise Exception('Mole fracs do not add to unity.')
    mixedSetpoints = compositions.copy()
    for i in range(len(compositions)):
        mixedSetpoints[i] = flowSp * compositions[i]
    flowSchedulers = []
    for i in range(len(alicats)):
        # This would work great if last_flow_cmd is known; which isn't necessarily true
        if alicats[i].last_flow_cmd is not None:
            SPi = [alicats[i].last_flow_cmd, mixedSetpoints[i]]
            flowSchedulers.append(FlowScheduler.FlowScheduler(SPi, [duration]))
        # If last_flow_cmd is None, then no flow has been commanded to the Alicat yet. Try recovering its current flow rate by polling.
        else:
            try:
                data = alicats[i].PollInfo()
                # 3rd element should be current flow rate
                SPi = [float(data[3]), mixedSetpoints[i]]
                flowSchedulers.append(FlowScheduler.FlowScheduler(SPi, [duration]))
            except Exception as e:
                print('Could not get current flow rate from polling.')
                raise e
    # I could wrap this in a function.
    elapsed_time = 0.0
    start_time = time.monotonic()
    while elapsed_time < duration:
        elapsed_time = time.monotonic() - start_time
        for i in range(len(alicats)):
            flow_command = flowSchedulers[i].InterpolateFlow(elapsed_time)
            alicats[i].FlowCommand(flow_command)
        print(f"Commanded {alicats[0].last_flow_cmd} SmLm of {alicats[0].species}.")
        time.sleep(timestep)
    print("Mix composition complete.")

# Function test
if __name__ == "__main__":
    port = SerialPort.SerialPort()
    # For the initial flow conditions, A = Ar, B = (4%N2, 96%C2H6), C = N2
    MFCA = AlicatControllerGP.AlicatControllerGP(unit_id="A", max_flow_rate=500, serial_port=port)
    MFCB = AlicatControllerGP.AlicatControllerGP(unit_id="B",max_flow_rate=500, serial_port=port)
    MFCC = AlicatControllerGP.AlicatControllerGP(unit_id="C", max_flow_rate=200, serial_port=port)
    MFCs = [MFCA, MFCB, MFCC]
    comp = [0.2, 0.5, 0.3]
    # MFCs = [MFCA, MFCC]
    # comp = [0.5, 0.5]
    FlowMix(MFCs, 80, comp, 60)
