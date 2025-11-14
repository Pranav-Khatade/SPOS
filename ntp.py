import time
import random

def ntp():
    print("\n--------------CLOCK SYNC USING NTP--------------")
    t1=time.time()
    networkDelay=random.uniform(1,5)
    time.sleep(networkDelay)

    t2=time.time()
    t3=t2+2
    time.sleep(networkDelay)
    t4=time.time()

    offset=((t2-t1)+(t3-t4))/2
    delay=(t4-t1)-(t3-t2)

    print(f"Client send time: {t1}")
    print(f"Server receive time: {t2}")
    print(f"Server send time: {t3}")
    print(f"Client recrive time: {t4}")
    print()

    print(f"Client send time: {time.ctime(t1)}")
    print(f"Server receive time: {time.ctime(t2)}")
    print(f"Server send time: {time.ctime(t3)}")
    print(f"Client receive time: {time.ctime(t4)}")
    print()

    print(f"Calculated Offset: {offset} sec")
    print(f"Network Delay: {delay} sec")

    adjusted=t1+offset
    print(f"Adjusted Time: {adjusted}")
    print(f"Adjusted Time: {time.ctime(adjusted)}")
ntp()




'''============================================================
EXPLANATION OF NTP SIMULATION CODE

This program simulates how the Network Time Protocol (NTP) synchronizes a client clock with a server clock.

The function ntp() starts by printing a header for clarity.

t1 stores the client’s timestamp when it sends a request.

A random network delay (1 to 5 seconds) is generated to simulate real network latency.

time.sleep(networkDelay) pauses the program to represent the delay.

t2 stores the time when the server receives the request (simulated).

t3 is the server’s “send time,” artificially set to 2 seconds after t2.

Again, time.sleep(networkDelay) simulates the reply delay.

t4 stores the time when the client receives the server’s response.

NTP uses four timestamps:
t1 = client send
t2 = server receive
t3 = server send
t4 = client receive

Using these, NTP calculates:
Offset = ((t2 - t1) + (t3 - t4)) / 2
Delay = (t4 - t1) - (t3 - t2)

Offset = difference between client and server clocks.
Delay = total round-trip network delay.

The program prints the raw times as numbers and as human-readable times (using time.ctime).

Finally:
adjusted = t1 + offset
This gives the corrected client time.

The program prints the adjusted clock both in seconds and readable format, showing how the client corrects its time using NTP formulas.

============================================================'''