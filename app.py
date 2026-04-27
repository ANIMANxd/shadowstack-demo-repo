# app.py — A deliberately complex demo script for ShadowStack analysis

def process_data(items):
    """O(n²) nested loop — expensive!"""
    total = 0
    for i in range(len(items)):
        for j in range(len(items)):
            if items[i] > items[j]:
                total += items[i] * items[j]
            elif items[i] == items[j]:
                total += items[i]
    return total


def query_database():
    """Simulates a heavy database query."""
    results = []
    for i in range(1000):
        if i % 2 == 0:
            results.append(i * 2)
        elif i % 3 == 0:
            results.append(i * 3)
        else:
            results.append(i)
    return results


def helper():
    x = 1
    while x < 100:
        x *= 2
    return x


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print(process_data(data))
    print(query_database())
    print(helper())



# app.py — Even MORE expensive!

def process_data(items):
    """O(n²) nested loop — expensive!"""
    total = 0
    for i in range(len(items)):
        for j in range(len(items)):
            if items[i] > items[j]:
                total += items[i] * items[j]
            elif items[i] == items[j]:
                total += items[i]
    return total


def query_database():
    """Simulates a heavy database query."""
    results = []
    for i in range(10000):  # INCREASED from 1000 to 10000
        if i % 2 == 0:
            results.append(i * 2)
        elif i % 3 == 0:
            results.append(i * 3)
        else:
            results.append(i)
    return results


def new_expensive_function(matrix):
    """Triple nested loop — very expensive!"""
    result = []
    for row in matrix:
        for cell in row:
            for k in range(100):
                if cell + k > 50:
                    result.append(cell * k)
    return result


def helper():
    x = 1
    while x < 1000:  # INCREASED from 100 to 1000
        x *= 2
    return x


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    matrix = [[1, 2], [3, 4], [5, 6]]
    print(process_data(data))
    print(query_database())
    print(new_expensive_function(matrix))
    print(helper())