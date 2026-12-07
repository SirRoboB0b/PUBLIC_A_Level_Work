from math import sqrt

to_read = [1,2,3,4,5,6]

def read_list(l : list) -> list:
    output = []
    for i in range(len(l)):
        output.append(l[i])
    return output
    
def reverse_output(l : list) -> None:
    l_reversed = l[::-1]
    for i in range(len(l)):
        print(l_reversed[i])
        
def std_deviation(l : list) -> float:
    return sqrt((sum([i ** 2 for i in l])/len(l)) - ((sum(l)/len(l)) ** 2))
        
def total_and_average(l : list) -> None:
    print(f"The total of the list is: {sum(l)}")
    print(f"The average of the list is: {sum(l)/len(l)}")
    print(f"The standard deviation of the list is: {std_deviation(l)}")
        
reverse_output(read_list(to_read))

total_and_average(read_list(to_read))
