def comb(lst):

    if lst==[]: return [[]]
    if len(lst)==1: return [[(lst[0],False)],[(lst[0],True)]]
    
    act = comb([lst[0]]) # [[()],[()]]
    rst = comb(lst[1:]) # [ [(),..], [(),...] ]
    ret = []
    
    for r in rst:
        ret.append(r + act[0])
        ret.append(r + act[1])
    
    return ret
for c in comb(["a","b","c"]):
    print(c)
