def interpretacoes(lst):
    if lst == []:
        return [[]]
    if len(lst)==1:
        return [[(lst[0],False)],[(lst[0],True)]]
    
    act = interpretacoes([lst[0]])
    rst = interpretacoes(lst[1:])
    ret = []

    for r in rst:
        ret.append(r + act[0])
        ret.append(r + act[1])
    
    return ret

for i in interpretacoes(["a","b","c"]):
    print(i)

