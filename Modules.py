class Graph:
    def __init__(self, E=None, V=None):
        if E == None:
            self.E = set()
        else:
            self.E = E
        if V == None:
            self.V = set()
        else:
            self.V = V

    def addVertice(self, v):
        self.V.add(v)

    def addEdge(self, e):
        self.E.add(frozenset(e))

    def removeEdge(self, e):
        self.E.discard(frozenset(e))

    def adj_list(self):
        Ve = list(self.V)
        Ed = self.E
        size = len(Ve)
        adj_dct = {}
        for i in range(size):
            adj_set = set()
            for j in range(size):
                if frozenset((Ve[i], Ve[j])) in Ed:
                    adj_set.add(Ve[j])
            adj_dct[Ve[i]] = adj_set
        return adj_dct

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, element):
        self.stack.append(element)

    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.stack[-1]

    def isEmpty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, element):
        self.queue.append(element)

    def dequeue(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue.pop(0)

    def peek(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue[0]

    def isEmpty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)
