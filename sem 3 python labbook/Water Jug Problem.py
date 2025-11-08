# Water Jug Problem
# Jug capacities: jug1=4 liters, jug2=3 liters, target=2 liters

from collections import deque

def water_jug_solver(jug1, jug2, target):
    visited = set()
    queue = deque([(0, 0)])  # (jug1, jug2)

    while queue:
        a, b = queue.popleft()
        if (a, b) in visited:
            continue
        visited.add((a, b))

        print(f"Jug1: {a}, Jug2: {b}")

        if a == target or b == target:
            print("Reached the target!")
            return True

        # Possible moves
        queue.extend([
            (jug1, b),  # Fill jug1
            (a, jug2),  # Fill jug2
            (0, b),     # Empty jug1
            (a, 0),     # Empty jug2
            (a - min(a, jug2 - b), b + min(a, jug2 - b)),  # Pour jug1 -> jug2
            (a + min(b, jug1 - a), b - min(b, jug1 - a))   # Pour jug2 -> jug1
        ])
    return False

water_jug_solver(4, 3, 2)
