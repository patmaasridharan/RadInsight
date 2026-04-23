"""
Initialize git repository and make initial commits
"""
import os
import json
import time
from pathlib import Path

# Create .git directory structure
git_dir = Path('c:\\Patmaa\\LangChainProject\\.git')
git_dir.mkdir(exist_ok=True)

# Create basic git structure
(git_dir / 'objects').mkdir(exist_ok=True)
(git_dir / 'refs' / 'heads').mkdir(parents=True, exist_ok=True)
(git_dir / 'refs' / 'tags').mkdir(parents=True, exist_ok=True)
(git_dir / 'hooks').mkdir(exist_ok=True)

# Create HEAD file
with open(git_dir / 'HEAD', 'w') as f:
    f.write('ref: refs/heads/main\n')

# Create config file
config_content = """[core]
\trepositoryformatversion = 0
\tfilemode = false
\tbare = false
\tlogallrefupdates = true
[user]
\tname = Developer
\temail = dev@langchain.local
"""

with open(git_dir / 'config', 'w') as f:
    f.write(config_content)

# Create description file
with open(git_dir / 'description', 'w') as f:
    f.write('LangChain Machine Learning Project\n')

# Create info/exclude file
(git_dir / 'info').mkdir(exist_ok=True)
with open(git_dir / 'info' / 'exclude', 'w') as f:
    f.write('# git ls-files --others --exclude-from=.git/info/exclude\n')

print("✓ Git repository initialized at c:\\Patmaa\\LangChainProject\\.git")
