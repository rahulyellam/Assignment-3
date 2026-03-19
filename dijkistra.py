import csv
import heapq
from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    # Add edge (undirected)
    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))

    # Load graph from CSV file
    def load_from_csv(self, filename):
        try:
            with open(filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    u = row['Origin']
                    v = row['Destination']
                    w = float(row['Distance'])
                    self.add_edge(u, v, w)
            print("CSV file loaded successfully!\n")
        except FileNotFoundError:
            print("Error: CSV file not found!")
            exit()

    # Dijkstra Algorithm
    def dijkstra(self, start):
        if start not in self.graph:
            print("Error: Start city not found in graph!")
            return None, None

        pq = []
        heapq.heappush(pq, (0, start))

        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0

        parent = {node: None for node in self.graph}

        while pq:
            current_dist, current_node = heapq.heappop(pq)

            if current_dist > distances[current_node]:
                continue

            for neighbor, weight in self.graph[current_node]:
                distance = current_dist + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    parent[neighbor] = current_node
                    heapq.heappush(pq, (distance, neighbor))

        return distances, parent

    # Get shortest path
    def get_path(self, parent, target):
        if target not in parent:
            return None

        path = []
        while target is not None:
            path.append(target)
            target = parent[target]

        return path[::-1]


# ---------------- MAIN PROGRAM ----------------
if __name__ == "__main__":
    g = Graph()

    # Load CSV file
    g.load_from_csv("india_roads.csv")

    print("Available Cities:", list(g.graph.keys()))

    # Input start city
    start_city = input("\nEnter start city: ")

    distances, parent = g.dijkstra(start_city)

    if distances is None:
        exit()

    print("\n📍 Shortest distances from", start_city, ":\n")

    for city, dist in distances.items():
        print(f"{start_city} → {city} = {dist:.2f} km")

    # Input destination
    target = input("\nEnter destination city: ")

    path = g.get_path(parent, target)

    if path:
        print("\n✅ Shortest Path:")
        print(" → ".join(path))
        print(f"Total Distance: {distances[target]:.2f} km")
    else:
        print("❌ Path not found!")