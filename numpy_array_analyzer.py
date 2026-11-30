import sys
import numpy as np


def analyze_array(n: int, values: list[int]) -> None:
    if not (2 <= n <= 100):
        raise ValueError("n must satisfy 2 <= n <= 100.")
    if len(values) != n:
        raise ValueError(f"Expected {n} integers, got {len(values)}.")

    arr = np.array(values, dtype=np.int64)

    maximum = int(np.max(arr))
    minimum = int(np.min(arr))
    mean = float(np.mean(arr))

 
    odd_index_elements = arr[1::2]

    plus_five = arr + 5

    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
    print(f"Mean: {mean:.2f}")
    print("Elements at indices 1, 3, 5, ...:", " ".join(map(str, odd_index_elements)))
    print("Array + 5:", " ".join(map(str, plus_five)))


def main() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return

    n = int(data[0])
    values = [int(x) for x in data[1 : 1 + n]]
    analyze_array(n, values)


if __name__ == "__main__":
    main()
