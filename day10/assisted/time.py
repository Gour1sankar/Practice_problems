import sys
import timeit

# Create data
t = (1,2,3,4,5,6,7,8,9,10)
l = [1,2,3,4,5,6,7,8,9,10]

# Size comparison
print("Size of tuple:", sys.getsizeof(t), "bytes")
print("Size of list:", sys.getsizeof(l), "bytes")

# Creation time comparison
tuple_time = timeit.timeit(stmt="(1,2,3,4,5,6,7,8,9,10)", number=1000000)
list_time = timeit.timeit(stmt="[1,2,3,4,5,6,7,8,9,10]", number=1000000)

print("Creation time for tuple (in seconds):", tuple_time)
print("Creation time for list (in seconds):", list_time)