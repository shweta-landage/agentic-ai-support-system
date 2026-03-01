def log(query, tool):
    with open("logs.txt", "a", encoding="utf-8") as f:
        f.write(f"Query: {query} | Tool selected: {tool}\n")