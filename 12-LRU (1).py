pages = list(map(int, input("Enter page reference string (space separated): ").split()))
frames = int(input("Enter number of frames: "))

s, faults = [], 0
for p in pages:
    if p not in s:
        if len(s) < frames:
            s.append(p)
        else:
            s.pop(0)
            s.append(p)
        faults += 1
    else:
        s.remove(p)
        s.append(p)
    print("Frames:", s)

print("Total Page Faults:", faults)

# Sample Output:
# Enter page reference string (space separated): 7 0 1 2 0 3 0 4
# Enter number of frames: 3
# Frames: [7]
# Frames: [7, 0]
# Frames: [7, 0, 1]
# Frames: [0, 1, 2]
# Frames: [1, 2, 0]
# Frames: [2, 0, 3]
# Frames: [2, 3, 0]
# Frames: [3, 0, 4]
# Total Page Faults: 6



# 💡 Least Recently Used (LRU) Page Replacement Algorithm
# LRU is a page replacement algorithm used in virtual memory management to decide
# which page in a full memory frame should be swapped out (replaced) when a new
# page needs to be loaded.
#
# ## 1. The Core Idea: Recency
# * **Principle:** Replace the page that has not been used for the **longest period of time**.
# * **Rationale:** This relies on the principle of **locality of reference**—if a page hasn't been used recently, it is less likely to be used again soon.
#
# ## 2. Data Structure and Implementation
# The list `s` (representing the memory frames) is used as a mechanism to track recency:
# * The **front** of the list (index 0) holds the **Least Recently Used (LRU)** page.
# * The **back** (end) of the list holds the **Most Recently Used (MRU)** page.
#
# ## 3. Algorithm Flow
#
# **A. Page Hit (p is already in s):**
# 1. The page is found in memory (a hit).
# 2. To update its recency, the page is first removed from its current position: `s.remove(p)`.
# 3. The page is then added to the back of the list: `s.append(p)`.
#    * This action moves the page to the MRU position.
#
# **B. Page Fault (p is NOT in s):**
# 1. **Frames Not Full:** If `len(s) < frames`, the new page `p` is simply added to the back (`s.append(p)`), increasing the page fault count.
# 2. **Frames Full (Replacement):**
#    a. The page at the front (index 0), which is the LRU page, is removed: `s.pop(0)`.
#    b. The new page `p` is added to the back (MRU position): `s.append(p)`.
#    c. The page fault count is incremented.
#
# ## 4. Goal
# The algorithm minimizes the total number of **Page Faults** by making efficient replacement decisions based on past usage history.