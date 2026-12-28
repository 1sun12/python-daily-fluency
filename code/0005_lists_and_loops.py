#!/usr/bin/env python3
from pathlib import Path 
cwd = Path.home() / 'logs'
exist = cwd.is_dir()
cwd.parent.mkdir(parents=True, exist_ok=True)
if exist:
    print('folder already exists')
else:
    print('folder did not exist, created it')

print('~ b4 appending files ~')
files = cwd.iterdir()
for f in files:
    print(f.name)

new_files = ['log_a.md', 'log_b.md', 'log_c.md']
for f in new_files:
    cwd = Path.home() / 'logs' / f
    cwd.parent.mkdir(parents=True, exist_ok=True)
    cwd.write_text('[New File by Python]')

new_cwd = Path.home() / 'logs'
print('~ a4 appending files ~')
files = new_cwd.iterdir()
for f in files:
    print(f.name)
