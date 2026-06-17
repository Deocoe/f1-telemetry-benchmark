import socket
import os

def play_dataset(filename="telemetry_data.bin", target_ip="127.0.0.1", target_port=20777):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    if not os.path.exists(filename):
        print(f"[WARNING] ❌ Dataset '{filename}' not found in the current directory!")
        return

    print(f"[INFO] ⚡ Injecting dataset '{filename}'...")
    packets_sent = 0
    with open(filename, "rb") as f:
        while True:
            size_data = f.read(2)
            if not size_data:
                break

            size = int.from_bytes(size_data, byteorder='little')
            packet = f.read(size)
            sock.sendto(packet, (target_ip, target_port))
            packets_sent += 1
    print(f"[SUCCESS] ✅ Dataset injection finished! A total of {packets_sent} packets were sent.")

if __name__ == "__main__":
    play_dataset()