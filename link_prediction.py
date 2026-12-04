# Link Prediction using Jaccard and Katz scores
# DSA: Graphs, adjacency lists, sets, dictionaries

def read_graph(filename):
    graph = {}

    with open(filename, "r") as file:
        for line in file:
            data = line.split()

            if len(data) < 2:
                continue

            u = int(data[0])
            v = int(data[1])

            # Create adjacency lists
            if u not in graph:
                graph[u] = set()
            if v not in graph:
                graph[v] = set()

            # Undirected graph; ignore edge weight
            graph[u].add(v)
            graph[v].add(u)

    return graph


def jaccard_score(graph, u, v):
    neighbors_u = graph[u]
    neighbors_v = graph[v]

    common = len(neighbors_u & neighbors_v)
    total = len(neighbors_u | neighbors_v)

    if total == 0:
        return 0

    return common / total


def katz_scores(graph, beta=0.1, max_length=6):
    nodes = list(graph.keys())
    scores = {}

    for source in nodes:
        # Number of walks from source to each node
        paths = {node: 0 for node in nodes}
        paths[source] = 1

        for length in range(1, max_length + 1):
            next_paths = {node: 0 for node in nodes}

            for current in nodes:
                count = paths[current]

                if count == 0:
                    continue

                for neighbor in graph[current]:
                    next_paths[neighbor] += count

            paths = next_paths

            # Add Katz contributions for lengths 2 through 6
            if length >= 2:
                for target in nodes:
                    if target == source:
                        continue

                    if target not in graph[source]:
                        pair = (min(source, target), max(source, target))
                        scores[pair] = scores.get(pair, 0) + (
                            beta ** length
                        ) * paths[target]

    return scores


def main():
    filename = "contact-high-school-proj-graph.txt"
    K = int(input("Enter K value: "))

    graph = read_graph(filename)
    nodes = sorted(graph.keys())

    # Calculate Jaccard scores for missing edges
    jaccard = []

    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            u = nodes[i]
            v = nodes[j]

            if v not in graph[u]:
                score = jaccard_score(graph, u, v)
                jaccard.append((score, u, v))

    jaccard.sort(reverse=True)

    with open("Jaccard.txt", "w") as file:
        for score, u, v in jaccard[:K]:
            file.write(f"{u} {v} {score:.6f}\n")

    # Calculate Katz scores
    katz = katz_scores(graph)
    top_katz = sorted(
        [(score, u, v) for (u, v), score in katz.items()],
        reverse=True
    )

    with open("Katz.txt", "w") as file:
        for score, u, v in top_katz[:K]:
            file.write(f"{u} {v} {score:.6f}\n")

    print("Top", K, "Jaccard predictions saved to Jaccard.txt")
    print("Top", K, "Katz predictions saved to Katz.txt")


if __name__ == "__main__":
    main()