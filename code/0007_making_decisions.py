#!/usr/bin/env python3
from pathlib import Path
empty_files = 0

cwd = Path.cwd() / 'logs'
cwd.mkdir(parents=True, exist_ok=True)
cwd = Path.cwd() / 'logs' / 'app.log'
cwd.parent.mkdir(parents=True, exist_ok=True)
cwd.write_text('hello')
cwd = Path.cwd() / 'logs' / 'empty.log'
cwd.write_text('')
cwd = Path.cwd() / 'logs' / 'old'
cwd.mkdir(parents=True, exist_ok=True)

cwd = Path.cwd() / 'logs'
files = cwd.iterdir()
for f in files:
    cwd = Path.cwd() / 'logs' / f.name
    if cwd.is_dir():
        print('- folder: %s' % (f.name))
    elif cwd.is_file() and f.read_text() == '':
        print('* empty file: %s' % (f.name))
        empty_files += 1
    elif cwd.is_file():
        print('- file: %s' % (f.name))

print('%d empty files need cleanup' % (empty_files))
