def factorial_recersive(n):
    if n < 0:
        return -1
    elif n == 0:
        return 1
    else:
        return n * factorial_recersive(n-1)

print(factorial_recersive(7))


def quick_sort (arr) : 
    if len (arr) < 2: return arr # Base case: empty or single-element list is already sorted 
    else:
        pivot = arr [0] # Choose the first element as the pivot 
        less = [i for i in arr[1:] if i <= pivot] 
        greater = [i for i in arr[1:] if i > pivot] # Elements greater than pivot 
    return quick_sort(less) + [pivot] + quick_sort(greater) # Recursive calls


numbers = [10, 35, 21, -23, 26, 13, 78, 92]
print ("Original:", numbers) 
numbers = quick_sort (numbers) 
print ("Sorted:", numbers)