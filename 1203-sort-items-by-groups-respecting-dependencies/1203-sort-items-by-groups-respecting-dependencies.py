
from typing import List
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Give every ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = defaultdict(set)
        item_graph = defaultdict(set)

        group_indegree = [0] * m
        item_indegree = [0] * n

        # Build both graphs
        for i in range(n):
            for prev in beforeItems[i]:
                if group[i] == group[prev]:
                    if i not in item_graph[prev]:
                        item_graph[prev].add(i)
                        item_indegree[i] += 1
                else:
                    if group[i] not in group_graph[group[prev]]:
                        group_graph[group[prev]].add(group[i])
                        group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, size):
            q = deque(i for i in range(size) if indegree[i] == 0)
            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == size else []

        # Sort groups and items separately
        group_order = topo_sort(group_graph, group_indegree, m)
        if not group_order:
            return []

        item_order = topo_sort(item_graph, item_indegree, n)
        if not item_order:
            return []

        # Collect items according to their group
        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        ans = []

        for g in group_order:
            ans.extend(grouped_items[g])

        return ans
