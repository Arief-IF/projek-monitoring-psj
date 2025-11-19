import socket
import json
import psutil
import time

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
SERVER_IP = "10.0.2.182"
PORT = 11000
CLIENT_ID = "Arief-1"  # ganti jadi client-2 atau client-3 sesuai kebutuhan

# Ambil data awal trafik
prev = psutil.net_io_counters()
prev_sent = prev.bytes_sent
prev_recv = prev.bytes_recv

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    # Hitung trafik bandwidth per interval
    current = psutil.net_io_counters()
    bandwidth_sent = (current.bytes_sent - prev_sent) / 1024  # KB
    bandwidth_recv = (current.bytes_recv - prev_recv) / 1024  # KB
    prev_sent = current.bytes_sent
    prev_recv = current.bytes_recv

    data = {
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "bandwidth_sent": round(bandwidth_sent, 2),
        "bandwidth_recv": round(bandwidth_recv, 2),
        "client_id": CLIENT_ID
    }

    message = json.dumps(data).encode()
    sock.sendto(message, (SERVER_IP, PORT))
    print(f"{CLIENT_ID} sent:", data)

    time.sleep(180)  # Ubah ke 180 jika ingin 3 menit seperti rencana awal