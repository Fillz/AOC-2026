lines = open(0).read().splitlines()
program = lines[0]

def calculate_distance(current, target):
  if current == target:
    return 6
  waypoint_to_value = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
  current_value = waypoint_to_value[current]
  target_value = waypoint_to_value[target]
  return (target_value - current_value) % 6

def get_furthest_waypoint(available_waypoints, current_waypoint):
  furthest = None
  furthest_dist = 0
  for w in available_waypoints:
    if calculate_distance(current_waypoint, w) > furthest_dist:
      furthest = w
      furthest_dist = calculate_distance(current_waypoint, w)
  return furthest

waypoint_count = dict()

for w in program:
  waypoint_count[w] = (waypoint_count[w] if waypoint_count.get(w) is not None else 0) + 1

distance = 0
current = "r"
while len(waypoint_count.keys()) > 0:
  best_waypoint = get_furthest_waypoint(waypoint_count.keys(), current)
  best_waypoint_amount = waypoint_count[best_waypoint]
  if best_waypoint_amount > 1:
    distance += calculate_distance(current, best_waypoint) + 6 * (best_waypoint_amount - 1)
  else:
    distance += calculate_distance(current, best_waypoint)
  del waypoint_count[best_waypoint]
  current = best_waypoint

print(distance)