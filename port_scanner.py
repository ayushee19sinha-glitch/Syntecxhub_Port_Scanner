import socket
import threading
from queue import Queue
import time

print("=" * 60)
print("        ADVANCED TCP PORT SCANNER - SYNTECXHUB PROJECT")
print("=" * 60)

target_input = input("Enter target IP or domain: ")

try:
    target = socket.gethostbyname(target_input)
except:
    print("Invalid target")
    exit()

start_port = int(input("Enter start port (e.g., 1): "))
end_port = int(input("Enter end port (e.g., 1024): "))

print(f"\nScanning target {target} from port {start_port} to {end_port}")
print("-" * 60)

start_time = time.time()
queue = Queue()
open_ports = []

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)

        result = s.connect_ex((target, port))
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            print(f"[OPEN] Port {port} ({service})")
            open_ports.append((port, service))

        s.close()
    except:
        pass

def worker():
    while not queue.empty():
        port = queue.get()
        scan_port(port)
        queue.task_done()

for port in range(start_port, end_port + 1):
    queue.put(port)

threads = []
for _ in range(100):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

queue.join()
end_time = time.time()

# Save results to file
with open("scan_results.txt", "w") as f:
    f.write(f"Scan results for {target}\n")
    f.write("=" * 40 + "\n")
    for port, service in open_ports:
        f.write(f"Port {port} - {service}\n")

print("\n" + "=" * 60)
print("SCAN COMPLETE")
print("=" * 60)
print(f"Target: {target}")
print(f"Open ports found: {len(open_ports)}")
print(f"Time taken: {round(end_time - start_time, 2)} seconds")
print("Results saved to scan_results.txt")
print("=" * 60)