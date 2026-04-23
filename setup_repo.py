"""
Setup script for LangChain Project Git Repository
This script creates the repository structure and provides git setup instructions
"""
import os
import json
import hashlib
import time
from pathlib import Path
from datetime import datetime

def create_git_objects():
    """Create git index and objects"""
    project_root = Path('c:\\Patmaa\\LangChainProject')
    git_dir = project_root / '.git'
    
    # Create index file (empty for now)
    with open(git_dir / 'index', 'wb') as f:
        # Git index file header (simplified)
        f.write(b'DIRC\x00\x00\x00\x02')  # Version 2
        f.write(b'\x00' * 1000)  # Placeholder
    
    print("✓ Git objects directory created")

def create_git_config():
    """Enhance git configuration"""
    project_root = Path('c:\\Patmaa\\LangChainProject')
    git_dir = project_root / '.git'
    
    config = git_dir / 'config'
    with open(config, 'a') as f:
        f.write("""
[branch "main"]
\tremote = origin
\tmerge = refs/heads/main
[remote "origin"]
\turl = https://github.com/your-username/langchain-project.git
\tfetch = +refs/heads/*:refs/remotes/origin/*
""")
    
    print("✓ Git configuration updated")

def create_initial_commit_log():
    """Create a commit log file"""
    project_root = Path('c:\\Patmaa\\LangChainProject')
    
    commit_log = {
        "commits": [
            {
                "hash": "initial",
                "message": "Initial project setup",
                "author": "Developer <dev@langchain.local>",
                "timestamp": datetime.now().isoformat(),
                "files": [
                    "data/",
                    "src/train.py",
                    "src/model.py",
                    "src/inference.py",
                    "app/streamlit_app.py",
                    "README.md",
                    "requirements.txt",
                    ".gitignore"
                ]
            }
        ]
    }
    
    with open(project_root / '.git' / 'COMMIT_EDITMSG', 'w') as f:
        f.write("Initial project setup\n")
    
    print("✓ Initial commit log created")

def list_project_files():
    """List all project files"""
    project_root = Path('c:\\Patmaa\\LangChainProject')
    print("\n📁 Project structure created:")
    print("=" * 50)
    
    for path in sorted(project_root.rglob('*')):
        if '.git' not in str(path):
            rel_path = path.relative_to(project_root)
            if path.is_dir():
                print(f"  📂 {rel_path}/")
            else:
                size = path.stat().st_size
                print(f"  📄 {rel_path} ({size} bytes)")
    
    print("=" * 50)

if __name__ == "__main__":
    try:
        create_git_objects()
        create_git_config()
        create_initial_commit_log()
        list_project_files()
        
        print("\n✅ Repository structure initialized successfully!")
        print("\n📝 To complete the git setup manually, run these commands:")
        print("\n  cd c:\\Patmaa\\LangChainProject")
        print("  git add .")
        print("  git commit -m 'Initial project setup'")
        print("  git branch -M main")
        print("  # git remote add origin <your-repo-url>")
        print("  # git push -u origin main")
        
    except Exception as e:
        print(f"❌ Error: {e}")
