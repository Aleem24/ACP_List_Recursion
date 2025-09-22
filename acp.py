def recursive_length(lst):

    if lst == []:
        return 0 
    
    return 1 + recursive_length(lst[1:])


numbers1 = [10, 20, 30, 40, 50]
print("List:", numbers1)
print("Length of List:", recursive_length(numbers1))

numbers2 = []
print("\nList:", numbers2)
print("Length of List:", recursive_length(numbers2))