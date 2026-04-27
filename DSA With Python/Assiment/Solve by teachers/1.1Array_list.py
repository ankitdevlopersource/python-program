# from array import *

# a1 = array('i',[25,56,23])
# a1.append(20)
# print(a1)
# a1.pop()
# print(a1)


#Given an array with some integer type values. write a python script to short array values
# a2 = array('i',[58,89,71,45,56])
# a2.pop(2)
# print(a2)

# Example array
# arr = [5, 3, 8, 1, 2]

# # Sorting the array
# sorted_arr = sorted(arr)

# print("Original array:", arr)
# print("Sorted array:", sorted_arr)


# Given a list of herogenous elenents. Write a python script to remove all the non int values from the list

# Example list with heterogeneous elements
data = [10, 'hello', 3.14, True, 42, 'world', None, 7, False, [1, 2], {'a': 1}]

# Filtering out only integer values (excluding booleans)
filtered_data = [x for x in data if isinstance(x, int) and not isinstance(x, bool)]

print("Original list:", data)
print("Filtered list (integers only):", filtered_data)

