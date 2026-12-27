import os

cwd = os.getcwd()
home = os.path.expanduser("~")

print(cwd)
print(sorted(os.listdir(home)))

os.chdir(home)
print(os.getcwd())
