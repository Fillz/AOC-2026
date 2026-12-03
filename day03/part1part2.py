lines = open(0).read().splitlines()

def get_coord(x, y):
  return lines[y][x]

def get_squares_for_coord(x_start, y_start, include_rotation):
  squares = 0
  for i in range(1, min(len(lines[0]) - x_start, len(lines) - y_start)):
    for j in range(0, i if include_rotation else 1):
      if get_coord(x_start + j, y_start) == "#" and get_coord(x_start + i, y_start + j) == "#" and get_coord(x_start, y_start + i - j) == "#" and get_coord(x_start + i - j, y_start + i) == "#":
        squares += 1
  return squares

squares_part_1 = 0
squares_part_2 = 0
for y in range(0, len(lines) - 1):
  for x in range(0, len(lines[0]) - 1):
    squares_part_1 += get_squares_for_coord(x, y, False)
    squares_part_2 += get_squares_for_coord(x, y, True)

print(squares_part_1)
print(squares_part_2)