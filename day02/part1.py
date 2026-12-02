lines = open(0).read().splitlines()
program = "r" + lines[0]

def calculate_distance(current, target):
  if current == target:
    return 6
  waypoint_to_value = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
  current_value = waypoint_to_value[current]
  target_value = waypoint_to_value[target]
  return (target_value - current_value) % 6
  
distance = 0

for i in range(0, len(program) - 1):
  distance += calculate_distance(program[i], program[i + 1])

print(distance)