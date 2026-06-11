class WebGraph:
    def __init__(self):
        self.adjacency = {}

    def add_webpage(self, page):
        if page not in self.adjacency:
            self.adjacency[page] = []

    def add_link(self, source, destination, bidirectional=False):
        self.add_webpage(source)
        self.add_webpage(destination)
        if destination not in self.adjacency[source]:
            self.adjacency[source].append(destination)
        if bidirectional and source not in self.adjacency[destination]:
            self.adjacency[destination].append(source)

    def create_graph(self, links, bidirectional=False):
        for source, destination in links:
            self.add_link(source, destination, bidirectional=bidirectional)

    def bfs(self, start):
        if start not in self.adjacency:
            raise ValueError(
                f"Start webpage '{start}' does not exist in the graph.")

        visited = set()
        queue = [start]
        order = []

        while queue:
            current = queue.pop(0)
            if current not in visited:
                visited.add(current)
                order.append(current)
                for neighbor in self.adjacency.get(current, []):
                    if neighbor not in visited and neighbor not in queue:
                        queue.append(neighbor)

        return order

    def dfs(self, start):
        if start not in self.adjacency:
            raise ValueError(
                f"Start webpage '{start}' does not exist in the graph.")

        visited = set()
        order = []

        def visit(node):
            if node in visited:
                return
            visited.add(node)
            order.append(node)
            for neighbor in self.adjacency.get(node, []):
                visit(neighbor)

        visit(start)
        return order

    def connected_components(self):
        visited = set()
        components = []

        def visit(node, component):
            visited.add(node)
            component.append(node)
            for neighbor in self.adjacency.get(node, []):
                if neighbor not in visited:
                    visit(neighbor, component)

        for node in self.adjacency:
            if node not in visited:
                component = []
                visit(node, component)
                components.append(component)

        return components

    def display_graph(self):
        print("Graph adjacency list:")
        for page, neighbors in self.adjacency.items():
            print(
                f"  {page} -> {', '.join(neighbors) if neighbors else 'No outgoing links'}")

    def display_connected_webpages(self):
        components = self.connected_components()
        print("Connected webpages:")
        for index, component in enumerate(components, start=1):
            print(f"  Component {index}: {', '.join(component)}")


def build_sample_graph():
    graph = WebGraph()
    links = [
        ("home", "about"),
        ("home", "products"),
        ("about", "contact"),
        ("products", "cart"),
        ("blog", "home"),
        ("cart", "checkout"),
        ("faq", "support"),
    ]
    graph.create_graph(links, bidirectional=False)
    return graph


def read_links_from_input():
    graph = WebGraph()
    pages = input(
        "Enter webpage names separated by commas: ").strip().split(",")
    pages = [page.strip() for page in pages if page.strip()]
    for page in pages:
        graph.add_webpage(page)

    try:
        link_count = int(
            input("Enter number of hyperlinks between webpages: ").strip())
    except ValueError:
        print("Invalid number. Using 0 links.")
        link_count = 0

    for i in range(link_count):
        link_input = input(
            f"Link #{i + 1} (format: source destination): ").strip().split()
        if len(link_input) != 2:
            print("Invalid link format. Skipping.")
            continue
        source, destination = link_input
        graph.add_link(source, destination, bidirectional=False)

    return graph


def main():
    print("Website Connectivity Analyzer")
    print("1. Build sample webpage graph")
    print("2. Create custom webpage graph")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "2":
        graph = read_links_from_input()
    else:
        graph = build_sample_graph()

    graph.display_graph()
    print()

    start = input("Enter a starting webpage for BFS/DFS traversal: ").strip()
    if not start:
        print("No starting node entered. Exiting.")
        return

    try:
        bfs_order = graph.bfs(start)
        dfs_order = graph.dfs(start)
        print(f"BFS traversal from '{start}': {', '.join(bfs_order)}")
        print(f"DFS traversal from '{start}': {', '.join(dfs_order)}")
    except ValueError as error:
        print(error)

    print()
    graph.display_connected_webpages()


if __name__ == "__main__":
    main()
