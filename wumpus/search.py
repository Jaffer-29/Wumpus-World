from collections import deque


def neighbours(square, size):
    x, y = square
    result = []
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        nx, ny = x + dx, y + dy
        if 1 <= nx <= size and 1 <= ny <= size:
            result.append((nx, ny))
    return result


def findPath(start, goal, allowed, size):
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor in neighbours(current, size):
            if neighbor in visited: continue
            if neighbor not in allowed and neighbor != goal: continue
            visited.add(neighbor)
            parent[neighbor] = current
            queue.append(neighbor)

    return None
