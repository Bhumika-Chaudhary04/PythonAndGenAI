def display_graph(graph):
    """Display a graph represented with an adjacency list."""
    lines = []

    for person, connections in graph.items():
        lines.append(f"{person} -> {', '.join(connections)}")

    return lines


if __name__ == "__main__":
    graph = {"Alex": ["Riya", "John"], "Riya": ["Alex"]}

    for line in display_graph(graph):
        print(line)
