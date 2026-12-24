import math
from functools import lru_cache

Five_names = ["Alice", "Bob", "Charlie", "David", "Eve"]
ages = [25, 30, 35, 40, 45]
Map_Names_to_ages = dict(zip(Five_names, ages))

def avg_age():
    total_age = sum(ages)
    average = total_age / len(ages)
    return average

def fibonacci(n):
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_number = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_number)
    return fib_sequence[:n]

@lru_cache(maxsize=None)
def fibonacci_memoized(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = fibonacci_memoized(n - 1)
    next_number = fib_sequence[-1] + fib_sequence[-2]
    fib_sequence.append(next_number)
    return fib_sequence


lru_cache(maxsize=None)