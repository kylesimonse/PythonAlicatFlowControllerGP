import serial
import serial.tools.list_ports
import time

class AlicatControllerGP:
    def __init__(self, port="COM4", unit_id="A", max_flow_rate= 500, species="Ar",
                 baudrate = 19200, timeout = 1, flow_tol = 0.5, serial_port = None):
        self.unit_id = unit_id
        self.max_flow_rate = max_flow_rate
        self.species = species
        self.last_flow_cmd = None
        self.current_flow_rdbk = None
        self.last_rec_flow_cmd = None
        if serial_port is None:
            self.port = port
            try:
                self.MFC_serial = serial.Serial(
                port=port,
                baudrate=baudrate,
                bytesize=serial.EIGHTBITS,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                timeout=timeout
            )
            except serial.SerialException as e:
                print(f"Error opening port {port}: {e}")
        else:
            self.port = serial_port.port
            self.MFC_serial = serial_port.serial_port

        ## This broke at some point. Commenting out for now.
        # data = self.PollInfo()
        # self.last_flow = data[3]
        # self.set_species = data[7]
        # print("Last Recorded Flow: " + self.last_flow + " SmLm")

    def FlowCommand(self, command = None):
        if command is not None:
            clipped_cmd = self.FlowClip(command)
            flow_num = int(clipped_cmd * 64000 / self.max_flow_rate)
            flow_command = self.unit_id + str(flow_num) + "\r"
            self.MFC_serial.write(flow_command.encode("utf-8"))
            self.last_flow_cmd = clipped_cmd

    def ClosePort(self):
        self.MFC_serial.close()

    def PollInfo(self):
        # Message should look like
        # A +014.53 +027.52 +0041.1 +0040.2 0040.0     Ar
        # Unit ID - Abs Press - Temp - Vol Flow - Mass Flow - SP - Species
        poll_msg = self.unit_id + "\r"
        self.MFC_serial.write(poll_msg.encode("utf-8"))
        line = self.MFC_serial.read_until(b"\r")
        # print(line)
        characters = line.decode('utf-8').strip()
        # print(type(characters))
        data = characters.split(" ")
        self.current_flow_rdbk = float(data[4])
        self.last_rec_flow_cmd = float(data[5])
        print(f"Received: {data}")
        return data

    def ValidateFlow(self):
        if self.last_flow_cmd is not None:
            self.PollInfo()
            # TODO: Check flow is within the flow tolerance.
        else:
            self.PollInfo()
            print("MFC" + self.unit_id + "has not been commanded yet. Current flow is: " + str(self.current_flow_rdbk))

    # TODO: Add specialized "first open" method that has a delayed check that readback is near command.
    # Is that necessary?
    def FlowClip(self, command):
        if type(command) is float or type(command) is int:
            if command > self.max_flow_rate:
                clipped_command = self.max_flow_rate
            elif command < 0:
                clipped_command = 0
            else:
                clipped_command = command
            return clipped_command
        else:
            return None


if __name__ == "__main__":
    mfcA = AlicatControllerGP("COM4","F", 500)
    # flow_Smlm = 2
    # print("Commanding" + str(flow_Smlm) + "SmLm")
    # mfcA.FlowCommand(flow_Smlm)
    data_array = mfcA.PollInfo()
    flow_rate = float(data_array[4])
    print(flow_rate)
    print(f"Polled MFC {mfcA.unit_id}")
