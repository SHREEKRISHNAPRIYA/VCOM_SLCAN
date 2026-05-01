import can
import can.interfaces.serial.serial_can
import time
import serial
from serial.tools import list_ports
import threading

TARGET_VID = 1046   # use hex for clarity
TARGET_PID = 45058

for p in list_ports.comports():
    if p.vid == TARGET_VID and p.pid == TARGET_PID:
        port_name = p.device
        break

if port_name is None:
    raise RuntimeError("VCOM device not found")

print("Opening:", port_name)


bus = can.interfaces.serial.serial_can.SerialBus(
    channel=port_name,
    baudrate=921600,
    timeout=0.1
)
msg = []
msg.append(0xCC) 
msg.append(0x03) 

# Create CAN message
msg1 = can.Message(
    arbitration_id=0x1cfaeaba,
    data=[0xAA, 0xAA, 0xAA, 0xAA,0xAA,0xAA,0xAA,0xAA],
    is_extended_id=True
)
# Create CAN message
def slcansend():
    bus._ser.write(msg)
    recivedMsg = bus._ser.read(size=4)
    print(recivedMsg)
# Receive loop
def SLCanReceive():
    cnt = 0
    print("inside receive")
    while True:
        cnt=cnt+1
        rx = bus.recv()
        if rx:
            print(cnt, rx)

#slcansend()
threading.Thread(target=SLCanReceive).start()
