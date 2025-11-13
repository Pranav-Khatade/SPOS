import random

def ring_algo(processes, initiator, failed_processes):
    n = len(processes)
    
    # Check if initiator failed; if yes, find next alive process as initiator
    if initiator in failed_processes:
        failed_index = processes.index(initiator)
        print(f"Process {initiator} has failed as initiator.")
        for i in range(1, n+1):
            next_index = (failed_index + i) % n
            if processes[next_index] not in failed_processes:
                initiator = processes[next_index]
                print(f"Process {initiator} will take over as initiator.")
                break
    
    print("Election messages:")
    
    coordinator = initiator
    start_index = processes.index(initiator)
    
    current_index = start_index
    
    for _ in range(1, n):
        current = processes[current_index]
        
        # Find the next alive process to send message to
        next_index = (current_index + 1) % n
        next_process = processes[next_index]
        
        # If next_process failed, find the next alive after that failed one(s)
        if next_process in failed_processes:
            print(f"Process {current} sends election message to Process {next_process} -- Process {next_process} did not reply (failed)")
            # Find next alive process skipping failed ones
            skip_count = 1
            while True:
                candidate_index = (next_index + skip_count) % n
                candidate = processes[candidate_index]
                if candidate not in failed_processes:
                    # Now send message from current to candidate (skipping failed)
                    print(f"Process {current} sends election message to Process {candidate}")
                    next_index = candidate_index
                    next_process = candidate
                    break
                skip_count += 1
        else:
            print(f"Process {current} sends election message to Process {next_process}")
        
        # Update coordinator if next_process is higher
        if next_process > coordinator:
            coordinator = next_process
        
        current_index = next_index
    
    print(f"New Leader is Process {coordinator}")

# Main driver code
n = int(input("Enter the number of processes: "))
processes = []

for i in range(n):
    p = int(input(f"Enter process {i+1}: "))
    processes.append(p)

current_leader = max(processes)
print(f"Current Leader is Process {current_leader}")

failed_process = random.choice(processes)
failed_processes = [failed_process]

initiator1 = int(input("Enter the first initiator: "))
initiator2 = int(input("Enter the second initiator: "))

if initiator1 not in processes or initiator2 not in processes:
    print("Invalid Input!")
else:
    print("\nElection by first initiator:")
    ring_algo(processes, initiator1, failed_processes)
    print("\nElection by second initiator:")
    ring_algo(processes, initiator2, failed_processes)
# 💡 Ring Election Algorithm Simulation
# This code simulates the Ring Election Algorithm, a method used in distributed
# systems to elect a new coordinator/leader when the current one fails.
# The algorithm assumes processes are logically arranged in a ring structure.
#
# ## 1. Core Concept: Ring Election Algorithm
# * **Goal:** To select a single, alive process with the highest ID (process number)
#   to become the new coordinator.
# * **Mechanism:** An election message containing the IDs of all processes encountered
#   so far is circulated around the ring.
# * **Preemption:** If a process receives an election message, it adds its ID to the
#   list and forwards the message to its neighbor.
# * **Completion:** When the message returns to the initiator, the process with the
#   highest ID in the list is declared the winner and a second message is sent
#   to inform all processes of the new coordinator. (The provided code simplifies
#   this by only tracking the current highest ID encountered).
#
# ## 2. Code Structure and Variables
#
# * **`processes`:** A list of unique IDs representing all processes in the system,
#   arranged in the logical ring order.
# * **`initiator`:** The process that detects the failure of the old coordinator
#   and starts the election.
# * **`failed_processes`:** A list of processes currently considered dead/failed.
# * **`n`:** The total number of processes.
#
# ## 3. The `ring_algo` Function Logic
#
# ### A. Initiator Failure Check
# * It first checks if the designated `initiator` has failed.
# * If the initiator failed, it searches the ring (starting from the failed initiator's
#   position) for the next **alive** process and reassigns it as the new initiator.
#
# ### B. Election Message Circulation (Simplified)
# * The loop simulates the election message passing for `n-1` steps (to almost complete a round).
# * **Finding the Next Alive Process:** The crucial part is handling failed neighbors:
#   1. It checks the next immediate neighbor (`next_process`).
#   2. If the neighbor has failed, the current process **skips** that failed process
#      (and subsequent failed ones) and sends the message directly to the first
#      **alive** process it finds after the failure(s).
#   3. This simulates a "skipping" mechanism where the election message bypasses dead nodes.
#
# ### C. Coordinator Determination
# * **`coordinator`** variable: This variable tracks the highest process ID that the
#   election message has passed through *so far*.
# * **Selection:** `if next_process > coordinator: coordinator = next_process`. This
#   logically selects the highest ID among the participating (alive) processes as
#   the new leader.
#
# ### D. Final Output
# * After the simulation completes one round of messaging, the process with the
#   highest ID found (`coordinator`) is declared the new leader.
#
# ## 4. Main Driver Logic
# * The user enters the list of processes and the current leader is determined as the maximum ID.
# * A single process is chosen randomly to fail (`failed_process`).
# * The simulation runs the `ring_algo` twice, once for `initiator1` and once for `initiator2`,
#   to show that the result (the new coordinator) should be the same regardless of
#   who initiates the election, provided they are alive.