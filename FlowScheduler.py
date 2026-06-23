
class FlowScheduler(object):
    # Takes a list of setpoints and timescales for each to assemble a flow schedule. Optionally, can list a start
    # setpoint and whether to force the MFC to start at that setpoint.
    # Note there should be one more setpoint than timescale because timescales are in between setpoints.
    def __init__(self, setpoints, timescales, start_setpoint = None, force_start = False):
        self.setpoints = setpoints
        self.timescales = timescales
        self.start_setpoint = start_setpoint
        self.force_start = force_start
        self.times = []
        accum = 0.0
        for i in range(len(self.timescales)):
            accum += self.timescales[i]
            self.times.append(accum)
        self.total_time = self.times[-1]

    def InterpolateFlow(self, t):
        # if t < self.times[0]:
        #     # Should I interpolate this from the current reading? If so, I may need to move functionality to AlicatControllerGP.
        #     if self.force_start:
        #         return self.start_setpoint
        #     else:
        #         return None
        # if t >= self.times[-1]:
        #     return self.setpoints[-1]
        # for i in range(len(self.times)):
        #     if t >= self.times[i]:
        #         return (self.setpoints[i+1] - self.setpoints[i]) / self.timescales[i] + self.setpoints[i]
        #     else:
        #         return self.setpoints[-1]
        # return None
        if t < self.times[0]:
            return t * (self.setpoints[1] - self.setpoints[0]) / self.timescales[0] + self.setpoints[0]
        for i in range(len(self.times)):
            if t < self.times[i]:
                return (t - self.times[i-1]) * (self.setpoints[i+1] - self.setpoints[i]) / self.timescales[i] + self.setpoints[i]
        if t >= self.times[-1]:
            return self.setpoints[-1]
        return None

    # TODO: Add a ramp feature.
    # Should that be a separate function?
