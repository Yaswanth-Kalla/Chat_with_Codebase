import os
import re


def extract_imports(code):
    pattern = r"import\s+(\w+)|from\s+(\w+)\s+import"
    matches = re.findall(pattern, code)

    imports = []
    for m in matches:
        imports.extend([x for x in m if x])

    return imports


def extract_functions(code):
    pattern = r"def\s+(\w+)\("
    return re.findall(pattern, code)


def build_code_graph(files):
    graph = {}

    for file in files:
        try:
            with open(file, "r", encoding="utf-8", errors="ignore") as f:
                code = f.read()

            imports = extract_imports(code)
            functions = extract_functions(code)

            graph[file] = {
                "imports": imports,
                "functions": functions
            }

        except Exception as e:
            print(f"Error reading {file}: {e}")

    return graph