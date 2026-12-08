import socket
import ipaddress
import errno
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def get_target_ip():
    while True:
        try:
            target = input("Enter the target IP address: ")
            ipaddress.IPv4Address(target)
            return target

        except ValueError:
            print("Invalid IP address. Please enter a valid IP address.")


def get_port_range():
    while True:
        try:
            start_port = int(input("Enter the Start port number to scan: "))
            end_port = int(input("Enter the End port number to scan: "))

            if start_port < 1 or end_port > 65535:
                print("Invalid port range. Please enter ports between 1 and 65535.")

                continue
            elif start_port > end_port:
                print("Invalid port range. Please enter a valid port range.")

                continue

            return start_port, end_port

        except ValueError:
            print("Invalid input. Please enter valid port numbers.")


def get_service_name(port):
    try:
        service = socket.getservbyport(port, "tcp")
        return service
    except OSError:
        return "Unknown"


def scan_port(target_ip, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(3)
        result = sock.connect_ex((target_ip, port))
        return result


def print_summary(
    total_ports,
    total_time,
    open_ports,
    closed_ports,
    timed_out_ports,
    unknown_error_ports,
):
    print("\nScan Summary:")
    print(f"Total ports scanned: {total_ports}")
    print(f"Scanning completed in {total_time:.2f} seconds.")
    print(f"Open ports: {open_ports}")
    print(f"Closed ports: {closed_ports}")
    print(f"Timed out ports: {timed_out_ports}")
    print(f"Unknown error ports: {unknown_error_ports}")


def main():
    open_ports = 0
    closed_ports = 0
    timed_out_ports = 0
    unknown_error_ports = 0
    target_ip = get_target_ip()
    start_port, end_port = get_port_range()
    total_ports = end_port - start_port + 1

    start_time = time.perf_counter()

    print(f"Target IP address: {target_ip}")
    with ThreadPoolExecutor(max_workers=10) as executer:
        futures = {}

        for port in range(start_port, end_port + 1):
            tasks = executer.submit(scan_port, target_ip, port)
            futures[tasks] = port

        for future in as_completed(futures):
            port = futures[future]
            result = future.result()

            if result == 0:
                open_ports += 1
                service_name = get_service_name(port)
                print(f"Port {port} is open - Service: {service_name}")

            elif result in (errno.ECONNREFUSED, 10061):
                print(f"Port {port} is closed")
                closed_ports += 1
            elif result in (errno.ETIMEDOUT, 10060):
                print(f"Port {port} timed out")
                timed_out_ports += 1
            else:
                print(f"Port {port} - Unknown error occurred: {result}")
                unknown_error_ports += 1

    end_time = time.perf_counter()
    total_time = end_time - start_time

    print_summary(
        total_ports,
        total_time,
        open_ports,
        closed_ports,
        timed_out_ports,
        unknown_error_ports,
    )


if __name__ == "__main__":
    main()
