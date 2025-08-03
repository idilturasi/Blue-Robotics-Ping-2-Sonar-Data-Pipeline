#!/usr/bin/env python

from brping import Ping1D
import time
import argparse
from builtins import input

# Parse Command line options
parser = argparse.ArgumentParser(description="Ping python library example.")
parser.add_argument('--device', action="store", required=False, type=str, help="Ping device port. E.g: /dev/ttyUSB0")
parser.add_argument('--baudrate', action="store", type=int, default=115200, help="Ping device baudrate. E.g: 115200")
parser.add_argument('--udp', action="store", required=False, type=str, help="Ping UDP server. E.g: 192.168.2.2:9090")
args = parser.parse_args()

if args.device is None and args.udp is None:
    parser.print_help()
    exit(1)

# Create Ping1D object — it likely handles connection here directly
if args.device is not None:
    myPing = Ping1D(args.device, args.baudrate)
elif args.udp is not None:
    host, port = args.udp.split(':')
    myPing = Ping1D(host, int(port))  # If Ping1D supports UDP, else this needs correction

if not myPing.initialize():
    print("Failed to initialize Ping!")
    exit(1)

print("------------------------------------")
print("Starting Ping...")
print("Press CTRL+C to exit")
print("------------------------------------")

input("Press Enter to continue...")

# Read and print distance measurements in meters with confidence
while True:
    data = myPing.get_distance()
    if data:
        distance_meters = data["distance"] / 1000.0  # Convert mm to meters
        print("Distance: {:.2f} m\tConfidence: {}%".format(distance_meters, data["confidence"]))
    else:
        print("Failed to get distance data")
    time.sleep(0.1)
