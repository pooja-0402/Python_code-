def second_smallet_largest(arr):
    if len(arr) < 2 :
       return "invalid input"
    
    element = sorted(list(set(arr)))
    if len(element) < 2:
     
     return "No second elements found"
    smallest_number = element[1]
    secong_largest = element[-2]


    return smallest_number , secong_largest 
arr = [12, 35, 1, 10, 34, 1] 
print(second_smallet_largest(arr) )

