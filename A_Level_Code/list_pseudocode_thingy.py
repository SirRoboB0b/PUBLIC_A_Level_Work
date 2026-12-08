pupils_list = [f"pupil{i+1}" for i in range(20)]

GROUP_1 = []
GROUP_2 = []

for pupil in pupils_list:
    if pupils_list.index(pupil) % 2 == 0:
        GROUP_1.append(pupil)
    else:
        GROUP_2.append(pupil)

print(pupils_list)
print(GROUP_1)
print(GROUP_2)