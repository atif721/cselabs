# Round Robin Scheduling
from collections import deque

processes = []
n = int(input("Enter number of processes: "))

for i in range(1, n + 1):
    pid = input(f"\nEnter Process ID {i}: ")
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    processes.append([pid, at, bt])

TQ = int(input("\nEnter Time Quantum: "))

print("\n\nProcess List")
print("-" * 20)
print("PID\tAT\tBT")
print("-" * 20)

for p in processes:
    print(f"{p[0]}\t{p[1]}\t{p[2]}")

print("-" * 20)

# Sort according to Arrival Time
processes.sort(key=lambda x: x[1])

# Initialization
current_time = total_wt = total_tat = 0

queue = deque()
remaining_bt = [p[2] for p in processes]
completed = [0] * n
result = []
gantt = []
i = 0

# Round Robin Scheduling Algorithm
while i < n or queue:
    while i < n and processes[i][1] <= current_time:
        queue.append(i)
        i += 1

    if not queue:
        next_arrival = processes[i][1]

        gantt.append(["Idle", current_time, next_arrival])
        current_time = next_arrival
        continue

    index = queue.popleft()

    pid = processes[index][0]
    bt = remaining_bt[index]

    start_time = current_time
    exec_time = min(TQ, bt)

    current_time += exec_time
    remaining_bt[index] -= exec_time

    gantt.append([pid, start_time, current_time])

    while i < n and processes[i][1] <= current_time:
        queue.append(i)
        i += 1

    if remaining_bt[index] > 0:
        queue.append(index)
    else:
        completed[index] = current_time

# Calculate Metrics
print("\n\nRound Robin Scheduling Table")
print("-" * 55)
print("PID\tAT\tBT\tCT\tTAT\tWT")
print("-" * 55)

for i in range(n):
    pid, at, bt = processes[i]

    ct = completed[i]
    tat = ct - at
    wt = tat - bt

    total_tat += tat
    total_wt += wt

    result.append([pid, at, bt, ct, tat, wt])

    print(f"{pid}\t{at}\t{bt}\t{ct}\t{tat}\t{wt}")

print("-" * 55)

print(f"\nAverage Waiting Time    : {total_wt/n:.2f}")
print(f"Average Turnaround Time : {total_tat/n:.2f}")

# Gantt Chart
print("\n\nGantt Chart")
width = 11
print(" ", end="")
for p in gantt:
    print("+" + "-" * width, end="")
print("+")

print(" ", end="")
for p in gantt:
    print("|" + f"{p[0]:^{width}}", end="")
print("|")

print(" ", end="")
for p in gantt:
    print("+" + "-" * width, end="")
print("+")

print(f"{gantt[0][1]}", end="")
for p in gantt:
    print(f"{p[2]:>12}", end="")
print()
