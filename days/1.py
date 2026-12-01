with open("input/1.txt", "r") as f:
    lines = f.readlines()

data = {}
for l in lines:
    val = int(l.strip())
    if val not in data:
        data[val] = 1
    else:
        data[val] += 1

# solve part A
largest = [0,0,0]
large_values = [0,0,0]
for k in data.keys():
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





print(largest[0] * largest[1] * largest[2])