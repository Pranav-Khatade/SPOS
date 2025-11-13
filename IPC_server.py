# ipc_receiver.py - Simulates a process receiving data from another process

import socket

# Configuration
HOST = '127.0.0.1'
PORT = 65432

def ipc_receive():
    # AF_INET is for IPv4, SOCK_STREAM is for TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"IPC Receiver: Listening on {HOST}:{PORT}...")
        conn, addr = s.accept() # Wait for a connection
        
        with conn:
            print(f"IPC Receiver: Connected by {addr}")
            while True:
                # Receive data in chunks
                data = conn.recv(1024)
                if not data:
                    break
                
                message = data.decode('utf-8')
                print(f"IPC Receiver: Received message: {message}")
                
                # Send confirmation back
                conn.sendall("Message received.".encode('utf-8'))
                
            print("IPC Receiver: Connection closed.")

if __name__ == '__main__':
    ipc_receive()