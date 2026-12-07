journey_times = [int(input("Enter journey time: ")),0,0,0,0,0]
min_time = journey_times[0]
max_time = journey_times[0]

for i in range(5):
    time = int(input("Enter journey time: "))
    journey_times[i+1] = time
    if time < min_time:
        min_time = time
    elif time > max_time:
        max_time = time

time_range = max_time - min_time
print(f"Smallest time: {min_time}")
print(f"Longest time: {max_time}")
print(f"Range: {time_range}")