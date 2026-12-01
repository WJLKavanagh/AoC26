with open("input/1.txt", "r") as f:
    lines = f.readlines()

data = {}
for l in lines:
    val = int(l.strip())
    if val not in data:
        data[val] = 1
    else:
        data[val] += 1

# solve part A and B
largest = [0,0,0]
smallest = [0,0,0]
large_values = [0,0,0]
small_values = [999,999,999]
for k in data.keys():
    # find-max for part A
    if data[k] > large_values[0]:
        largest[2] = largest[1]
        large_values[2] = large_values[1]
        largest[1] = largest[0]
        large_values[1] = large_values[0]
        largest[0] = k
        large_values[0] = data[k]
    elif data[k] > large_values[1]:
        largest[2] = largest[1]
        large_values[2] = large_values[1]
        largest[1] = k
    elif data[k] > large_values[2]:
        largest[2] = k

    # find-min for part B
    if data[k] < small_values[0]:
        smallest[2] = smallest[1]
        small_values[2] = small_values[1]
        smallest[1] = smallest[0]
        small_values[1] = small_values[0]
        smallest[0] = k
        small_values[0] = data[k]
    elif data[k] < small_values[1]:
        smallest[2] = smallest[1]
        small_values[2] = small_values[1]
        smallest[1] = k
    elif data[k] < small_values[2]:
        smallest[2] = k


print("smallest:", smallest)


print("Part A:", largest[0] * largest[1] * largest[2])
print("Part B:", smallest[0] * smallest[1] * smallest[2])