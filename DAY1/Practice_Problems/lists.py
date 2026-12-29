# Find the largest number in a list
def find_largest(numbers):
    if not numbers:
        return None
    largest=numbers[0]
    for x in numbers:
         if x>largest:
             largest=x
    return largest

numbers = [14, 67, 23, 98, 41]
result = find_largest(numbers)
print(result)

# second largsest in a list 
def find_second_largest(numbers):
    if not numbers:
        return None
    new_set=set(numbers)
    new_list=list(new_set)
    if len(new_list) < 2:
        return None
    new_list.sort()
    new_list.reverse()
    second_largest=new_list[1]
    return second_largest
    

numbers = [-42, 0, 15.5, -8, 104, 73]
result = find_second_largest(numbers)
print(result)

# Remove duplicates from a list
def duplicate_values(my_numbers):
    new_dict={}
    new_list=[]
    for x in my_numbers:
        if x not in new_dict:
            new_dict[x]=1
        else:
            new_dict[x]+=1
    for key,val in new_dict.items():
            new_list.append(key)       
    return new_list 
            
my_numbers = [5, 12, 5, 8, 20, 12, 5, 3]
result = duplicate_values(my_numbers)
print(result)

#Reverse a list without using built-in `reverse()`
def reverse_list(my_numbers):
    new_list=[]
    new_list=my_numbers[::-1]
    return new_list
            
my_numbers = [5, 12, 5, 8, 20, 12, 5, 3]
result = reverse_list(my_numbers)
print(result)

#Find common elements between two lists
#1. approach is basically that dono lists main se first ka ap first element compare kro puri second ka sath 
def common_elements(list1,list2):
    new_list=[]
    for x in range (0,len(list1),1):
        first_list_val=list1[x]
        for y in range (0,len(list2),1):
            second_list_val=list2[y]
            if first_list_val==second_list_val:
                new_list.append(first_list_val)
        x+=1
    return new_list
    
list1 = [10, 20, 30, 40, 50, 60]
list2 = [20, 40, 60, 70, 80, 90]
result = common_elements(list1,list2)
print(result)

