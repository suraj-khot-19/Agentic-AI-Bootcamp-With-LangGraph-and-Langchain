def square(n):
    for i in range(n):
        yield i**2
    

for i in square(4):
    print(i)