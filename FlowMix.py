import FlowScheduler
import AlicatControllerGP

def FlowMix(alicats, flowSp, compositions):
    # Computes and commands the necessary flow rates for each alicat to obtain a desired blended composition at a given flow rate
    # Inputs:
    #   alicats: list of AlicatControllerGP objects
    #   flowSP: int/float of the molar flow of gas in SmLm
    #   composition: list of mole fractions for each alicat
    mixedSetpoints = composition.copy()
    for i in range(len(compositions)):
        mixedSetpoints[i] = flowSp * compositions[i]
    