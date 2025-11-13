class Synchronization:
    def __init__(self):  
        self.a = [0] * 10
        self.mutex = [1]
        self.empty = [10]
        self.full = [0]
        self.in_ = [0]  
        self.out = [0]

    def wait(self, x):
        if x[0] > 0:
            x[0] -= 1

    def signal(self, x):
        x[0] += 1

    def producer(self):
        if self.empty[0] > 0 and self.mutex[0] == 1:
            self.wait(self.empty)
            self.wait(self.mutex)
            data = int(input("Data to be produced: "))
            self.a[self.in_[0]] = data
            self.in_[0] = (self.in_[0] + 1) % 10
            self.signal(self.mutex)
            self.signal(self.full)
        else:
            print("Buffer is full, cannot produce!")

    def consumer(self):
        if self.full[0] > 0 and self.mutex[0] == 1:
            self.wait(self.full)
            self.wait(self.mutex)
            print("Data consumed is:", self.a[self.out[0]])
            self.out[0] = (self.out[0] + 1) % 10
            self.signal(self.mutex)
            self.signal(self.empty)
        else:
            print("Buffer is empty, cannot consume!")

def main():
    s = Synchronization()
    while True:
        print("\n1. Producer\n2. Consumer\n3. Exit")
        fchoice = int(input("Enter your choice: "))
        if fchoice == 1:
            s.producer()
        elif fchoice == 2:
            s.consumer()
        elif fchoice == 3:
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__": 
    main()

# 💡 Producer-Consumer Problem using Semaphores and Mutex
# This code simulates a classic operating system synchronization problem where a
# Producer process generates data and a Consumer process consumes that data,
# both operating on a shared, finite buffer.
#
# ## 1. Synchronization Concept: Semaphores and Mutex
# This solution uses three conceptual semaphores (implemented as single-element lists):
# * **Mutex (self.mutex):** A binary semaphore (lock) used to enforce **mutual exclusion**.
#   - It ensures that only one process (producer OR consumer) can access the shared buffer (self.a) at a time, preventing race conditions during data manipulation.
#   - Initial value: 1 (Buffer is free).
# * **Empty (self.empty):** A counting semaphore tracking the number of **empty slots** in the buffer.
#   - Initial value: 10 (Size of the buffer).
# * **Full (self.full):** A counting semaphore tracking the number of **filled slots** in the buffer.
#   - Initial value: 0 (Buffer is initially empty).
#
# ## 2. Core Operations (wait and signal)
# * **wait(x) (Decrement):** Decreases the semaphore count (x[0] -= 1).
#   - Conceptually, if the count is 0, the process would block/wait (the code simplifies this by checking the condition before calling wait).
# * **signal(x) (Increment):** Increases the semaphore count (x[0] += 1).
#   - Conceptually, this wakes up a blocked process waiting on this semaphore.
#
# ## 3. Producer Logic
# The producer follows the sequence:
# 1. **Check Capacity:** Checks if `empty[0] > 0` (buffer is not full) AND `mutex[0] == 1` (buffer is not locked).
# 2. **wait(empty):** Decrements the `empty` count (reserves a slot).
# 3. **wait(mutex):** Acquires the lock to enter the critical section.
# 4. **Critical Section (Produce):** Puts data into the buffer using the `in_` pointer.
# 5. **signal(mutex):** Releases the lock.
# 6. **signal(full):** Increments the `full` count (announces a slot is filled).
#
# ## 4. Consumer Logic
# The consumer follows the sequence:
# 1. **Check Data:** Checks if `full[0] > 0` (buffer is not empty) AND `mutex[0] == 1` (buffer is not locked).
# 2. **wait(full):** Decrements the `full` count (notes a slot will be emptied).
# 3. **wait(mutex):** Acquires the lock to enter the critical section.
# 4. **Critical Section (Consume):** Removes and prints data from the buffer using the `out` pointer.
# 5. **signal(mutex):** Releases the lock.
# 6. **signal(empty):** Increments the `empty` count (announces a slot is free).

# ----------------------------------------------------------------------
# 📝 Producer-Consumer (Mutex) Input Sequence
# ----------------------------------------------------------------------
# This is an interactive program. Below shows the sequence of user choices (fchoice)
# and data input. Buffer size is 10. Initial state: empty=10, full=0, mutex=1.
#
# Choice 1: Produce Data 50
#   -> Enter your choice: 1
#   -> Data to be produced: 50
#
# Choice 2: Produce Data 60
#   -> Enter your choice: 1
#   -> Data to be produced: 60
#
# Choice 3: Consume Data
#   -> Enter your choice: 2
#
# Choice 4: Consume Data
#   -> Enter your choice: 2
#
# Choice 5: Exit
#   -> Enter your choice: 3
#
# ----------------------------------------------------------------------
# 📊 Expected Output (Console Interaction)
# ----------------------------------------------------------------------
#
# Enter your choice: 1
# Data to be produced: 50
#
# Enter your choice: 1
# Data to be produced: 60
#
# Enter your choice: 2
# Data consumed is: 50
#
# Enter your choice: 2
# Data consumed is: 60
#
# Enter your choice: 3
# (Program exits)
#
# ----------------------------------------------------------------------
# 🧠 State Changes
# ----------------------------------------------------------------------
# | Action | empty | full | mutex | Buffer (self.a) | in_ | out |
# | :--- | :-: | :-: | :-: | :--- | :-: | :-: |
# | Initial | 10 | 0 | 1 | [0, 0, ...] | 0 | 0 |
# | Produce 50 | 9 | 1 | 1 | [50, 0, ...] | 1 | 0 |
# | Produce 60 | 8 | 2 | 1 | [50, 60, ...] | 2 | 0 |
# | Consume 50 | 9 | 1 | 1 | [50, 60, ...] | 2 | 1 |
# | Consume 60 | 10 | 0 | 1 | [50, 60, ...] | 2 | 2 |