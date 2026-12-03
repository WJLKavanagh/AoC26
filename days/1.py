# timing framework imports
import timeit   
import random

## Dumb boy first thing in the morning attempt, added DUMB: flags

with open("input/1.txt", "r") as f:
    raw_lines = f.readlines()   # DUMB: processed linearly, why read in at all? process as we go.

def dumb_boy_solution(lines):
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
    small_values = [999,999,999]    # magic numbers, tut tut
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
            large_values[1] = data[k]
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
            small_values[1] = data[k]
        elif data[k] < small_values[2]:
            smallest[2] = k

    return largest, smallest    


# --- Using the libraries that exist rather than recreating them badly ---
from collections import Counter
import math

def counter_solution(lines):        ## or, "what if we did it sensibly"
    counts = Counter(int(line) for line in lines)
    ordered = [k for k,v in counts.most_common()]
    return math.prod(ordered[:3]), math.prod(ordered[-3:])

## --- timing both:

TRIALS = 50
ITERATIONS_PER_TRIAL = 200

schedule = [("Original (Fixed)", dumb_boy_solution)] * TRIALS + [
    ("Counter + Sort", counter_solution)
] * TRIALS
random.shuffle(schedule)    # interleave to prevent any bias from caching or other effects

results = {"Original (Fixed)": [], "Counter + Sort": []}

# warmup
for _ in range(50):
    dumb_boy_solution(raw_lines)
    counter_solution(raw_lines)

for name, func in schedule:
    # NEW THING: timeit disables automatic garbage collection during the timed block
    elapsed = timeit.timeit(lambda: func(raw_lines), number=ITERATIONS_PER_TRIAL)
    results[name].append(elapsed)

# min and median reporting
print(f"{'Implementation':<20} | {'Best (ms)':<12} | {'Median (ms)':<12}")
print("-" * 50)
for name, times in results.items():
    per_call_ms = [(t / ITERATIONS_PER_TRIAL) * 1000 for t in times]
    best = min(per_call_ms)
    median = sorted(per_call_ms)[len(per_call_ms) // 2]
    print(f"{name:<20} | {best:<12.4f} | {median:<12.4f}")