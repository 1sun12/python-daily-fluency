#!/usr/bin/env python3
from pathlib import Path
logs = Path.home() / 'logs' / 'log.md'
logs.parent.mkdir(parents=True, exist_ok=True)
logs.write_text('created by Python')
i = logs.read_text()
print('file: %s | %s | %s | %s' % (logs.name, logs.stem, logs.suffix, logs.parent))
print(i)
