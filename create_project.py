from pathlib import Path

root_path = Path(__file__).parent

print(f"Root path: {root_path}")

# Folders to create:

folders = [
"app/api",
"app/core",
"app/rag",
"app/services",
"data",
"templates",
"static",
"uploads",
"tests",
]

# files to create:
files = [
"app/main.py",
"ingest_sample_kb.py",
"run.py",
".env",
]

# create the folders
for folder in folders:
    (root_path / folder).mkdir(parents=True, exist_ok=True)
# create the files

for file in files:
    (root_path / file).touch(exist_ok=True)
    
print("Project structure created successfully.")    
    