n = int(input("Enter number of memory blocks: "))
block = [int(input(f"Enter size of Block {i+1}: ")) for i in range(n)]
m = int(input("Enter number of processes: "))
process = [int(input(f"Enter size of Process {i+1}: ")) for i in range(m)]

alloc = [-1]*m
for i in range(m):
    for j in range(n):
        if block[j] >= process[i]:
            alloc[i] = j
            block[j] -= process[i]
            break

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
#1  FIRST FIT is a memory allocation method used in Operating Systems.
#2  It scans memory blocks from the beginning to find the first large-enough block.
#3  The moment a suitable block is found, the process is allocated to it.
#4  The remaining size of that block is reduced after allocation.
#5  Search for every new process always starts from the first block.
#6  Example: Blocks [100, 500, 200], Process=120 → allocated to 500 (first fit).
#7  It is very fast because it stops searching after the first match.
#8  It may create external fragmentation since gaps appear between allocated blocks.
#9  Not optimal for space utilization because it doesn’t check all blocks.
#10 Advantage: Simple and efficient in execution.
#11 Disadvantage: May waste memory due to improper fitting.
