n = int(input())
intervals = []
count = 0
while count < n:
    line = input().strip()
    if line == "":
        continue
    start, end = map(int, line.split())
    intervals.append([start, end])
    count += 1
intervals.sort()
merged = []
for start, end in intervals:
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)

for start, end in merged:
    print(start, end)
