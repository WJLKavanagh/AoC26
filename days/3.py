# make a bool matrix of tree positions.
trees = []
with open("input/3.txt", "r") as f:
    for l in [list(line.strip()) for line in f.readlines()]:
        row = [True if t == "#" else False for t in l]
        trees.append(row)

# part A: sort of axis-aligned bounding boxes, but only squares.
# iirc: the trick is to look for diagonals and search in one direction to avoid double counting.

def check_for_squares_axis_aligned(trees, x, y) -> int:
    """check for squares where x,y is the upper-left corner."""
    count = 0
    # we are going to do this by finding trees on diagonals below us and then checking if the other two corners are trees as well.
    for universal_offset in range(1, len(trees)):
        # stepping down...
        if y + universal_offset >= len(trees):
            break   # we are out of bounds now, BELOW the forrest.
        # if we have a candidate lower-right corner
        if x + universal_offset < len(trees[y]) and trees[x + universal_offset][y+universal_offset]:
            # check the other two corners
            if trees[x][y+universal_offset] and trees[x + universal_offset][y]:
                count += 1

    return count

# now we just do an O(N^2) call on all trees not on the final row of column.
squares_found = 0
for y in range(len(trees)-1):
    for x in range(len(trees[0])-1):
        if trees[x][y]:
            squares_found += check_for_squares_axis_aligned(trees, x, y)

"""given candidate diagonals, find the other two points and add to squares if all are trees"""
def check_with_diags(trees, x1, y1, x2, y2, squares) :

    # standard rotation approach, got to halve results but only when we know they _can_ be halved.
    x3_num = x1 + x2 - (y2 - y1)
    y3_num = y1 + y2 + (x2 - x1)

    x4_num = x1 + x2 + (y2 - y1)
    y4_num = y1 + y2 - (x2 - x1)

    if (
        x3_num % 2 or
        y3_num % 2 or
        x4_num % 2 or
        y4_num % 2
    ):
        return False

    x3 = x3_num // 2    # floor division to get the actual coordinates
    y3 = y3_num // 2
    x4 = x4_num // 2
    y4 = y4_num // 2
    for val in [x1,y1,x2,y2,x3,y3,x4,y4]:
         if val < 0 or val >= len(trees) or val % 1 != 0:
              return False  # out of bounds, so dw about it
    if trees[x3][y3] and trees[x4][y4]:
        squares.add(tuple(sorted([(x1, y1), (x2, y2), (x3, y3), (x4, y4)])))  # Add the square to the set. sorted to ensure uniqueness regardless of order

# Part B: The squares can be rotated?! dang.
# I can't think of a way to keep the 'upper-left' corner identifier, so let's do O(N^2) on diagonals again but add to a set
# need to make sure the set elements are sorted somehow. ordering over tuples?

squares = set()
for y in range(len(trees)):
    for x in range(len(trees[0])):
        if not trees[x][y]: continue    # no tree
        for y2 in range(y, len(trees)):
            for x2 in range(len(trees[0])):
                if not trees[x2][y2]: continue      # no tree
                if x == x2 and y == y2: continue    # same tree
                if y2 == y and x2 < x: continue     # previous tree
                check_with_diags(trees, x, y, x2, y2, squares)

print(len(squares))