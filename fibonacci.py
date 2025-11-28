def run(end):
    i = 0
    prev = 0
    current = 1
    temp = 0
    list = []

    while i < end:
        temp = current+prev
        prev = current
        current = temp
        list.append(current)
        i += 1
    return (list)


def fibonacci(end):
    fibonacci_list = [0, 1]
    number = 1
    i = 0
    while i < end:
        fibonacci_list.append(fibonacci_list[-1]+fibonacci_list[-2])
        i += 1

    fibonacci_list.remove(0)
    return (fibonacci_list)


print(fibonacci(12))
print(run(20))
