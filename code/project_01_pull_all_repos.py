#!/usr/bin/env python3
from pathlib import Path
import subprocess

find = ['find', '.', '-type', 'd', '-name', '.git']
pull = ['git', 'pull', '--all']

res = subprocess.run(find, capture_output=True, text=True)
repos = (res.stdout.split('\n'))
for i, r in enumerate(repos):
    repos[i] = r.replace('.git', '')

for r in repos:
    l = r[2:]
    cwd = Path.cwd() / l
    print(l)
    pull_res = subprocess.run(pull, capture_output=True, text=True, cwd=cwd, check=False)
    print(pull_res.stdout)
    print('\n\n')
