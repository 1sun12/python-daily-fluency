import os

cwd = os.getcwd()
home = os.path.expanduser("~")

print(sorted(os.listdir(cwd)))
