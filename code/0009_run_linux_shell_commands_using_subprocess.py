#!/usr/bin/env python3
from pathlib import Path 
import subprocess

ls_l = ['ls', '-l']
grep = ['grep', 'subproc', '-rni', '.']

res = subprocess.run(grep, capture_output=True, text=True)

# print('%r' % (res))
print(res.stdout)
print(res.returncode)
print(res.stderr)

# import subprocess
#
# subprocess.run(["ls", "-l", "/tmp"])      # prints straight to your screen
#
# result = subprocess.run(["uname", "-r"], capture_output=True, text=True)
# print("%r" % result.stdout)               # your kernel version, with \n on the end
# print(result.stdout.strip())              # the same, cleaned up
# result.returncode                         # 0
#
# bad = subprocess.run(["ls", "/nope"], capture_output=True, text=True)
# bad.returncode                            # 2
# bad.stderr                                # the error message
