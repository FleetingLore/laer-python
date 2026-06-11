#格

def graph(l):
    return [[(0, 0, 0, 0) for _ in range(l)] for _ in range(l)]

def new(*args):
    if len(args) == 1:
        return [(0, 0, 0, 0) for _ in range(args[0])]
    else:
        return [new(*args[1:]) for _ in range(args[0])]