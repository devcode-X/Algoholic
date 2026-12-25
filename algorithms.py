"""Step-by-step binary search and breadth-first paths with no dependencies."""
from collections import deque


def binary_steps(values, target):
    """Yield (left, mid, right, comparison) on a sorted sequence, inclusive bounds."""
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        comparison = (values[mid] > target) - (values[mid] < target)
        yield left, mid, right, comparison
        if comparison == 0:
            break
        if comparison < 0:
            left = mid + 1
        else:
            right = mid - 1


def shortest_path(graph, start, goal):
    """Return one shortest path in an unweighted graph, or [] if unreachable."""
    parent = {start: start}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        if current == goal:
            path = [goal]
            while path[-1] != start:
                path.append(parent[path[-1]])
            return path[::-1]
        for node in graph.get(current, ()):
            if node not in parent:
                parent[node] = current
                queue.append(node)
    return []


if __name__ == "__main__":
    assert list(binary_steps([], 2)) == []
    assert list(binary_steps([1, 4, 7], 5))[-1][-1] != 0
    assert shortest_path({1: [2], 2: [1, 3]}, 1, 3) == [1, 2, 3]
    assert shortest_path({1: [2], 2: [1]}, 1, 3) == []
    assert shortest_path({}, 1, 1) == [1]
    for step in binary_steps(range(16), 12):
        print("left, mid, right, comparison", step)
