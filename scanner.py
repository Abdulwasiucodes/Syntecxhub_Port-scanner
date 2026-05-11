import socket
import threading
from queue import Queue
from datetime import datetime
import argparse

# Queue for ports
port_queue = Queue()

# Lock for thread-safe printing
print_lock = threading.Lock()

# Store results
results = []


# Function to scan a single port
def scan_port(target, port, timeout=1):
    try:
        # Create socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        # Attempt connection
        result = sock.connect_ex((target, port))

        if result == 0:
            status = "OPEN"
        else:
            status = "CLOSED"

        sock.close()

    except socket.timeout:
        status = "TIMEOUT"

    except socket.gaierror:
        status = "HOSTNAME ERROR"

    except socket.error:
        status = "SOCKET ERROR"

    except Exception as e:
        status = f"ERROR: {e}"

    # Thread-safe output
    with print_lock:
        output = f"Port {port}: {status}"
        print(output)
        results.append(output)


# Worker thread function
def worker(target):
    while True:
        try:
            port = port_queue.get_nowait()
        except:
            break

        scan_port(target, port)
        port_queue.task_done()


# Main scanning function
def start_scan(target, start_port, end_port, threads=100):

    print("\n" + "=" * 50)
    print(f"Starting scan on: {target}")
    print(f"Scanning ports: {start_port} - {end_port}")
    print(f"Start Time: {datetime.now()}")
    print("=" * 50 + "\n")

    # Add ports to queue
    for port in range(start_port, end_port + 1):
        port_queue.put(port)

    # Create threads
    thread_list = []

    for _ in range(threads):
        thread = threading.Thread(target=worker, args=(target,))
        thread_list.append(thread)
        thread.start()

    # Wait for queue completion
    port_queue.join()

    # Wait for all threads to finish
    for thread in thread_list:
        thread.join()

    print("\n" + "=" * 50)
    print(f"Scan completed at: {datetime.now()}")
    print("=" * 50)


# Save results to file
def save_results(filename="results.txt"):

    with open(filename, "w") as file:

        file.write("TCP Port Scanner Results\n")
        file.write("=" * 50 + "\n")

        for result in results:
            file.write(result + "\n")

    print(f"\nResults saved to {filename}")


# Main function
def main():

    parser = argparse.ArgumentParser(
        description="Multithreaded TCP Port Scanner"
    )

    parser.add_argument(
        "target",
        help="Target hostname or IP address"
    )

    parser.add_argument(
        "-sp",
        "--start-port",
        type=int,
        default=1,
        help="Starting port number"
    )

    parser.add_argument(
        "-ep",
        "--end-port",
        type=int,
        default=1024,
        help="Ending port number"
    )

    parser.add_argument(
        "-t",
        "--threads",
        type=int,
        default=100,
        help="Number of threads"
    )

    args = parser.parse_args()

    try:
        # Resolve hostname
        target_ip = socket.gethostbyname(args.target)

        # Start scanning
        start_scan(
            target_ip,
            args.start_port,
            args.end_port,
            args.threads
        )

        # Save results
        save_results()

    except KeyboardInterrupt:
        print("\nScan interrupted by user.")

    except socket.gaierror:
        print("Hostname could not be resolved.")

    except Exception as e:
        print(f"An error occurred: {e}")


# Entry point
if __name__ == "__main__":
    main()