#!/usr/bin/env python3
import shutil
total, used, free = shutil.disk_usage('/')
print('%d GB free' % (free / 1024**3))
