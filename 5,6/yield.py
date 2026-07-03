def numbers():
    yield 1#return one value at a time
    yield 2
    yield 3
for i in numbers():
    print(i)