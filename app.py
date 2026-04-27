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