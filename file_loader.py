import os

# ✅ Supported file types
SUPPORTED_EXTENSIONS = {
    # Core languages
    ".py", ".java", ".cpp", ".c", ".js", ".ts",

    # Frontend
    ".html", ".css", ".jsx", ".tsx"
}

# ❌ Folders to ignore (important for performance)
IGNORE_DIRS = {
    ".git", "node_modules", "__pycache__", "dist", "build", ".next"
}


def get_code_files(repo_path):
    code_files = []

    for root, dirs, files in os.walk(repo_path):
        # 🚫 Remove unwanted directories from traversal
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        for file in files:
            # Get file extension (case-insensitive)
            ext = os.path.splitext(file)[1].lower()

            if ext in SUPPORTED_EXTENSIONS:
                full_path = os.path.join(root, file)
                code_files.append(full_path)

    return code_files


if __name__ == "__main__":
    # 🔧 CHANGE THIS PATH
    repo_path = "D:/Institute/ML/stock_predictor_fastapi"

    files = get_code_files(repo_path)

    print(f"\n✅ Total code files found: {len(files)}\n")

    # Print first few files
    for f in files[:10]:
        print(f)