import AlicatControllerGP

if __name__ == "__main__":
    MFC = AlicatControllerGP.AlicatControllerGP(unit_id="A", max_flow_rate=500)
    # MFC = AlicatControllerGP.AlicatControllerGP(unit_id="B",max_flow_rate=500)
    # MFC = AlicatControllerGP.AlicatControllerGP(unit_id="C", max_flow_rate=200)
    MFC.FlowCommand(0)
