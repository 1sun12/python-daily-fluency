import os

cwd = os.getcwd()
print(cwd)
home = os.path.expanduser("~")
print(home)
os.listdir(home)
sorted(os.listdir(home))
os.chdir("/tmp")
print(os.getcwd())
