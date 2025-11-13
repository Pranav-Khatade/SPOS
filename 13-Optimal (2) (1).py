pages = list(map(int, input("Enter page reference string (space separated): ").split()))
frames = int(input("Enter number of frames: "))

s, faults = [], 0
for i in range(len(pages)):
    p = pages[i]
    if p not in s:
        if len(s) < frames:
            s.append(p)
        else:
            farthest, idx = -1, -1
            for j in range(len(s)):
                if s[j] not in pages[i+1:]:
                    idx = j
                    break
                else:
                    pos = pages[i+1:].index(s[j])
                    if pos > farthest:
                        farthest, idx = pos, j
            s[idx] = p
        faults += 1
    print("Frames:", s)

print("Total Page Faults:", faults)

# Sample Output:
# Enter page reference string (space separated): 7 0 1 2 0 3 0 4
# Enter number of frames: 3
# Frames: [7]
# Frames: [7, 0]
# Frames: [7, 0, 1]
# Frames: [2, 0, 1]
# Frames: [2, 0, 1]
# Frames: [2, 0, 3]
# Frames: [2, 0, 3]
# Frames: [4, 0, 3]
# Total Page Faults: 6
# 💡 Optimal (OPT) Page Replacement Algorithm
# The Optimal algorithm is a page replacement strategy used in virtual memory systems to minimize page faults.
#
# ## 1. The Core Idea: Look into the Future
# * **Goal:** When a page fault occurs and a frame is full, replace the page that **will not be used for the longest period of time** in the future.
# * **Nature:** It is impossible to implement in a real operating system because it requires perfect knowledge of the future page reference string. It serves as a benchmark for comparison with other algorithms (like LRU, FIFO).
#
# ## 2. Algorithm Flow
# 1. **Page Hit:** If the requested page (p) is already in the frames (s), do nothing.
# 2. **Page Fault - Not Full:** If the frames are not full, simply add the new page.
# 3. **Page Fault - Full:**
#    a. **Search:** For every page currently in the frames (s), look ahead in the remaining reference string (`pages[i+1:]`).
#    b. **Selection:**
#       * If a page in the frame **will never be referenced again** (`not in pages[i+1:]`), choose it for replacement (`break`).
#       * Otherwise, find the page whose next reference occurs **farthest away** (`pos > farthest`).
#    c. **Replacement:** Replace the selected page with the new page (p).
# 4. **Tracking:** The total number of page faults is counted.