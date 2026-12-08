import math
grid = []

with open("input.txt", "r") as f:
    grid = [list(line.rstrip("\n")) for line in f]
    
width = len(grid[0])
height = len(grid)

a = [0, 0]
b = 0   
c = 0
d = 0

squares = 0

print("Width:", width, "Height:", height)

# Part 1 only
def check_regular_squares(r, c):
    global squares
    for ca in range(c + 1, width):
        if grid[r][ca] == "#":
            size = ca - c
            if r + size < height and grid[r+size][c] == "#" and grid[r+size][ca] == "#":
                squares+=1
  
# Extra part 2              
def check_rotated_squares(r, c):
    global squares
    for ca in range(c + 1, width):
        for ra in range(r+1, height - 1):
            if grid[ra][ca] == "#":
                # Rotate the rest of the coordinates
                cd = ca - c # column delta
                rd = ra - r # row detla
                # Check if SE and SW points are '#'
                if ra + cd < height and grid[ra + cd][ca - rd] == "#":
                    # SE coordinate is a '#'!
                    if c - rd >= 0 and grid[r + cd][c - rd] == "#":
                        # SW coordinate is also a '#'!
                        squares+=1


for r in range(height - 1):
    for c in range(width - 1):
        if grid[r][c] == "#":
            check_regular_squares(r, c)
            check_rotated_squares(r, c)
            
            
print("Map contains:", squares, "squares")
            
    