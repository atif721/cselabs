# SJF (Non-Preemptive) Scheduling
processes = []
n = int(input("Enter number of processes: "))

for i in range(1, n + 1):
    pid = input(f"\nEnter Process ID {i}: ")
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    processes.append([pid, at, bt])

print("\n\nProcess List")
print("-" * 30)
print("PID\tAT\tBT")
print("-" * 30)

for p in processes:
    print(f"{p[0]}\t{p[1]}\t{p[2]}")
print("-" * 30)

processes.sort(key=lambda x: x[1])

current_time = total_wt = total_tat = 0
result = []
gantt = []
completed = []

while len(completed) < n:
    available = []
    for p in processes:
        if p not in completed and p[1] <= current_time:
            available.append(p)

    if not available:
        next_arrival = min(
            p[1] for p in processes
            if p not in completed
        )
        gantt.append(["Idle", current_time, next_arrival])
        current_time = next_arrival
        continue
    selected = min(available, key=lambda x: x[2])

    pid = selected[0]
    at = selected[1]
    bt = selected[2]

    start_time = current_time
    ct = start_time + bt

    tat = ct - at
    wt = tat - bt

    result.append([pid, at, bt, start_time, ct, tat, wt])
    gantt.append([pid, start_time, ct])

    current_time = ct
    total_tat += tat
    total_wt += wt
    completed.append(selected)

print("\n\nSJF (Non-Preemptive) Scheduling Table")
print("-" * 70)
print("PID\tAT\tBT\tST\tCT\tTAT\tWT")
print("-" * 70)

for p in result:
    print(
        f"{p[0]}\t{p[1]}\t{p[2]}\t"
        f"{p[3]}\t{p[4]}\t{p[5]}\t{p[6]}"
    )
print("-" * 70)

print(f"\nAverage Waiting Time    : {total_wt / n:.2f}")
print(f"Average Turnaround Time : {total_tat / n:.2f}")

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

print(f" {gantt[0][1]}", end="")
for p in gantt:
    print(f"{p[2]:>12}", end="")
print()