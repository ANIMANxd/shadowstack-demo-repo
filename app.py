# import time
# from statistics import mean

# # app.py — A deliberately complex demo script for ShadowStack analysis

# def process_data(items):
#     """O(n²) nested loop — expensive!"""
#     total = 0
#     for i in range(len(items)):
#         for j in range(len(items)):
#             if items[i] > items[j]:
#                 total += items[i] * items[j]
#             elif items[i] == items[j]:
#                 total += items[i]
#     return total


# def query_database():
#     """Simulates a heavy database query."""
#     results = []
#     for i in range(1000):
#         if i % 2 == 0:
#             results.append(i * 2)
#         elif i % 3 == 0:
#             results.append(i * 3)
#         else:
#             results.append(i)
#     return results


# def helper():
#     x = 1
#     while x < 100:
#         x *= 2
#     return x


# if __name__ == "__main__":
#     data = [1, 2, 3, 4, 5]
#     print(process_data(data))
#     print(query_database())
#     print(helper())



# # app.py — Even MORE expensive!

# def process_data(items):
#     """O(n²) nested loop — expensive!"""
#     total = 0
#     for i in range(len(items)):
#         for j in range(len(items)):
#             if items[i] > items[j]:
#                 total += items[i] * items[j]
#             elif items[i] == items[j]:
#                 total += items[i]
#     return total


# def query_database():
#     """Simulates a heavy database query."""
#     results = []
#     for i in range(10000):  # INCREASED from 1000 to 10000
#         if i % 2 == 0:
#             results.append(i * 2)
#         elif i % 3 == 0:
#             results.append(i * 3)
#         else:
#             results.append(i)
#     return results


# def new_expensive_function(matrix):
#     """Triple nested loop — very expensive!"""
#     result = []
#     for row in matrix:
#         for cell in row:
#             for k in range(100):
#                 if cell + k > 50:
#                     result.append(cell * k)
#     return result


# def helper():
#     x = 1
#     while x < 1000:  # INCREASED from 100 to 1000
#         x *= 2
#     return x


# if __name__ == "__main__":
#     data = [1, 2, 3, 4, 5]
#     matrix = [[1, 2], [3, 4], [5, 6]]
#     print(process_data(data))
#     print(query_database())
#     print(new_expensive_function(matrix))
#     print(helper())


#     def stress_test(iterations=5):
#         """Run a simple timing pass over existing functions."""
#         timings = {"process_data": [], "query_database": [], "helper": []}
#         sample_data = list(range(1, 200))
#         sample_matrix = [list(range(10)) for _ in range(20)]

#         for _ in range(iterations):
#             start = time.perf_counter()
#             process_data(sample_data)
#             timings["process_data"].append(time.perf_counter() - start)

#             start = time.perf_counter()
#             query_database()
#             timings["query_database"].append(time.perf_counter() - start)

#             start = time.perf_counter()
#             new_expensive_function(sample_matrix)
#             timings.setdefault("new_expensive_function", []).append(time.perf_counter() - start)

#             start = time.perf_counter()
#             helper()
#             timings["helper"].append(time.perf_counter() - start)

#         return {name: round(mean(values), 6) for name, values in timings.items()}


#     def process_data_fast(items):
#         """Faster alternative to the O(n²) version using frequency counting."""
#         freq = {}
#         total_sum = 0
#         for x in items:
#             freq[x] = freq.get(x, 0) + 1
#             total_sum += x

#         greater_sum = 0
#         seen = 0
#         for x in sorted(freq):
#             count = freq[x]
#             greater_sum += x * count * seen
#             seen += x * count

#         equal_sum = sum(x * c * c for x, c in freq.items())
#         return greater_sum + equal_sum


#     if __name__ == "__main__":
#         report = stress_test(iterations=3)
#         print("Average timings (seconds):", report)
#         print("Fast process_data result:", process_data_fast([1, 2, 3, 4, 5]))