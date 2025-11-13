import random

def bully_election(processes, initiator, failed_processes, election_in_progress):
    # If initiator itself failed, it cannot start election, so just return None
    if initiator in failed_processes:
        return None

    if initiator in election_in_progress:
        # Already in election, avoid infinite recursion
        return None
    election_in_progress.add(initiator)

    print(f"\nProcess {initiator} initiates election.")
    
    higher_processes = [p for p in processes if p > initiator]
    replies = []
    
    # Initiator sends election messages to all higher processes
    for hp in higher_processes:
        if hp in failed_processes:
            print(f"Process {initiator} sends election message to Process {hp} -- no reply (Process {hp} failed)")
        else:
            print(f"Process {initiator} sends election message to Process {hp} -- OK")
            replies.append(hp)

    # If no higher process replies, initiator becomes coordinator
    if not replies:
        print(f"Process {initiator} becomes coordinator.")
        # Send coordinator message to all other alive processes
        for p in processes:
            if p != initiator and p not in failed_processes:
                print(f"Process {initiator} sends coordinator message to Process {p}")
        return initiator
    
    # Otherwise, higher processes initiate election recursively
    coordinators = []
    for rp in replies:
        c = bully_election(processes, rp, failed_processes, election_in_progress)
        if c is not None:
            coordinators.append(c)

    # The coordinator is the max among all returned coordinators
    return max(coordinators) if coordinators else None

def main():
    n = int(input("Enter the number of processes: "))
    processes = []
    for i in range(n):
        p = int(input(f"Enter process {i+1}: "))
        processes.append(p)
    
    processes = sorted(processes)
    current_leader = max(processes)
    print(f"Current Leader is Process {current_leader}")
    
    # Randomly fail one process (different from leader)
    failed_process = random.choice([p for p in processes if p != current_leader])
    failed_processes = [failed_process]
    print(f"(Debug) Process {failed_process} has failed.")
    
    initiator = int(input("Enter the initiator process for election: "))
    
    if initiator not in processes:
        print("Invalid initiator!")
        return
    
    # If initiator failed, find next alive process to start election
    if initiator in failed_processes:
        alive_processes = [p for p in processes if p not in failed_processes]
        higher_alive = [p for p in alive_processes if p > initiator]
        if higher_alive:
            new_initiator = min(higher_alive)
            print(f"Initiator Process {initiator} has failed. Process {new_initiator} becomes new initiator.")
            initiator = new_initiator
        else:
            # No higher process, lowest alive initiates
            initiator = min(alive_processes)
            print(f"Initiator Process {initiator} starts election (no higher alive process).")
    
    print("\nStarting Bully Election Algorithm:")
    
    coordinator = bully_election(processes, initiator, failed_processes, set())
    
    print(f"\nElection completed. New Coordinator is Process {coordinator}")

if __name__ == "__main__":
    main()


# 💡 Bully Election Algorithm Simulation
# This code simulates the Bully Election Algorithm, a leader election protocol
# used in distributed systems when the current coordinator fails.
#
# ## 1. Core Concept: Bully Election
# * **Goal:** To select the process with the **highest ID** among all currently
#   **alive** processes to become the new coordinator.
# * **Mechanism (Bullying):** A process that detects a coordinator failure sends
#   "Election" messages to all processes with **higher IDs**.
#   - If a higher-ID process replies, the initiator is "bullied" and waits for
#     the higher-ID process to take over the election.
#   - If an initiator receives no replies, it declares itself the coordinator and
#     sends "Coordinator" messages to all lower-ID processes.
# * **Hierarchy:** The algorithm naturally favors the process with the maximum ID.
#
# ## 2. Code Structure and Variables
#
# * **`processes`:** A sorted list of all process IDs in the system.
# * **`initiator`:** The process that starts the election after detecting a failure.
# * **`failed_processes`:** A list of processes currently considered dead.
# * **`election_in_progress`:** A set used to track processes currently participating
#   in the recursive call stack to prevent infinite loops/redundant elections.
#
# ## 3. The `bully_election` Function Logic
#
# ### A. Initiation and Recursion Guard
# * The function first checks if the `initiator` itself has failed (returning None if so).
# * It adds the `initiator` to `election_in_progress` to mark its participation.
#
# ### B. Sending Election Messages
# * The initiator identifies all `higher_processes` (processes with an ID greater than its own).
# * It sends an "Election" message to each of them.
# * **Reply Check:** If a higher process is not in `failed_processes`, it is added to the `replies` list (simulating an "OK" reply).
#
# ### C. Coordinator Self-Declaration (No Replies)
# * `if not replies:`: If the initiator receives **no replies** from any higher-ID process (because they are all failed or don't exist), it wins the election.
# * It immediately declares itself the `coordinator` and sends "Coordinator" messages to all other alive processes.
#
# ### D. Handing Off (Replies Received)
# * If replies are received, the initiator is "bullied" and must wait.
# * It starts a **recursive call** (`bully_election`) for each higher-ID process that replied (`rp`).
# * This simulates the higher-ID process taking over and starting its own election to find the absolute highest ID.
# * The function returns the maximum ID among all returned coordinators.
#
# ## 4. Main Driver Logic (`main` function)
# * It gathers process IDs and determines the initial leader (`max(processes)`).
# * It simulates a single, random non-leader process failure (`failed_process`).
# * **Initiator Handling:** If the user-input `initiator` has failed, the code finds the
#   smallest ID among the alive processes *higher* than the failed initiator to take over
#   the initiation, ensuring an alive process always starts the election.
# * Finally, it calls the `bully_election` function to run the protocol and print the final leader.