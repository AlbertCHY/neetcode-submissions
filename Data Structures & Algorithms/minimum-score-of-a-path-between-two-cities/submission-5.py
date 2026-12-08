class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:
        neighbor = defaultdict(list)
        visited = set()

        for s, d, w in roads:
            neighbor[s].append((d, w))
            neighbor[d].append((s, w))

        result = float('inf')
        queue = deque([1])
        visited.add(1)

        while queue:
            curr = queue.popleft()
            for nei, w in neighbor[curr]:
                result = min(result, w)
                if nei not in visited:
                    visited.add(nei)
                    queue.append(nei)


        return result


