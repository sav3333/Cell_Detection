import socket
import time

UDP_IP = "0.0.0.0"
UDP_PORT = 2000
OUTPUT_FILE = "one_minute_airplane2.txt"
RECORD_DURATION = 5 * 60  # 5 minutes in seconds

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
sock.settimeout(5)

print(f"Listening on UDP port {UDP_PORT} for 5 minutes...")

start_time = time.time()

with open(OUTPUT_FILE, "w") as f:
    while True:
        if time.time() - start_time > RECORD_DURATION:
            print("Five minutes have passed. Stopping the program.")
            break

        try:
            data, addr = sock.recvfrom(1024)

            # Write each byte as a number separated by spaces
            numbers = [str(byte) for byte in data]
            f.write(" ".join(numbers) + "\n")

            if time.time() == 120.0:
                f.write("phone call" + "\n")
                print("call")

            if time.time() == 180.0:
                f.write("end call" + "\n")
                print("end")

        except socket.timeout:
            print("No packet received in 5 seconds, still listening...")
        except KeyboardInterrupt:
            print("Interrupted by user. Exiting.")
            break

print("Done. Data saved to", OUTPUT_FILE)

