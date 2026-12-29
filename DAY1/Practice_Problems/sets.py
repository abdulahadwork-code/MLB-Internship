#Find unique values from a list
def unique_val(list1):
    newdict={}
    new_list=[]
    for x in list1:
        if x not in newdict:
            newdict[x]=1
        else:
            newdict[x]+=1
    for key,val in newdict.items():
        if val == 1:
            new_list.append(key)
    return new_list
                

list1 = [10, 20, 30, 20, 40, 20, 50, 10, 60, 70, 80]
result = unique_val(list1)
print(result)

#Perform union and intersection operations
def intersection_union(set1,set2):
    c= set1.intersection(set2)
    d= set1.union(set2)
    return c,d
set1 = {10, 20, 30, 40, 50}
set2 = {40, 50, 60, 70, 80}
result = intersection_union(set1,set2)

print(result)

