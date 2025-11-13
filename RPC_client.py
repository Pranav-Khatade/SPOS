# rpc_client.py - Calls the remote procedure

import socket

# --- Client Stub Function ---
def remote_capitalize(text):
    HOST = '127.0.0.1'
    PORT = 65433
    
    # Pack the procedure name and arguments into the custom protocol string
    request_str = f"capitalize_string|{text}"
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            
            # Send the request (marshalling)
            print(f"RPC Client: Calling remote procedure...")
            s.sendall(request_str.encode('utf-8'))
            
            # Receive the response (unmarshalling)
            response = s.recv(1024).decode('utf-8')
            
            # Check response status
            if response.startswith("SUCCESS|"):
                return response.split('|', 1)[1]
            else:
                print(f"RPC Client Error: {response}")
                return None
                
        except ConnectionRefusedError:
            print("RPC Client Error: Could not connect to the RPC server.")
            return None

if __name__ == '__main__':
    text_to_process = "this is a remote call"
    result = remote_capitalize(text_to_process)
    
    if result:
        print(f"\nOriginal Text: {text_to_process}")
        print(f"Remote Result: {result}")