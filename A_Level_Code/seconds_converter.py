total_seconds = int(input("Enter the number of seconds: "))

hours = total_seconds // 3600
minutes_remainder = (total_seconds % 3600) // 60
seconds_remainder = total_seconds - ((hours*3600) + (minutes_remainder*60))

print(f"{hours}hr")
print(f"{minutes_remainder}m")
print(f"{seconds_remainder}s")