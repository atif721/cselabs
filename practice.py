# Priority Scheduling (Non-Preemptive)
processes = []
n = int(input("Enter number of processes: "))

for i in range(1, n + 1):
    pid = input(f"\nEnter Process ID {i}: ")
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    pr = int(input("Priority: "))
    processes.append([pid, at, bt, pr])

print("\n\nProcess List")
print("-" * 30)
print("PID\tAT\tBT\tPR")
print("-" * 30)

for p in processes:
    print(f"{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}")
print("-" * 30)

processes.sort(key=lambda x: x[1])

current_time = 0
total_wt = 0
total_tat = 0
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
    selected = min(available, key=lambda x: x[3])

    pid = selected[0]
    at = selected[1]
    bt = selected[2]
    pr = selected[3]

    start_time = current_time
    ct = start_time + bt

    tat = ct - at
    wt = tat - bt

    result.append([pid, at, bt, pr, start_time, ct, tat, wt])
    gantt.append([pid, start_time, ct])

    current_time = ct
    total_wt += wt
    total_tat += tat

    completed.append(selected)

print("\n\nPriority Scheduling Table")
print("-" * 65)
print("PID\tAT\tBT\tPR\tST\tCT\tTAT\tWT")
print("-" * 65)

for p in result:
    print(
        f"{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}\t"
        f"{p[4]}\t{p[5]}\t{p[6]}\t{p[7]}"
    )
print("-" * 65)

print(f"\nAverage Waiting Time    : {total_wt/n:.2f}")
print(f"Average Turnaround Time : {total_tat/n:.2f}")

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
