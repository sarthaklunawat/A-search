import heapq

# Goal State
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Calculate Manhattan Distance
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            x = (state[i] - 1) // 3
            y = (state[i] - 1) % 3

            distance += abs(i // 3 - x) + abs(i % 3 - y)

    return distance


# Display Puzzle
def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# A* Search Algorithm
def astar(start):

    queue = [(heuristic(start), 0, start, [start])]
    visited = set()

    while queue:

        f, cost, state, path = heapq.heappop(queue)

        if state in visited:
            continue

        visited.add(state)

        # Check Goal State
        if state == GOAL:
            print("Solution Found!")
            print("Total Moves:", cost)
            print("\nSolution Path:")

            for step in path:
                display(step)

            return

        zero = state.index(0)

        # Possible Moves
        for move in [-3, 3, -1, 1]:

            new = zero + move

            if 0 <= new < 9:

                # Prevent Left-Right Wrapping
                if move == -1 and zero % 3 == 0:
                    continue

                if move == 1 and zero % 3 == 2:
                    continue

                temp = list(state)

                temp[zero], temp[new] = temp[new], temp[zero]

                next_state = tuple(temp)

                if next_state not in visited:

                    g = cost + 1
                    h = heuristic(next_state)

                    heapq.heappush(
                        queue,
                        (g + h, g, next_state, path + [next_state])
                    )

    print("No Solution Found!")


# Main Program
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

print("Initial State:")
display(start)

astar(start)
