# ipc_sender.py - Simulates a process sending data to another process
import socket

# Configuration
HOST = '127.0.0.1'  # Localhost
PORT = 65432        # Arbitrary non-privileged port

def ipc_send(message):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            print(f"IPC Sender: Sending message: {message}")
            # Encode the string message to bytes for transmission
            s.sendall(message.encode('utf-8'))
            
            # Wait for a response (confirmation)
            data = s.recv(1024)
            print(f"IPC Sender: Received confirmation: {data.decode('utf-8')}")
        except ConnectionRefusedError:
            print(f"IPC Sender: Error: Connection refused. Ensure receiver is running on port {PORT}.")

if __name__ == '__main__':
    ipc_send("Hello from IPC Process 1!")

# ## 1. Inter-Process Communication (IPC)
#
# # IPC refers to the mechanisms provided by an operating system that allow independent
# # processes (programs) to communicate with each other and synchronize their actions.
#
# * **Concept:** Collaboration between processes running on the same machine.
# * **Goal:** To allow processes, which are normally isolated from one another for
#   stability and security, to safely exchange data and coordinate tasks.
# * **Key Characteristic:** Processes are typically local (on the same computer).
# * **Examples (Mechanisms):** Sockets (as used in the code), Pipes, Shared Memory, Message Queues.
#