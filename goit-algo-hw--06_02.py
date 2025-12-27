import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

G = nx.Graph()

red_line = [
    "Академмістечко", "Житомирська", "Святошин", "Нивки",
    "Берестейська", "Шулявська", "Політехнічний інститут",
    "Вокзальна", "Університет", "Театральна",
    "Хрещатик", "Арсенальна", "Дніпро",
    "Гідропарк", "Лівобережна", "Дарниця",
    "Чернігівська", "Лісова"
]

blue_line = [
    "Героїв Дніпра", "Мінська", "Оболонь", "Почайна",
    "Тараса Шевченка", "Контрактова площа",
    "Поштова площа", "Майдан Незалежності",
    "Площа Українських Героїв", "Олімпійська",
    "Палац Україна", "Либідська", "Деміївська",
    "Голосіївська", "Васильківська",
    "Виставковий центр", "Іподром", "Теремки"
]

green_line = [
    "Сирець", "Дорогожичі", "Лук'янівська",
    "Золоті ворота", "Палац спорту",
    "Кловська", "Печерська", "Дружби народів",
    "Видубичі", "Славутич", "Осокорки",
    "Позняки", "Харківська", "Вирлиця",
    "Бориспільська", "Червоний хутір"
]

G.add_nodes_from(red_line + blue_line + green_line)

def connect_line(stations):
    for i in range(len(stations) - 1):
        G.add_edge(stations[i], stations[i + 1])

connect_line(red_line)
connect_line(blue_line)
connect_line(green_line)

transfer_edges = [
    ("Театральна", "Золоті ворота"),
    ("Хрещатик", "Майдан Незалежності"),
    ("Площа Українських Героїв", "Палац спорту")
]
G.add_edges_from(transfer_edges)


# DFS / BFS 

def dfs_iterative(graph, start_vertex):
    visited = set()
    stack = [start_vertex]
    order = []

    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            stack.extend(reversed(sorted(graph[vertex])))
    return order


def bfs_iterative(graph, start_vertex):
    visited = set()
    queue = deque([start_vertex])
    order = []

    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            for n in sorted(graph[vertex]):
                if n not in visited:
                    queue.append(n)
    return order


def main():
    graph_dict = nx.to_dict_of_lists(G)

    start = "Майдан Незалежності"

    dfs_order = dfs_iterative(graph_dict, start)
    bfs_order = bfs_iterative(graph_dict, start)

    print("Кількість станцій (вузлів):", G.number_of_nodes())
    print("Кількість з’єднань (ребер):", G.number_of_edges())
    print(f"\nПочаткова станція обходу: {start}\n")

    print("DFS (порядок відвідування, перші 20):")
    print(" -> ".join(dfs_order[:20]))

    print("\nBFS (порядок відвідування, перші 20):")
    print(" -> ".join(bfs_order[:20]))

    print("\nПояснення:")
    print("DFS йде глибше по одному напрямку, а BFS проходить граф рівнями (спочатку ближні станції).")

    plt.figure(figsize=(18, 14))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=900, font_size=7)
    plt.title("Мережа метро Києва — DFS vs BFS (обхід)")
    plt.show()


if __name__ == "__main__":
    main()
