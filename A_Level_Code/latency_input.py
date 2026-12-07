latency = int(input("Enter the latency: "))

if latency < 0:
    print("Invalid")
elif latency >= 0 and latency <= 20:
    print("Excellent")
elif latency > 20 and latency <= 100:
    print("Acceptable")
elif latency > 100:
    print("Poor")

