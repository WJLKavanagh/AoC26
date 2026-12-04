def process_line(line) -> int:
    
    # first, some near pointless optimisation
    qm_count = line.count('?')
    for c in ['r','y','o','v','b','g']:   
        if qm_count + line.count(c) == len(line): return 1   # all ? & 0/1 other colour -> length 1

    # now, check each length of prefix going forward?
    for prefix_length in range(1,len(line)):
        prefix = line[:prefix_length+1]
        prefix_pos = 0
        for char_pos in range(prefix_length, len(line) + 1):
            if '?' in [prefix[prefix_pos], line[char_pos]] or \
                prefix[prefix_pos] == line[char_pos]:
                # if they match (? matches everything either way)
                # BUT if it's from the text, the pattern must be updated -- TRICKY LITTLE BASTARD!
                if prefix[prefix_pos] == '?': 
                    prefix = prefix[:prefix_pos] + line[char_pos] + prefix[prefix_pos+1:] 
                prefix_pos = (prefix_pos + 1) % prefix_length
            else:
                break   # prefix fails
            if char_pos == len(line) - 1:
                return prefix_length

    # no prefix, full length needed
    return len(line)

## input has 4022 lines, all 1-n len strings of [?rbgvoy]
total_count = 0    
full_text = ""
# this solves A
with open("input/4.txt") as f:
    line = f.readline().strip()
    while line:
        # build string for B
        full_text += line
        total_count += process_line(line)
        line = f.readline().strip()
        
print(f"Part one solution: {total_count}")
print(f"Part two solution: {process_line(full_text)}")