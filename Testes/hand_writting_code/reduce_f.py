# slide 52
def reduce_f(f,lst,init):
    if lst == []:
        return init
    return f(lst[0], reduce_f(f,lst[1:],init))

# somatorio
lst = [1,4,-22,6]
init = 0 # neutro da soma
print(reduce_f(lambda c,r: c+r, lst, init))

import functools
print(functools.reduce(lambda c,r: c+r, lst, init))  # nao!! retorna `iterable`

# verificar se existe na lista
x = 5
print(reduce_f(lambda c, r: r or x == c, [1,2,3], False))

x = 2
print(reduce_f(lambda c, r: r or x == c, [1,2,3], False))
 