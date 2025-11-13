# rpc_server.py - Provides the remote procedure (string capitalization)

import socket

# --- Remote Procedure (instead of password checker) ---
def capitalize_string(text):
    """A safe, generic procedure to demonstrate RPC."""
    return f"Processed: {text.upper()}"

# --- RPC Logic ---
def rpc_handler(data):
    # Decode data and split using the custom separator '|'
    try:
        parts = data.decode('utf-8').split('|')
        func_name = parts[0]
        args = parts[1:]
    except IndexError:
        return "ERROR|Invalid request format."
    
    if func_name == "capitalize_string":
        if len(args) == 1:
            result = capitalize_string(args[0])
            return f"SUCCESS|{result}"
        else:
            return "ERROR|Incorrect number of arguments for capitalize_string."
    else:
        return f"ERROR|Unknown function: {func_name}"

def rpc_server():
    HOST = '127.0.0.1'
    PORT = 65433
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"RPC Server: Listening for remote calls on {HOST}:{PORT}...")
        
        while True:
            conn, addr = s.accept()
            with conn:
                data = conn.recv(1024)
                if not data:
                    continue
                
                response_str = rpc_handler(data)
                conn.sendall(response_str.encode('utf-8'))

if __name__ == '__main__':
    rpc_server()

# ## 2. Remote Procedure Call (RPC)
#
# # RPC is a high-level form of IPC that allows a program to execute a function
# # or subroutine located on a remote machine as if it were a local call.
#
# * **Concept:** Location Transparency. The function call abstracts away network details.
# * **Goal:** To make distributed computing easy by treating a remote function call
#   the same way a programmer treats a local function call.
# * **Key Components (Stubs):**
#   # 1. Client Stub (Caller side): Takes parameters and **marshals** (packs/serializes) them into a network message.
#   # 2. Server Stub (Server side): Receives the message, **unmarshals** (unpacks) the parameters, calls the actual function, and marshals the result back.
# * **Process:** The client program calls the client stub; the stub handles all the network communication (using protocols like TCP/IP via sockets), and the result is returned to the client as if the function ran locally.