with open("input/2.txt") as f:
    instructions = f.read()

# Here's the plan:
# we make a map of maps (matrix but easy lookup) with distances from colour to colour.
# the sequence is always r-o-y-g-b-v

colours = ["r", "o", "y", "g", "b", "v"] 
color_distances = {}
for i in range(len(colours)):
    color_distances[colours[i]] = {colours[i]: len(colours)}    # each colour is 6 from itself
    for j in range(1, len(colours)):
        pos = (i + j) % len(colours)                        # now the other colours
        color_distances[colours[i]][colours[pos]] = j        
            
# Now we just go over the text adding up numbers.
# This is the part one solution
current_colour = "r"
steps_taken = 0
for inst in instructions:
    steps_taken += color_distances[current_colour][inst]
    current_colour = inst
print("Part one solution:", steps_taken)

# -------- part two solution --------
current_colour = "r"
# let's turn the instructions into a count of each colour
instructions_count = {c: instructions.count(c) for c in colours}
best_instructions = ""  # I'm like 75% sure we just add all reds, then all violets, then all blues, etc.
for colour in [colours[0]] + colours[::-1][:5]:     # Do some nonsense instead of just typing out the list of 6 characters. Could just do [r, v, b,... etc] but that would be dull
    best_instructions += colour * instructions_count[colour]

# then we just do our instructions again, as before.
current_colour = "r"
steps_taken = 0
for inst in best_instructions:
    steps_taken += color_distances[current_colour][inst]
    current_colour = inst
print("Part two solution:", steps_taken)