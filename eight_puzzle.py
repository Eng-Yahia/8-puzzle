from collections import deque
import time
import heapq
import math

# Goal state
GOAL_STATE = (0,1,2,3,4,5,6,7,8)

# Example initial state
initial_state = (1,2,5,
                 3,4,0,
                 6,7,8)

# =========================
# PRINT FUNCTIONS
# =========================

def print_pretty(state):
    for i in range(0, 9, 3):
        print("| " + " | ".join(str(x) for x in state[i:i+3]) + " |")

def print_trace(initial_state, path):
    print("\nTRACE OF STATES")
    print("="*40)

    current_state = initial_state
    print("Step 0: Start")
    print_pretty(current_state)
    print("-"*40)

    step = 1

    for move in path:
        zero_index = current_state.index(0)
        row, col = zero_index // 3, zero_index % 3

        moves = {
            "Up": (row - 1, col),
            "Down": (row + 1, col),
            "Left": (row, col - 1),
            "Right": (row, col + 1)
        }

        r, c = moves[move]
        new_index = r * 3 + c

        state_list = list(current_state)
        state_list[zero_index], state_list[new_index] = state_list[new_index], state_list[zero_index]
        current_state = tuple(state_list)

        print(f"Step {step}: {move}")
        print_pretty(current_state)
        print("-"*40)

        step += 1

# =========================
# CORE FUNCTIONS
# =========================

def find_zero(state):
    return state.index(0)

def get_neighbors(state):
    neighbors = []
    zero_index = find_zero(state)

    row = zero_index // 3
    col = zero_index % 3

    moves = {
        "Up": (row - 1, col),
        "Down": (row + 1, col),
        "Left": (row, col - 1),
        "Right": (row, col + 1)
    }

    for move, (r, c) in moves.items():
        if 0 <= r < 3 and 0 <= c < 3:
            new_index = r * 3 + c

            new_state = list(state)
            new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]

            neighbors.append((tuple(new_state), move))

    return neighbors

# =========================
# BFS
# =========================
def bfs(initial_state):
    start_time = time.time()

    frontier = deque()
    frontier.append((initial_state, []))

    explored = set()
    nodes_expanded = 0

    while frontier:
        state, path = frontier.popleft()

        if state in explored:
            continue

        explored.add(state)
        nodes_expanded += 1

        if state == GOAL_STATE:
            return {
                "path": path,
                "cost": len(path),
                "nodes_expanded": nodes_expanded,
                "depth": len(path),
                "time": time.time() - start_time
            }

        for neighbor, move in get_neighbors(state):
            if neighbor not in explored:
                frontier.append((neighbor, path + [move]))

    return None

# =========================
# DFS
# =========================
def dfs(initial_state, max_depth=50):
    start_time = time.time()

    frontier = []
    frontier.append((initial_state, [], 0))

    explored = set()
    nodes_expanded = 0

    while frontier:
        state, path, depth = frontier.pop()

        if state in explored:
            continue

        explored.add(state)
        nodes_expanded += 1

        if state == GOAL_STATE:
            return {
                "path": path,
                "cost": len(path),
                "nodes_expanded": nodes_expanded,
                "depth": depth,
                "time": time.time() - start_time
            }

        if depth < max_depth:
            for neighbor, move in get_neighbors(state):
                if neighbor not in explored:
                    frontier.append((neighbor, path + [move], depth + 1))

    return None

# =========================
# HEURISTICS
# =========================

def manhattan(state):
    distance = 0
    for i in range(9):
        value = state[i]
        if value != 0:
            goal_index = GOAL_STATE.index(value)

            x1, y1 = i // 3, i % 3
            x2, y2 = goal_index // 3, goal_index % 3

            distance += abs(x1 - x2) + abs(y1 - y2)

    return distance

def euclidean(state):
    distance = 0
    for i in range(9):
        value = state[i]
        if value != 0:
            goal_index = GOAL_STATE.index(value)

            x1, y1 = i // 3, i % 3
            x2, y2 = goal_index // 3, goal_index % 3

            distance += math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

    return distance

# =========================
# A*
# =========================
def astar(initial_state, heuristic):
    start_time = time.time()

    frontier = []
    heapq.heappush(frontier, (0, initial_state, [], 0))

    explored = set()
    nodes_expanded = 0

    while frontier:
        f, state, path, g = heapq.heappop(frontier)

        if state in explored:
            continue

        explored.add(state)
        nodes_expanded += 1

        if state == GOAL_STATE:
            return {
                "path": path,
                "cost": g,
                "nodes_expanded": nodes_expanded,
                "depth": g,
                "time": time.time() - start_time
            }

        for neighbor, move in get_neighbors(state):
            if neighbor not in explored:
                new_g = g + 1
                h = heuristic(neighbor)
                new_f = new_g + h

                heapq.heappush(frontier, (new_f, neighbor, path + [move], new_g))

    return None

# =========================
# MAIN
# =========================
while True:
    print("\n==============================")
    print("8-PUZZLE SOLVER")
    print("==============================")

    print("\nInitial State:")
    print_pretty(initial_state)

    print("\nChoose Algorithm:")
    print("1. BFS")
    print("2. DFS")
    print("3. A* Manhattan")
    print("4. A* Euclidean")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == "5":
        print("Exiting program...")
        break

    result = None

    if choice == "1":
        print("\nRunning BFS...\n")
        result = bfs(initial_state)

    elif choice == "2":
        print("\nRunning DFS...\n")
        result = dfs(initial_state)

    elif choice == "3":
        print("\nRunning A* Manhattan...\n")
        result = astar(initial_state, manhattan)

    elif choice == "4":
        print("\nRunning A* Euclidean...\n")
        result = astar(initial_state, euclidean)

    else:
        print("Invalid choice! Try again.")
        continue

    if result:
        print("\n=== RESULT ===")
        print("Path:", result["path"])
        print("Cost:", result["cost"])
        print("Nodes Expanded:", result["nodes_expanded"])
        print("Depth:", result["depth"])
        print("Time:", result["time"])

        print_trace(initial_state, result["path"])

    # Ask user if they want to run again
    again = input("\nDo you want to try another algorithm? (y/n): ").lower()
    if again != 'y':
        print("Goodbye 👋")
        break