#!/usr/bin/env python3
from pathlib import Path
cwd = Path.cwd() / 'logs' / 'count.txt'
cwd.parent.mkdir(parents=True, exist_ok=True)
cwd.write_text('42\n')
x = int(cwd.read_text().strip())
print('%r' % (x))
print('%d + 1 = %d' % (x, (x + 1)))

# "5" + 5          # TypeError: can only concatenate str (not "int") to str
# int("abc")       # ValueError: invalid literal for int() ...
# [1, 2][5]        # IndexError: list index out of range
# x = "42\n"
# print("x=%r" % x)    # x='42\n', so you can see the newline
# int(x.strip()) + 1   # 43
