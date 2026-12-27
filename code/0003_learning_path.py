#!/usr/bin/env python3
from pathlib import Path

here = Path.cwd() # the folder we are currently in, from the scripts perspective
items = list(here.iterdir())
len(items)

print('Folder: %s\nItems: %s' % (here, items))
