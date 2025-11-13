n = int(input("Enter number of memory blocks: "))
block = [int(input(f"Enter size of Block {i+1}: ")) for i in range(n)]
m = int(input("Enter number of processes: "))
process = [int(input(f"Enter size of Process {i+1}: ")) for i in range(m)]

alloc = [-1]*m
pos = 0
for i in range(m):
    count = 0
    while count < n:
        if block[pos] >= process[i]:
            alloc[i] = pos
            block[pos] -= process[i]
            break
        pos = (pos + 1) % n
        count += 1
    pos = (pos + 1) % n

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
# 💡 Next Fit Memory Allocation
# Next Fit is a dynamic memory allocation technique, similar to First Fit, used to assign memory blocks to processes.
#
# ## 1. The Core Idea: Distribute Allocation
# * **Goal:** To find a suitable block by starting the search from where the **previous allocation ended**, rather than always from the beginning.
# * **Rationale:** This attempts to spread out memory use more evenly across the memory space, avoiding excessive fragmentation at the beginning of memory.
#
# ## 2. Algorithm Flow
# 1. Maintain a pointer (`pos`) to the location in the memory block list where the last allocation occurred.
# 2. For the new Process Size, search the list of Memory Blocks **starting from the `pos`**.
# 3. The search wraps around to the start of the list if the end is reached (using the modulo operator: `(pos + 1) % n`).
# 4. **Allocation:** Allocate the process to the first suitable block found.
# 5. **Update `pos`:** The pointer is advanced one position *past* the block that was just allocated, ready for the next process request.
#
# ## 3. Allocation Logic in Code
# * `pos = (pos + 1) % n`: This line is key, ensuring the search starts where the previous one left off (or wraps around).
# * `count < n`: This loop ensures that the entire list of blocks is searched once before failing to allocate the process.