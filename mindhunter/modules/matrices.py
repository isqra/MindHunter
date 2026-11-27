vertices = {}
edges = []
arcs = []
graph_type = "Неориентированный"


def run():
    def is_directed():
        return graph_type == "Ориентированный"

    def current_connections():
        return arcs if is_directed() else edges

    def get_adjacency_matrix():
        nodes = sorted(vertices)
        index = {v: i for i, v in enumerate(nodes)}
        matrix = [[0] * len(nodes) for _ in nodes]

        for a, b in current_connections():
            i, j = index[a], index[b]
            matrix[i][j] = 1

            if not is_directed():
                matrix[j][i] = 1

        return nodes, matrix

    def print_adjacency_matrix():
        nodes, matrix = get_adjacency_matrix()

        print("\nМатрица смежности:")

        print("   ", end="")
        for v in nodes:
            print(f"{v:4}", end="")
        print()

        for i, row in enumerate(matrix):
            print(f"{nodes[i]:3}", end="")
            for value in row:
                print(f"{value:4}", end="")
            print()

    def calculate_degrees():
        nodes, matrix = get_adjacency_matrix()

        print("\nСтепени вершин:")

        for i, v in enumerate(nodes):
            if is_directed():
                out_degree = sum(matrix[i])
                in_degree = sum(matrix[j][i] for j in range(len(nodes)))

                print(
                    f"Вершина {v}: "
                    f"полустепень захода = {in_degree}, "
                    f"полустепень исхода = {out_degree}"
                )
            else:
                degree = sum(matrix[i])
                print(f"Вершина {v}: степень = {degree}")

    def check_symmetry():
        nodes, matrix = get_adjacency_matrix()

        n = len(nodes)
        symmetric = True

        for i in range(n):
            for j in range(n):
                if matrix[i][j] != matrix[j][i]:
                    symmetric = False
                    break

        print("\nПроверка симметричности:")
        if symmetric:
            print("Матрица симметрична.")
        else:
            print("Матрица несимметрична.")

        return symmetric

    def check_graph_type():
        symmetric = check_symmetry()

        print("\nВывод:")

        if not is_directed():
            print("Граф является неориентированным.")
        else:
            print("Граф является ориентированным.")

        if symmetric:
            print("Матрица смежности симметрична.")
        else:
            print("Матрица смежности несимметрична.")

    def analyze_graph():
        print_adjacency_matrix()
        calculate_degrees()
        check_graph_type()
