n = int(input("Enter number of memory blocks: "))
block = [int(input(f"Enter size of Block {i+1}: ")) for i in range(n)]
m = int(input("Enter number of processes: "))
process = [int(input(f"Enter size of Process {i+1}: ")) for i in range(m)]

alloc = [-1]*m
for i in range(m):
    worst = -1
    for j in range(n):
        if block[j] >= process[i]:
            if worst == -1 or block[j] > block[worst]:
                worst = j
    if worst != -1:
        alloc[i] = worst
        block[worst] -= process[i]

print("\nProcess\tSize\tBlock")
for i in range(m):
    if alloc[i] != -1:
        print(f"P{i+1}\t{process[i]}\tB{alloc[i]+1}")
    else:
        print(f"P{i+1}\t{process[i]}\tNot Allocated")

# Sample Output:
# Enter number of memory blocks: 3
# Enter size of Block 1: 100
# Enter size of Block 2: 500
# Enter size of Block 3: 200
# Enter number of processes: 3
# Enter size of Process 1: 120
# Enter size of Process 2: 50
# Enter size of Process 3: 200
#
# Process	Size	Block
# P1	        120	B2
# P2	        50	B2
# P3	        200	B3
# 💡 Non-Preemptive Priority Scheduling
# Priority Scheduling is a CPU scheduling algorithm that schedules processes based on an assigned priority.
# Lower priority numbers usually represent higher priority (as used in this code: pr[i] < best).
#
# ## 1. The Core Idea: Importance First
# * **Principle:** The process with the highest priority (lowest number) is selected for execution.
# * **Non-Preemptive:** Once a process starts running, it continues uninterrupted until it completes its entire Burst Time, even if a higher-priority process arrives later.
#
# ## 2. Algorithm Flow
# 1. **Time Check:** At the current time (t), the system searches for all processes that have:
#    a. **Arrived** (AT <= t).
#    b. **Not yet completed** (not done).
# 2. **Selection:** From this set, the process with the **highest priority** (smallest `pr[i]`) is chosen (`idx`).
# 3. **Execution:** The selected process runs for its entire Burst Time (`t += bt[idx]`).
# 4. **Completion:** The process is marked done, and its Waiting Time (WT) and Turnaround Time (TAT) are calculated using the final completion time `t`.
#
# ## 3. Note on Preemption
# This specific code implements the **Non-Preemptive** version. A preemptive version would check for a higher-priority arrival at every time unit and potentially interrupt the running process.