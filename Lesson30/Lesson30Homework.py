from abc import ABC, abstractmethod
class SmartDevice(ABC):
    def __init__(self, name):
        self.name = name
        self.is_on = False
    def turn_on(self):
        self.is_on = True
        print(self.name, "has been turned ON.")
    def turn_off(self):
        self.is_on = False
        print(self.name, "has been turned OFF.")
    @abstractmethod
    def operate(self):
        pass
class SmartLight(SmartDevice):
    def operate(self):
        if self.is_on:
            print(self.name, ": Light is glowing.")
        else:
            print(self.name, ": Light is OFF.")
class SmartFan(SmartDevice):
    def operate(self):
        if self.is_on:
            print(self.name, ": Fan is spinning.")
        else:
            print(self.name, ": Fan is OFF.")
class SmartSpeaker(SmartDevice):
    def operate(self):
        if self.is_on:
            print(self.name, ": Playing music.")
        else:
            print(self.name, ": Speaker is OFF.")
class CommandCenter:
    def __init__(self):
        self.devices = [
            SmartLight("Living Room Light"),
            SmartFan("Bedroom Fan"),
            SmartSpeaker("Smart Speaker")
        ]
    def show_devices(self):
        print("\n--- SMART DEVICE COMMAND CENTER ---")
        for i, device in enumerate(self.devices, 1):
            print(i, ".", device.name)
    def control_devices(self):
        for device in self.devices:
            device.turn_on()
        print("\n--- DEVICE OPERATIONS ---")
        for device in self.devices:
            device.operate()
        print("\n--- TURNING DEVICES OFF ---")
        for device in self.devices:
            device.turn_off()
command_center = CommandCenter()
command_center.show_devices()
command_center.control_devices()
