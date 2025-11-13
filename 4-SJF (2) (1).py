n = int(input("Enter number of processes: "))
bt = []
at = []
for i in range(n):
    at.append(int(input(f"Enter Arrival Time of P{i+1}: ")))
    bt.append(int(input(f"Enter Burst Time of P{i+1}: ")))

rt = bt[:]
t = 0
complete = 0
wt = [0]*n
tat = [0]*n
while complete != n:
    shortest = -1
    mn = 9999
    for i in range(n):
        if at[i] <= t and rt[i] < mn and rt[i] > 0:
            mn = rt[i]
            shortest = i
    if shortest == -1:
        t += 1
        continue
    rt[shortest] -= 1
    if rt[shortest] == 0:
        complete += 1
        finish = t + 1
        wt[shortest] = finish - bt[shortest] - at[shortest]
        if wt[shortest] < 0:
            wt[shortest] = 0
    t += 1

for i in range(n):
    tat[i] = bt[i] + wt[i]

print("\nProcess\tAT\tBT\tWT\tTAT")
for i in range(n):
    print(f"P{i+1}\t{at[i]}\t{bt[i]}\t{wt[i]}\t{tat[i]}")

# Sample Output:
# Enter number of processes: 3
# Enter Arrival Time of P1: 0
# Enter Burst Time of P1: 7
# Enter Arrival Time of P2: 2
# Enter Burst Time of P2: 4
# Enter Arrival Time of P3: 4
# Enter Burst Time of P3: 1
#
# Process	AT	BT	WT	TAT
# P1	        0	7	5	12
# P2	        2	4	1	5
# P3	        4	1	0	1
# 💡 Shortest Remaining Time First (SRTF) Scheduling
# SRTF is a preemptive CPU scheduling algorithm used by operating systems to decide which process in the ready queue should be executed next.
# It aims to minimize the average waiting time of processes.
#
# ## 1. The Core Idea: The Shortest Job Wins
# SRTF is the preemptive version of the Shortest Job First (SJF) scheduling algorithm.
# * **SJF (Non-Preemptive):** Once a process starts running, it continues until it completes its entire Burst Time.
# * **SRTF (Preemptive):** The system continuously checks for the process that has the least amount of time remaining until completion.
#
# ## 2. Preemption in SRTF
# **Preemption** is the defining characteristic of SRTF. It means the CPU can be taken away from the currently running process and assigned to a newly arrived process, if the new process's Burst Time is shorter than the current process's Remaining Time.
#
# ## 3. Key Concepts
#
# | Term | Definition | Role in SRTF |
# | :--- | :--- | :--- |
# | **Burst Time (BT)** | Total CPU time needed for execution. | Used for initial Remaining Time. |
# | **Arrival Time (AT)** | Time process enters the ready queue. | Process must be arrived (AT <= Current Time). |
# | **Remaining Time (RT)** | Time process still needs to complete (RT initially = BT). | **The selection metric**: Smallest RT is chosen. |
# | **Waiting Time (WT)** | Total time spent waiting in the ready queue. | Primary metric SRTF aims to minimize. |
# | **Turnaround Time (TAT)** | Total time from arrival to completion. | TAT = Completion Time - Arrival Time. |
#
# ## 4. Disadvantage
# While SRTF is optimal for minimizing average waiting time, its major drawback is:
# * **Overhead:** It requires constant context switching and maintaining/comparing remaining times for all processes at frequent intervals, consuming CPU resources.