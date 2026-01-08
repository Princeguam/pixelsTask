def second_largest(arr):
    largest = arr[0]
    second = arr[1]
    
    for i in range(len(arr)):
        if arr[i] > largest:
            largest = arr[i]
            second = arr[i-1]
    
    return second
"""
THE BUG

The bug in this code is on line 8, where the variable "second" is given the vallue of largest, but what we need is the 2nd largest
 that would be the index before the largest.
 
THE EDGE CASE FOR THIS FUNCTION IS WHERE A NUMBER OCCURS MULTIPLE TIMES AND IF THE LIST IS SORTED. IF IT IS SORTED THE 2ND LARGEST IS EASIER TO FIND, ELSE, A DIFFERENT APPROACH WOULD BE TAKEN TO FIND THE ANSWER
"""


print(second_largest([1,3,5,7,2,4,6,8,9]))