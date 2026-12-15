from pathlib import Path

ROOT= Path.cwd() # Get the current working directory
print(f"Current working directory: {ROOT}")
# Define the project structure
DIRECTORIES =[
    ".vscode",
    "app",
    "app/agents",
    "app/services",
    "app/static",
    "app/templates",
    "data",
    "docs",
    "rails", 
]

FILES =[
    ".env",
    "app/agent/workflow.py",
    "app/config.py",
    "app/db.py",
    "app/main.py",
    "app/services/aws_client.py",
    "app/services/facts.py",
    "app/services/guardrail.py",
    "app/services/llm.py",
    "app/services/memory.py",
    "app/static/app.js",
    "app/static/style.css",
    "app/templates/index.html",
    "app/__init__.py",
    "data/orders.json",
    "data/policies.json",
    "rails/config.yml",
    "rails/rails.co",

]

def main():
    created_dirs=0
    created_files=0
    exiting_files=0

    for relative_dir in DIRECTORIES:
        folder=ROOT/relative_dir
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created_dirs+=1
            print(f"Created directory: {folder}")


    for relative_file in FILES:
        file_path=ROOT/relative_file
        file_path.parent.mkdir(parents=True, exist_ok=True)  # Ensure parent directories exist

        if file_path.exists():
            exiting_files+=1
            continue

        file_path.touch()  # Create the file
        created_files+=1



    print("\nProject structured created in the Current folder.")
    print(f"Root:{ROOT.resolve()}")
    print(f"New Folders: {created_dirs}")
    print(f"New empty_files: {created_files}")
    print(f"Existing files: {exiting_files}")
    print("\nNo extra enterprices multi agent folder was created")
    print("If .env was newly created add your credentials manually.")

if __name__ == "__main__":

    main()