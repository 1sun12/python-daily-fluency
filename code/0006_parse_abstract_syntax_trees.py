#!/usr/bin/env python3

import ast
tree = ast.parse("speed = 5")
print(ast.dump(tree, indent=4))

node = tree.body[0]
print(node)

a = type(node).__name__
b = node.targets[0].id
c = node.value.value
d = node.type_comment

print(a)
print(b)
print(c)
print(d)
