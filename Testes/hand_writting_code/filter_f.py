def filter_f(f, lst):
    if lst == []:
        return lst
    return ([lst[0]] if f(lst[0]) else []) + filter_f(f, lst[1:])

print(filter_f(lambda x: x>0, [1,2,3,-1,-2,3]))

print(filter(lambda x: x%2==0, [1,2,3,-1,-2,3])) # retorna `iterable`
print(list(filter(lambda x: x%2==0, [1,2,3,-1,-2,3])))

