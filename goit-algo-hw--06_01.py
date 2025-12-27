import networkx as nx
import matplotlib.pyplot as plt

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

print("Кількість станцій (вузлів):", G.number_of_nodes())
print("Кількість з’єднань (ребер):", G.number_of_edges())
print("\nСтупінь вершин (кількість з’єднань):")

for node, degree in G.degree():
    print(f"{node}: {degree}")

plt.figure(figsize=(18, 14))
pos = nx.spring_layout(G, seed=42)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=900,
    node_color="lightblue",
    font_size=7,
    edge_color="gray"
)

plt.title("Мережа метро Києва (повна модель)")
plt.show()
