from pathlib import Path

DATA_DIR = Path("data")

documents = []

for department_folder in DATA_DIR.iterdir():
    if department_folder .is_dir():
        for file in department_folder.glob("*.md"):
            with open(file,"r",encoding="utf-8") as f:
                content = f.read()

            documents.append(
                {
                    "department" : department_folder.name,
                    "source" : file.name,
                    "content" : content
                }
            )

print(f"Loaded {len(documents)} documents")

for doc in documents:
    print(
        f"{doc['department']}"
        f"{doc['source']}"
        f"{len(doc['content'])} chars"
    )