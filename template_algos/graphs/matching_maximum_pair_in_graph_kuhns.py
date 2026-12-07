def max_matching(adj):
    match = {}
    left_match = {}

    def dfs(start):
        stack = [start]
        parent = {}
        seen = set()

        while stack:
            u = stack.pop()

            for v in adj[u]:
                if v in seen:
                    continue

                seen.add(v)
                parent[v] = u

                if v not in match:
                    # Found a free vertex.
                    # Reconstruct the augmenting path.
                    while v is not None:
                        u = parent[v]
                        old_v = left_match.get(u)

                        match[v] = u
                        left_match[u] = v

                        v = old_v

                    return True

                stack.append(match[v])

        return False

    for u in adj:
        dfs(u)

    return len(match)