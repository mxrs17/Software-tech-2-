import random
import timeit


# RECURSION
# At its core, recursion involves solving a problem 
# by breaking it down into smaller, more manageable instances of the same problem. 

# BASIC RECURSION EXAMPLE
def sum_of_natural_numbers(n):
    if n == 1:
        return 1 # Base case
    else:
        return n + sum_of_natural_numbers(n - 1) # Recursive case

def sum_of_natural_numbers_iterative(n):
    total = 0

    for i in range(1, n+1):
        total += i
    
    return total

# Exmple usage: 
result = sum_of_natural_numbers_iterative(50)
print(f"[Iterative] Sum of first 5 natural numbers is {result}")

# Example usage:
result = sum_of_natural_numbers(5)  # Calculates 1 + 2 + 3 + 4 + 5
print(f"The sum of the first 5 natural numbers is {result}")



# RECURSIVELY CALCULATING FIBONACCI SEQUENCE (more difficult example)
# f(n) = f(n - 1) + f(n - 2)
def fibonacci(n):
    if n <= 0:
        return 0 # Base case
    elif n == 1:
        return 1 # Base case 
    else:
        return fibonacci(n - 1) + fibonacci(n - 2) # Recursive case
    
def fibonacci_iterative(n):

    if n <=0:
        return 0
    elif n==1:
        return 1
    
    a = 0
    b = 1

    for i in range(2,n+1):
        c = a + b
        a = b
        b = c

    return b 

# example usage
result = fibonacci_iterative(50)
print("the 7th fibonacci number is:", result)

# Example usage:
result = fibonacci(7)  # Calculates the 7th Fibonacci number (1, 1, 2, 3, 5, 8, 13, ...)
print(f"The fibonacci number for n=50 is: {result}")


# CHALLENGE: Use recursion to calculate the factorial.
def factorial(n):
    """
    Recursive function to calculate the factorial of a non-negative integer.

    Args:
    n (int): Non-negative integer for which factorial is calculated.

    Returns:
    int: Factorial of the input integer.
    """
    if n == 0:
        return 1  # Base case: factorial of 0 is 1
    else:
        return n * factorial(n - 1)  # Recursive case: n! = n * (n-1)!
    
def factorial_iterative(n):
    
    result = 1

    for i in range(1, n+1):
        result *= i
    
    return result

#example usage
num = 50
result = factorial_iterative(num)
print("factorial result of", num, "is", result)

# Example usage:
num = 5
result = factorial(num)
print(f"The factorial of {num} is {result}")

sizes = [10, 20, 30]

print("---the sum of natural numbers-----")
for n in sizes:
    rec_time = timeit.timeit(lambda: sum_of_natural_numbers(n), number=10)
    iter_time = timeit.timeit(lambda: sum_of_natural_numbers_iterative(n), number=10)

    print(f"n = {n}")
    print("recursive time:", rec_time)
    print("iterative time:", iter_time)
    print()

print("---fibonacci-----")
for n in [10, 20, 30]:
    rec_time = timeit.timeit(lambda: fibonacci(n), number=10 )
    iter_time = timeit.timeit( lambda: fibonacci_iterative(n), number=10 )

    print(f"n = {n}")
    print("recursive time:", rec_time)
    print("iterative time:", iter_time)
    print()

print("----factorial----")
for n in sizes:
    rec_time = timeit.timeit(lambda: factorial(n), number=10)
    iter_time = timeit.timeit(lambda: factorial_iterative(n), number=10)

    print(f"n = {n}")
    print("recursive time:", rec_time)
    print("iterative time:", iter_time)
    print()



# MINI-PROJECT: MERGE SORT (A real-world sorting algorithm)
# Merge sort is a sorting algorithm which is
# efficient enough to be commonly used in practice.
# The idea of merge sort is to split a list up
# into smaller and smaller pieces until all that
# remains are single element lists. Since single
# element lists are necessarily sorted, this is
# our 'base case', and we can then start to
# reassemble the list in sorted order.


def merge_sort(array):
    if len(array) <= 1:
        return array
    else:
        left_split = array[:len(array)//2] # Integer division
        right_split = array[len(array)//2:]

        left = merge_sort(left_split)
        right = merge_sort(right_split)        

        return merge(left, right)

        
def merge(left, right):
    merged = []

    left_pointer = 0
    right_pointer = 0

    merging = True

    while merging:

        left_element = left[left_pointer]
        right_element = right[right_pointer]

        if left_element < right_element:
            merged.append(left_element)
            left_pointer += 1
        elif right_element < left_element:
            merged.append(right_element)
            right_pointer += 1
        elif right_element == left_element: # Equal items
            merged.append(right_element)
            merged.append(left_element)
            left_pointer += 1
            right_pointer += 1

        if left_pointer >= len(left): # Reached end of left list
            merged.extend(right[right_pointer:])
            merging = False
        elif right_pointer >= len(right): # Reached end of right list
            merged.extend(left[left_pointer:])
            merging = False

    return merged


# ALGORITHMS FOR TESTING MERGE SORT AGAINST INSERTION SORT FOR BENCHMARKING

# INSERTION SORT
def insertion_sort(arr):

    # Traverse through all elements in the list, starting from the second element (index 1)
    for i in range(1, len(arr)):

        # Store the current element to be compared and inserted into the sorted part of the list
        current_element = arr[i]

        # Move elements of the sorted part of the list that are greater than the current element
        # to one position ahead of their current position
        j = i - 1
        while j >= 0 and current_element < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert the current element into its correct position in the sorted part of the list
        arr[j + 1] = current_element

    return arr


#Testing MERGE SORT with INSERTION SORT

sizes = [100, 1000, 5000]

for size in sizes:
# Generate a large random list
    large_random_list = [random.randint(1, 1000) for _ in range(100)]

    # Compare times
    insertion_time = timeit.timeit(lambda: insertion_sort(large_random_list[:]), number=10)
    merge_time = timeit.timeit(lambda: merge_sort(large_random_list[:]), number=10)

    print("\nMerge sort vs insertion sort")
    print({size})
    print(f"Insertion Sort took: {insertion_time:.6f} seconds")
    print(f"Merge Sort took: {merge_time:.6f} seconds")




# Merge sort test cases
l = [2, 6, 9, 5, 3, 4, 5, 6, 6, 7] # [random.randint(1, 10) for _ in range(10)]
print(l)
print()
sorted = merge_sort(l)
print(sorted)

l = [1]
sorted = merge_sort(l)
print(sorted)

l = [random.randint(1, 1000) for n in range(10000)]
sorted = merge_sort(l)
print(sorted[:50])

n = 80
sum = n
while n > 0:
    n -= 1
    sum += n
print(sum)


# TowerOfHanoi.py

move_count = 0

def main():
    global move_count
    move_count = 0
    
    n = eval(input("Enter number of disks: "))
    # Find the solution recursively
    print("The moves are:")
    moveDisks(n, 'A', 'B', 'C')
    print("total number of moves are", move_count)
# The function for finding the solution to move n disks
# from fromTower to toTower with auxTower


def moveDisks(n, fromTower, toTower, auxTower):
    global move_count
    
    if n == 1:  # Base case
        print("Move disk", n, "from", fromTower, "to", toTower)
        move_count += 1  # Count the move
    else:
        moveDisks(n - 1, fromTower, auxTower, toTower)
        
        print("Move disk", n, "from", fromTower, "to", toTower)
        move_count += 1  # Count the move
        
        moveDisks(n - 1, auxTower, toTower, fromTower)


main() # Call the main function

#sierpinski_triangle.py
from tkinter import * # Import tkinter
import math 

class SierpinskiTriangle:
    def __init__(self):
        window = Tk() # Create a window
        window.title("Sierpinski Triangle") # Set a title
        self.width = 200
        self.height = 200 
        self.canvas = Canvas(window,
                            width = self.width, height = self.height)
        self.canvas.pack()

        # Add a label, an entry, and a button to frame1
        frame1 = Frame(window) # Create and add a frame to window
        frame1.pack()
        Label(frame1,
        text = "Enter an order: ").pack(side = LEFT)

        self.order = StringVar()
        entry = Entry(frame1, textvariable = self.order,
        justify = RIGHT).pack(side = LEFT)

        Button(frame1, text = "Display Sierpinski Triangle",
        command = self.display).pack(side = LEFT)

        window.mainloop() # Create an event loop

    def display(self):
        self.canvas.delete("line")
        p1 = [self.width / 2, 10]
        p2 = [10, self.height - 10]
        p3 = [self.width - 10, self.height - 10]
        self.displayTriangles(int(self.order.get()), p1, p2, p3)

    def displayTriangles(self, order, p1, p2, p3):
        if order == 0: # Base condition
        # Draw a triangle to connect three points
            self.drawLine(p1, p2)
            self.drawLine(p2, p3)
            self.drawLine(p3, p1)
        else:
        # Get the midpoint of each triangle's edge
            p12 = self.midpoint(p1, p2)
            p23 = self.midpoint(p2, p3)
            p31 = self.midpoint(p3, p1)

            # Recursively display three triangles
            self.displayTriangles(order - 1, p1, p12, p31)
            self.displayTriangles(order - 1, p12, p2, p23)
            self.displayTriangles(order - 1, p31, p23, p3)

    def drawLine(self, p1, p2):
        self.canvas.create_line(
            p1[0], p1[1], p2[0], p2[1], tags = "line")

# Return the midpoint between two points
    def midpoint(self, p1, p2):
        p = 2 * [0]
        p[0] = (p1[0] + p2[0]) / 2
        p[1] = (p1[1] + p2[1]) / 2
        return p

SierpinskiTriangle() # Create GUI

#koch_snowflake.py

class KochSnowflake:
    def __init__(self):
        window = Tk() # Create a window
        window.title("Koch snowflake") # Set a title
        self.width = 500
        self.height = 500 
        self.canvas = Canvas(window,
                            width = self.width, height = self.height)
        self.canvas.pack()

        # Add a label, an entry, and a button to frame1
        frame1 = Frame(window) # Create and add a frame to window
        frame1.pack()
        Label(frame1,
        text = "Enter an order: ").pack(side = LEFT)

        self.order = StringVar()
        entry = Entry(frame1, textvariable = self.order,
        justify = RIGHT).pack(side = LEFT)

        Button(frame1, text = "Display Koch Snwoflake",
        command = self.display).pack(side = LEFT)

        window.mainloop() # Create an event loop

    def kochCurve(self, order, p1, p2):
        if order == 0:
            self.drawLine(p1, p2)
        else:
            x1, y1 = p1
            x2, y2 = p2

            # 1/3 and 2/3 points
            pA = [(2*x1 + x2)/3, (2*y1 + y2)/3]
            pB = [(x1 + 2*x2)/3, (y1 + 2*y2)/3]

            # peak point (triangle bump)
            import math
            px = (pA[0] + pB[0]) / 2 + (math.sqrt(3) * (pA[1] - pB[1]) / 2)
            py = (pA[1] + pB[1]) / 2 + (math.sqrt(3) * (pB[0] - pA[0]) / 2)
            peak = [px, py]
            
            # recursion (4 parts)
            self.kochCurve(order-1, p1, pA)
            self.kochCurve(order-1, pA, peak)
            self.kochCurve(order-1, peak, pB)
            self.kochCurve(order-1, pB, p2)

    def display(self):
        self.canvas.delete("line")

        p1 = [50, self.height - 50]
        p2 = [self.width / 2, 50]
        p3 = [self.width - 50, self.height - 50]

        order = int(self.order.get())

        self.kochCurve(order, p1, p2)
        self.kochCurve(order, p2, p3)
        self.kochCurve(order, p3, p1)



    def drawLine(self, p1, p2):
        self.canvas.create_line(
            p1[0], p1[1], p2[0], p2[1], tags = "line")




KochSnowflake()


