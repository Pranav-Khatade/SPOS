n = int(input("Enter number of memory blocks: "))
block = [int(input(f"Enter size of Block {i+1}: ")) for i in range(n)]
m = int(input("Enter number of processes: "))
process = [int(input(f"Enter size of Process {i+1}: ")) for i in range(m)]

alloc = [-1]*m
for i in range(m):
    best = -1
    for j in range(n):
        if block[j] >= process[i]:
            if best == -1 or block[j] < block[best]:
                best = j
    if best != -1:
        alloc[i] = best
        block[best] -= process[i]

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
# P1	        120	B3
# P2	        50	B1
# P3	        200	B2
# 💡 Best Fit Memory Allocation
# Best Fit is a dynamic memory allocation technique used to assign memory blocks to processes.
#
# ## 1. The Core Idea: Minimize Waste
# * **Goal:** To select the smallest memory block that is still large enough to satisfy the process's request.
# * **Rationale:** This strategy attempts to leave the largest possible contiguous free memory block (hole) for future, larger processes, thereby reducing External Fragmentation.
#
# ## 2. Algorithm Flow
# 1. For a given Process Size, search through all available Memory Blocks.
# 2. Identify all blocks that are **large enough** (Block Size >= Process Size).
# 3. From this list, select the block that results in the **smallest difference** (Block Size - Process Size), which is the smallest *fit*.
# 4. **Allocation:** Allocate the process to this chosen block.
# 5. **Update:** The size of the allocated block is reduced by the process size (Block Size = Block Size - Process Size).
#
# ## 3. Allocation Logic in Code
# * `best = -1`: Tracks the index of the current best-fitting block.
# * `if block[j] < block[best]`: This is the Best Fit condition—it finds the smallest block that still satisfies the process size.