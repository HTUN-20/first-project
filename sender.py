import socket
import time

TARGET_IP = "192.168.137.199"
TARGET_PORT = 8888

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("UDP start! \n")
message = 'OFF'
while True: 
    if message == 'OFF':
        message = 'ON'
    else:
        message = 'OFF'    
    if not message:
        print("empty message.\n")
        continue
    sock.sendto(message.encode(), (TARGET_IP, TARGET_PORT))
    print(f"sending message -> '{message}'\n")
    
    time.sleep(1)