

def map_f(f, lst):
    if lst == []:
        return []
    return [f(lst[0])] + map_f(f, lst[1:])

my_func = lambda x: 2**x
my_lst = [1,2,3,4,5,6,7,8,9,10]

print(map_f(my_func, my_lst))

print(map(lambda x : x > 3, my_lst)) # retorna um `iterable`
print(list(map(lambda x : x > 3, my_lst)))



