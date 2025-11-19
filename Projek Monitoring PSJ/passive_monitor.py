import socket
import json
from flask import Flask, Response
import threading

# Menyimpan data terakhir dari tiap client
metrics = {}

# ----------------------------
# UDP Listener
# ----------------------------
def udp_listener():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", 11000))
    print("Listening on UDP port 11000...")

    while True:
        data, _ = sock.recvfrom(1024)
        try:
            parsed = json.loads(data.decode())
            client_id = parsed["client_id"]
            metrics[client_id] = parsed
            print(f"Received from {client_id}: {parsed}")
        except Exception as e:
            print("Error while parsing:", e)

# ----------------------------
# Flask App to expose /metrics
# ----------------------------
app = Flask(__name__)

@app.route("/metrics")
def get_metrics():
    result = ""
    for client_id, data in metrics.items():
        result += f'cpu_usage{{client="{client_id}"}} {data.get("cpu", 0)}\n'
        result += f'memory_usage{{client="{client_id}"}} {data.get("memory", 0)}\n'
        result += f'disk_usage{{client="{client_id}"}} {data.get("disk", 0)}\n'
        result += f'bandwidth_sent_kb{{client="{client_id}"}} {data.get("bandwidth_sent", 0)}\n' #ngirim data ke client /5 detik
        result += f'bandwidth_recv_kb{{client="{client_id}"}} {data.get("bandwidth_recv", 0)}\n' #narik data yg dikirim ke client /5 detik
    return Response(result, mimetype="text/plain")

# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":
    threading.Thread(target=udp_listener, daemon=True).start()
    app.run(host="0.0.0.0", port=5000)
