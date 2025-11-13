def initialize_clock(process_id):
    return 0

def event(clock):
    clock += 1
    return clock

def send_message(clock):
    clock += 1
    return clock, clock

def receive_message(local_clock, received_timestamp):
    local_clock = max(local_clock, received_timestamp) + 1
    return local_clock

if __name__ == '__main__':
    # Initial clocks for three processes
    p1_clock = initialize_clock(1)
    p2_clock = initialize_clock(2)
    p3_clock = initialize_clock(3)

    # --- Process 1 events ---
    p1_clock = event(p1_clock)
    print(f"P1: Internal event. Clock = {p1_clock}")

    p1_clock, timestamp_p1_to_p2 = send_message(p1_clock)
    print(f"P1: Sends message to P2. Clock = {p1_clock}, Timestamp = {timestamp_p1_to_p2}")

    # --- Process 2 events ---
    p2_clock = event(p2_clock)
    print(f"P2: Internal event. Clock = {p2_clock}")

    # P2 receives message from P1
    p2_clock = receive_message(p2_clock, timestamp_p1_to_p2)
    print(f"P2: Receives message from P1. Clock = {p2_clock}")

    p2_clock, timestamp_p2_to_p3 = send_message(p2_clock)
    print(f"P2: Sends message to P3. Clock = {p2_clock}, Timestamp = {timestamp_p2_to_p3}")

    # --- Process 3 events ---
    p3_clock = event(p3_clock)
    print(f"P3: Internal event. Clock = {p3_clock}")

    # P3 receives message from P2
    p3_clock = receive_message(p3_clock, timestamp_p2_to_p3)
    print(f"P3: Receives message from P2. Clock = {p3_clock}")

# 💡 Lamport's Logical Clocks Algorithm Simulation
# This code simulates Lamport's Logical Clocks, a mechanism used in distributed
# systems to establish a consistent ordering (a "happened-before" relationship, denoted by →)
# between events across different processes.
#
# ## 1. Core Concept: Causal Ordering
# * **Goal:** To ensure that if event 'a' causally affects event 'b' (a → b), then
#   the logical timestamp of 'a' must be less than the logical timestamp of 'b' (C(a) < C(b)).
# * **Implementation:** Each process maintains its own local clock (a simple counter)
#   which is updated based on three rules.
#
# ## 2. Lamport Clock Rules (Implemented by Functions)
#
# * **`initialize_clock(process_id)`:** Sets the initial clock value for a process to 0.
#
# * **Rule 1: Internal Event (`event(clock)`)**
#   # When a process performs an internal action, it simply increments its own clock:
#   # Clock_local = Clock_local + 1
#
# * **Rule 2: Send Message (`send_message(clock)`)**
#   # The process first performs Rule 1 (increments its clock).
#   # It then attaches this new clock value as the timestamp (T_m) to the outgoing message.
#   # Clock_local = Clock_local + 1
#
# * **Rule 3: Receive Message (`receive_message(local_clock, received_timestamp)`)**
#   # When a process receives a message with timestamp T_m, it updates its clock to maintain causality.
#   # Clock_local = max(Clock_local, T_m) + 1
#   # This ensures the receiving event is logically *after* both the sender's event (T_m)
#   # and its own prior local events (Clock_local).
#
# ## 3. Simulation Trace
#
# * **Initial State:** P1_clock=0, P2_clock=0, P3_clock=0
#
# * **P1 Events:**
#   # P1 Internal (Rule 1): P1_clock -> 1
#   # P1 Sends to P2 (Rule 2): P1_clock -> 2. Timestamp T_m = 2 is sent.
#
# * **P2 Events:**
#   # P2 Internal (Rule 1): P2_clock -> 1
#   # P2 Receives from P1 (Rule 3): P2_clock = max(1, 2) + 1 -> 3
#   # P2 Sends to P3 (Rule 2): P2_clock -> 4. Timestamp T_m = 4 is sent.
#
# * **P3 Events:**
#   # P3 Internal (Rule 1): P3_clock -> 1
#   # P3 Receives from P2 (Rule 3): P3_clock = max(1, 4) + 1 -> 5
#
# * **Final Causal Order established by Timestamps:**
#   # Send P1 (2) happened before Receive P2 (3).
#   # Send P2 (4) happened before Receive P3 (5).