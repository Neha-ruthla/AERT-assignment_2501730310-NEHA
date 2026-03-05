

# -------------------------------
# Part A: Stack ADT
# -------------------------------

class StackADT:
    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        if len(self.data) == 0:
            return None
        return self.data.pop()

    def peek(self):
        if len(self.data) == 0:
            return None
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0

    def size(self):
        return len(self.data)


# -------------------------------
# Part B: Factorial (Recursive)
# -------------------------------

def factorial(n):
    if n < 0:
        return "Invalid Input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# -------------------------------
# Fibonacci (Naive)
# -------------------------------

naive_count = 0

def fib_naive(n):
    global naive_count
    naive_count += 1

    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


# -------------------------------
# Fibonacci (Memoized)
# -------------------------------

memo_count = 0

def fib_memo(n, memo):
    global memo_count
    memo_count += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)

    return memo[n]


# -------------------------------
# Part C: Tower of Hanoi
# -------------------------------

def hanoi(n, source, auxiliary, destination, stack):

    if n == 1:
        stack.push(f"Move disk 1 from {source} to {destination}")
        return

    hanoi(n-1, source, destination, auxiliary, stack)

    stack.push(f"Move disk {n} from {source} to {destination}")

    hanoi(n-1, auxiliary, source, destination, stack)


# -------------------------------
# Part D: Recursive Binary Search
# -------------------------------

def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# -------------------------------
# Main Function
# -------------------------------

def main():

    print("===== AERT TOOLKIT OUTPUT =====\n")

    # Factorial
    print("Factorial Test Cases:")
    for n in [0, 1, 5, 10]:
        print("factorial(", n, ") =", factorial(n))
    print()

    # Fibonacci
    print("Fibonacci Test Cases:\n")

    for n in [5, 10, 20, 30]:

        global naive_count, memo_count

        # Naive
        naive_count = 0
        result1 = fib_naive(n)
        calls1 = naive_count

        # Memo
        memo_count = 0
        memo = {}
        result2 = fib_memo(n, memo)
        calls2 = memo_count

        print("n =", n)
        print("Naive Result =", result1, "Calls =", calls1)
        print("Memo Result  =", result2, "Calls =", calls2)
        print()

    # Tower of Hanoi
    print("Tower of Hanoi (N = 3):\n")

    stack = StackADT()
    hanoi(3, 'A', 'B', 'C', stack)

    while not stack.is_empty():
        print(stack.pop())

    print()

    # Binary Search
    print("Binary Search Test Cases:\n")

    arr = [1, 3, 5, 7, 9, 11, 13]

    for key in [7, 1, 13, 2]:
        index = binary_search(arr, key, 0, len(arr) - 1)
        print("Search", key, "-> Index:", index)

    # Empty array case
    empty = []
    print("Search in empty array ->",
          binary_search(empty, 5, 0, len(empty) - 1))


# Run Program
if __name__ == "__main__":
    main()