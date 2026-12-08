import math
import numpy as np
import matplotlib.pyplot as plt
from graphviz import Digraph

def trace(root):
    # builds a set of all nodes and edges in a graph
    nodes, edges = set(), set()

    def build(v):
        if v not in nodes:
            nodes.add(v)
            for child in v._prev:
                edges.add((child, v))
                build(child)

    build(root)
    return nodes, edges

def draw_dot(root):
    dot = Digraph(format='svg', graph_attr={'rankdir': 'LR'})  # LR - left to right
    nodes, edges = trace(root)

    for n in nodes:
        uid = str(id(n))
        # for any value in the graph, create a rectangular ('record') node for it
        dot.node(name=uid, label="{l:s} | {d:.4f} | grad {g:.4f}".format(l=n.label, d=n.data, g=n.grad), shape='record') # new
        if n._op:
            # if this value is a result of some operation, create an op node for it
            dot.node(name=uid + n._op, label=n._op)
            # and connect this node to it
            dot.edge(uid + n._op, uid)

    for n1, n2 in edges:
        # connect n1 to the op node of n2
        dot.edge(str(id(n1)), str(id(n2)) + n2._op)

    return dot


class Value:
    def __init__(self, data, _children=(), _op='', label=''):
        self.data = data
        self.grad = 0.0
        self._backward = lambda: None # new, function that by default does nothing (example, leaf node)
        self._prev = _children
        self._op = _op
        self.label = label
    def __repr__(self):
      return f"Value(data={self.data})"
    def __add__(self, other):
        out = Value(self.data + other.data, (self, other), '+')

        def _backward(): # new
          self.grad += 1.0 * out.grad # Note that we use += because the same node can depend no more than 1 node (multivariate case of chain rule)
          other.grad += 1.0 * out.grad

        out._backward = _backward #new

        out.label = self.label + other.label
        return out
    def __mul__(self, other):
        out = Value(self.data * other.data, (self, other), '*')

        def _backward(): # new
          self.grad += other.data * out.grad
          other.grad += self.data * out.grad

        out._backward = _backward #new

        out.label = self.label + other.label

        return out
    def tanh(self):
        x = self.data
        t = (math.exp(2*x) - 1)/(math.exp(2*x) + 1)
        out = Value(t, (self, ), 'tanh')

        def _backward(): #new
          self.grad += (1 - t**2) * out.grad

        out._backward = _backward #new

        return out  


a = Value(2.0, label="a")
b = Value(-3.0, label="b")
c = Value(10.0, label="c")
e = a * b; e.label = "e"
d = e + c; d.label = "d"
f = Value (-2.0, label='f')
L = d * f; L.label = 'L'

L.grad = 1.0
f.grad = 4.0
d.grad = -2.0
c.grad = -2.0
e.grad = -2.0 
a.grad = -2.0 * -3.0
b.grad = 2.0 * -3.0


#dot = draw_dot(L)

# So taking our previous values and graph
x1 = Value(2.0, label='x1')
x2 = Value(0.0, label='x2')

w1 = Value(-3.0, label='w1')
w2 = Value(1.0, label='w2')

b = Value(6.8813735870195432, label='b') # new

x1w1 = x1*w1
x1w1.label = 'x1*w1'
x2w2 = x2*w2
x2w2.label = 'x2*w2'
x1w1x2w2 = x1w1 + x2w2
x1w1x2w2.label = 'x1*w1 + x2*w2'
n = x1w1x2w2 + b
n.label = 'n'

o = n.tanh()
o.label = 'o'
draw_dot(o)

dot = draw_dot(o)
dot.render('graph', view=True)

