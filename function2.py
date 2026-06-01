def highest(lst,n):
    lst.sort(reverse=True)
    return lst[n-1]

numbers = [4, 7, 2, 9, 5, 9]

print(highest(numbers, 3))
