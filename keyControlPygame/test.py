import asyncio
from bleak import BleakScanner

async def main():
    print("Scanning for devices...")

    devices = await BleakScanner.discover(timeout=10)

    for device in devices:
        print(device.name, device.address)

asyncio.run(main())