import serial
import SerialPort
import AlicatControllerGP
import FlowScheduler
import time

# Function to completely swap the flow SPs of two MFCs 
# TODO: Test this

def ComplementaryRampComplete(MFC1, MFC2, SP1, SP2, duration, timestep = 2):
	
	SPA = SP1.copy()
	SPB = SP2.copy()

	# Determine if MFC1 is ramping down; if not, assume it is MFC2
	# If the initial SP is close to zero for the MFC, assume it is opening for the first time
	if SP1[0] > SP2[0]:
		rampDown = True
		if abs(SP2[0] - 0) < MFC2.max_flow_rate / 100:
			fromZero = True
			initialStep = min(max(SP2[0], MFC2.max_flow_rate * 0.005), MFC2.max_flow_rate * 0.01)
			SPB[0] = initialStep
			SPA[0] -= initialStep
			# TODO: Make this smoother. Could probably implement a flow schedule to ramp MFC1 down from the initial SP.
			MFC2.FlowCommand(SPB[0])
			time.sleep(45)
			MFC1.FlowCommand(SP1[0] - initialStep/2)
			time.sleep(5)
			MFC1.FlowCommand(SP1[0] - initialStep)
	else:
		rampDown = False
		if abs(SP1[0] - 0) < MFC1.max_flow_rate / 100:
			fromZero = True
			initialStep = min(max(SP1[0], MFC1.max_flow_rate * 0.005), MFC1.max_flow_rate * 0.01)
			SPA[0] = initialStep
			SPB[0] -= initialStep
			# TODO: Make this smoother. Could probably implement a flow schedule to ramp MFC1 down from the initial SP.
			MFC1.FlowCommand(SPA[0])
			time.sleep(45)
			MFC2.FlowCommand(SP2[0] - initialStep/2)
			time.sleep(5)
			MFC2.FlowCommand(SP2[0] - initialStep)

	schedule = [duration]
	flow_scheduler1 = FlowScheduler.FlowScheduler(SPA, schedule)
	flow_scheduler2 = FlowScheduler.FlowScheduler(SPB, schedule)

	elapsed_time = 0.0
	start_time = time.monotonic()
	while elapsed_time < flow_scheduler1.total_time:
		elapsed_time = time.monotonic() - start_time
		flow_cmd1 = flow_scheduler1.InterpolateFlow(elapsed_time)
		flow_cmd2 = flow_scheduler2.InterpolateFlow(elapsed_time)
		if rampDown:
			print(str(flow_cmd2) + " SmLm commanded to MFC2. " + str(elapsed_time) + " s elapsed.")
		else:
			print(str(flow_cmd1) + " SmLm commanded to MFC1. " + str(elapsed_time) + " s elapsed.")
		MFC1.FlowCommand(flow_cmd1)
		MFC2.FlowCommand(flow_cmd2)
		time.sleep(timestep)
	print("Ramp Complete.")
