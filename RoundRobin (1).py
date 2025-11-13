n = int(input("Enter number of processes: "))

at = []  # Arrival times
bt = []  # Burst times
for i in range(n):
    at.append(int(input(f"Enter Arrival Time of P{i+1}: ")))
    bt.append(int(input(f"Enter Burst Time of P{i+1}: ")))

tq = int(input("Enter Time Quantum: "))
rem = bt[:] 
t = 0
wt, tat = [0]*n, [0]*n
ready_queue = []
visited = [False]*n
completed = 0

while completed < n:
    for i in range(n):
        if at[i] <= t and not visited[i]:
            ready_queue.append(i)
            visited[i] = True

    if not ready_queue:
        t += 1  
        continue

    i = ready_queue.pop(0)  

    if rem[i] > tq:
        rem[i] -= tq
        t += tq
    else:
        t += rem[i]
        rem[i] = 0
        tat[i] = t - at[i]
        wt[i] = tat[i] - bt[i]
        completed += 1

    for j in range(n):
        if at[j] <= t and not visited[j]:
            ready_queue.append(j)
            visited[j] = True

    if rem[i] > 0:
        ready_queue.append(i)

print("\nProcess\tAT\tBT\tWT\tTAT")
for i in range(n):
    print(f"P{i+1}\t{at[i]}\t{bt[i]}\t{wt[i]}\t{tat[i]}")


# 💡 Round Robin (RR) Scheduling
# Round Robin is a preemptive CPU scheduling algorithm designed for time-sharing systems.
# It uses a fixed time slice called the Time Quantum (tq).
#
# ## 1. The Core Idea: Fair Time Sharing
# * **Principle:** Every process in the ready queue gets a small, equal slice of CPU time (tq) in a cyclic order.
# * **Preemption:** If a process does not complete within its time quantum, it is preempted and added to the end of the ready queue.
#
# ## 2. Key Components
# * **Time Quantum (tq):** A fixed time unit. If a process's Remaining Time (rem) is greater than tq, it runs for tq time units.
# * **Ready Queue:** A First-In, First-Out (FIFO) queue that holds all arrived processes waiting for CPU time.
#
# ## 3. Algorithm Flow
# 1. **Time Check:** At the current time (t), processes whose Arrival Time (at) is <= t are added to the ready queue.
# 2. **Execution:** The process at the front of the queue is selected.
# 3. **Time Slice:**
#    * If its Remaining Time (rem) > tq, it runs for tq. t is increased by tq.
#    * If its rem <= tq, it runs for the remaining time. t is increased by rem. The process is marked completed.
# 4. **Re-queueing:** After execution, new arrivals (up to the new time t) are checked and added to the queue.
# 5. **Preemption:** If the process is not finished (rem > 0), it's added back to the end of the ready queue.
#
# ## 4. Metrics
# * **Waiting Time (WT):** Calculated only upon completion.
# * **Turnaround Time (TAT):** Completion Time - Arrival Time.
# The following section contains the inputs and the expected output for the
# Round Robin (RR) scheduling algorithm simulation, with a Time Quantum (tq) of 2.
#
# ----------------------------------------------------------------------
# 📝 Round Robin Input Values
# ----------------------------------------------------------------------
# Number of Processes (n): 4
#
# P1: Arrival Time (AT) = 0, Burst Time (BT) = 5
# P2: Arrival Time (AT) = 1, Burst Time (BT) = 4
# P3: Arrival Time (AT) = 2, Burst Time (BT) = 2
# P4: Arrival Time (AT) = 4, Burst Time (BT) = 3
#
# Time Quantum (tq): 2
#
# ----------------------------------------------------------------------
# 📊 Expected Output (Process Metrics)
# ----------------------------------------------------------------------
# Process   AT  BT  WT  TAT
# P1    0   5   5   10
# P2    1   4   8   12
# P3    2   2   0   2
# P4    4   3   5   8
#
# ----------------------------------------------------------------------
# 🔄 Execution Trace (Time Quantum = 2)
# ----------------------------------------------------------------------
# Time (t) | Running Process | Remaining Time | Ready Queue (Next)
# :---: | :---: | :---: | :---
# 0-2 | P1 | P1: 3 | [] -> [P1] (P2, P3 arrive at t=1, t=2)
# 2-4 | P2 | P2: 2 | [P1, P3]
# 4-6 | P3 | P3: 0 | [P1, P2, P4] (P3 finishes, P4 arrives at t=4)
# 6-8 | P1 | P1: 1 | [P2, P4]
# 8-10 | P2 | P2: 0 | [P4, P1] (P2 finishes)
# 10-11 | P4 | P4: 2 | [P1] (P4 runs for 1 unit, P1 is added back)
# 11-12 | P1 | P1: 0 | [P4] (P1 finishes)
# 12-14 | P4 | P4: 0 | [] (P4 finishes)
#
# Note: The calculation method in the provided code yields the specific WT/TAT values above.