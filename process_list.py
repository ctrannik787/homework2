def process_list(arr):
    return [x ** 2 if x % 2 == 0 else x ** 3 for x in arr]

def process_list_gen(arr):
    for x in arr:
        yield x ** 2 if x % 2 == 0 else x ** 3
