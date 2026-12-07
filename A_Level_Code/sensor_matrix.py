sensor_matrix = [[0.0 for i in range(4)] for n in range(3)]

alert_counter = 0
max_temp = 0.0
max_position = [0,0]

for i in range(3): #outer loop
    for n in range(4): #inner loop
        sensor_matrix[i][n] = float(input("Enter a sensor reading: "))
        if sensor_matrix[i][n] > 70:
            alert_counter += 1
            print(f"Alert at row {i} column {n}!")
        if sensor_matrix[i][n] > max_temp:
            max_temp = sensor_matrix[i][n]
            max_position = [i, n]

print(f"There were {alert_counter} alerts")
print(f"The highest recorded temperature was {max_temp}, at position {max_position[0]}, {max_position[1]} (sensor {sum([max_position[0]*3, max_position[1]])})")



