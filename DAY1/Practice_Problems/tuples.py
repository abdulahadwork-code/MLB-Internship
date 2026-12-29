# Count occurrences of an element
def count_element(my_tuple):
    return my_tuple.count(10)
    
my_tuple = (10, 20, 30, 20, 40, 20, 50, 10)
result = count_element(my_tuple)
print(result)

# Convert a tuple into a list and vice versa.
def conversion(my_tuple,list1):
    newtuple=tuple(list1)
    newlist=list(my_tuple)
    return newtuple,newlist
    


my_tuple = (10, 20, 30, 20, 40, 20, 50, 10)
list1 = [10, 20, 30, 40, 50, 60]
result = conversion(my_tuple,list1)
print(result)