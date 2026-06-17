import socket

def record_session(port=20777, filename="telemetry_data.bin"):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("", port))
    sock.settimeout(1.0)
    print(f"[INFO] 🔴 Recording telemetry on port {port}... Press Ctrl+C to stop.")
    with open(filename, "wb") as f:
        try:
            while True:
                try:
                    data, addr = sock.recvfrom(2048)
                    f.write(len(data).to_bytes(2, byteorder='little'))
                    f.write(data)
                except socket.timeout:
                    continue

        except KeyboardInterrupt:
            print(f"\n[SUCCESS] ✅ Recording finished. File saved as: {filename}")

if __name__ == "__main__":
    record_session()