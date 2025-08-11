import socket

UDP_IP = "0.0.0.0"
UDP_PORT = 2000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
sock.settimeout(5)

print(f"Listening on UDP port {UDP_PORT}...")

while True:
    try:
        data, addr = sock.recvfrom(1024)
        print(len(data))
        #print(f"Received {len(data)} bytes from {addr}: {data.hex()}")
        
        start_byte = data[0]
        signal_strength = data[1]
        freq_high = data[2]
        freq_low = data[3]
        stop_byte = data[4]

        print(data[0], " ", data[1], " ", data[2], " ", data[3], " ", data[4], " ", data[5])

        if signal_strength > 25:
            print("cell phone detected!!!!!!!!!!")
    except socket.timeout:
        print("No packet received in 5 seconds, still listening...")
    except KeyboardInterrupt:
        print("Exiting.")
        break

