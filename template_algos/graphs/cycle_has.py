
## DIRECTED
def has_cycle(graph):
    N = len(graph)
    indegree = [0] * N

    for u in range(N):
        for v in graph[u]:
            indegree[v] += 1

    queue = deque(u for u in range(N) if indegree[u] == 0)
    count = 0

    while queue:
        u = queue.popleft()
        count += 1

        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    return count != N

## DIRECTED
def has_cycle(graph):
    N = len(graph)
    state = [0] * N

    # 0 = unvisited
    # 1 = currently visiting
    # 2 = finished

    for i in range(N):
        if state[i] != 0:
            continue

        stack = [(i, False)]

        while stack:
            u, exiting = stack.pop()

            if exiting:
                state[u] = 2
                continue

            if state[u] == 1:
                return True

            if state[u] == 2:
                continue

            state[u] = 1
            stack.append((u, True))

            for v in graph[u]:
                if state[v] == 1:
                    return True
                if state[v] == 0:
                    stack.append((v, False))

    return False


### undirected

def has_cycle(graph):
    N = len(graph)
    visited = [False] * N

    for i in range(N):
        if visited[i]:
            continue

        stack = [(i, -1)]
        visited[i] = True

        while stack:
            u, parent = stack.pop()

            for v in graph[u]:
                if v == parent:
                    continue

                if visited[v]:
                    return True

                visited[v] = True
                stack.append((v, u))

    return False


### undirected

from collections import deque

def has_cycle(graph):
    N = len(graph)
    degree = [len(g) for g in graph]

    queue = deque(i for i in range(N) if degree[i] <= 1)
    count = 0

    while queue:
        u = queue.popleft()
        count += 1

        for v in graph[u]:
            degree[v] -= 1

            if degree[v] == 1:
                queue.append(v)

    return count != N