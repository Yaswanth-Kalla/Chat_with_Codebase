def expand_context(results, graph, max_expansion=3):
    """
    Expand context using graph relationships
    """
    expanded_chunks = []
    visited_files = set()

    # Step 1: Add original chunks
    for r in results:
        expanded_chunks.append(r["chunk"])
        visited_files.add(r["file"])

    # Step 2: Expand using imports
    count = 0

    for file in visited_files.copy():
        if file in graph and count < max_expansion:
            imports = graph[file]["imports"]

            for imp in imports:
                for f in graph:
                    if imp in f and f not in visited_files:
                        visited_files.add(f)
                        count += 1
                        break

    return expanded_chunks, list(visited_files)