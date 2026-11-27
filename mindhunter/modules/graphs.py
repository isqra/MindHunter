from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["B", "D"]
}


def run():
    value = input().strip()

    print(graph)
    print(graph.get(value, "Такого ключа нет"))



    v1 = input("Первая вершина: ").strip().upper()
    v2 = input("Вторая вершина: ").strip().upper()
    print("Есть ли связь: ", v2 in graph.get(v1, []))

    print(sum(len(neighbors) for neighbors in graph.values()) // 2)

    start = input("Введите начальную вершину: ").strip().upper()
    end = input("Введите конечную вершину: ").strip().upper()

    stack = [[start]]
    visited_dfs = set()
    dfs_path = None

    if start in graph and end in graph:
        while stack:
            path = stack.pop()
            vertex = path[-1]
            if vertex == end:
                dfs_path = path
                break
            if vertex not in visited_dfs:
                visited_dfs.add(vertex)
                for neighbor in graph[vertex]:
                    if neighbor not in path:
                        stack.append(path + [neighbor])

    print("Найденный путь: ", dfs_path)

    queue = deque([[start]])
    visited_bfs = {start}
    bfs_path = None

    if start in graph and end in graph:
        while queue:
            path = queue.popleft()
            vertex = path[-1]
            if vertex == end:
                bfs_path = path
                break
            for neighbor in graph[vertex]:
                if neighbor not in visited_bfs:
                    visited_bfs.add(neighbor)
                    queue.append(path + [neighbor])

    print("Кратчайший путь: ", bfs_path)
