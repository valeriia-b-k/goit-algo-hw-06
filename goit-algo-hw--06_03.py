import networkx as nx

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
        G.add_edge(stations[i], stations[i + 1], weight=1)

connect_line(red_line)
connect_line(blue_line)
connect_line(green_line)

transfer_edges = [
    ("Театральна", "Золоті ворота"),
    ("Хрещатик", "Майдан Незалежності"),
    ("Площа Українських Героїв", "Палац спорту")
]
for u, v in transfer_edges:
    G.add_edge(u, v, weight=2)


def all_pairs_dijkstra(graph):
    """
    Повертає словник:
    distances[start][target] = найменша вага (вартість)
    paths[start][target] = шлях (список станцій)
    """
    distances = {}
    paths = {}

    for start in graph.nodes():
        dist, path = nx.single_source_dijkstra(graph, source=start, weight="weight")
        distances[start] = dist
        paths[start] = path

    return distances, paths


def main():
    distances, paths = all_pairs_dijkstra(G)

    examples = [
        ("Академмістечко", "Теремки"),
        ("Сирець", "Лісова"),
        ("Мінська", "Лук'янівська")
    ]

    for s, t in examples:
        print("\n" + "=" * 60)
        print(f"Найкоротший шлях (Дейкстра) {s} -> {t}")
        print("Відстань:", distances[s][t])
        print("Шлях:", " -> ".join(paths[s][t]))

    print("\n" + "=" * 60)
    print("Готово: найкоротші шляхи пораховано для всіх стартових вершин.")
    print("Кількість вершин:", G.number_of_nodes())


if __name__ == "__main__":
    main()
