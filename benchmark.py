import time


# Measure execution time
def measure_time(function, *args):

    start = time.perf_counter()

    function(*args)

    end = time.perf_counter()

    return (end - start) * 1000


# Linear Search
def linear_search(query, documents):

    results = []

    for document in documents:
        if query.lower() in document["content"].lower():
            results.append(document["filename"])

    return results


# Binary Search
def binary_search(query, vocabulary):

    left = 0
    right = len(vocabulary) - 1

    while left <= right:

        mid = (left + right) // 2

        if vocabulary[mid] == query:
            return True

        elif vocabulary[mid] < query:
            left = mid + 1

        else:
            right = mid - 1

    return False


# Inverted Index Search
def inverted_search(query, index):

    return index.get(query.lower(), [])


# Compare algorithms
def run_benchmark(query, documents, index):

    vocabulary = sorted(index.keys())

    linear_time = measure_time(
        linear_search, query, documents
    )

    binary_time = measure_time(
        binary_search, query.lower(), vocabulary
    )

    inverted_time = measure_time(
        inverted_search, query, index
    )

    return {
        "Linear Search": linear_time,
        "Binary Search": binary_time,
        "Inverted Index": inverted_time
    }