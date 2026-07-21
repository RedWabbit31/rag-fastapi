import os

# Define folders and empty files to create
structure = {
    "app": ["__init__.py", "main.py", "config.py", "rag_engine.py", "models.py"],
    "data": [],
}

top_level_files = [".env", "requirements.txt", "Dockerfile"]

# Create directories and files
for folder, files in structure.items():
    os.makedirs(folder, exist_ok=True)
    for file in files:
        file_path = os.path.join(folder, file)
        open(file_path, "a").close()

for file in top_level_files:
    open(file, "a").close()

print("Project structure created successfully!")