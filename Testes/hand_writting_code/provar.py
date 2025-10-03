def provar(con, prep):
    facts = [i[0] for i in con if len(i)==1]
    imp = [i for i in con if len(i)>1]

    for i in imp:
        if all([j in facts for j in i[1:]]):
            if i[0]==prep: return True
            con.append([i[0]])
            con.remove(i)
            return provar(con,prep)
    return False


def p2(con, prep):
    for f in con:
        if len(f)==1 and f[0]==prep:
            return True

    for f in con:
        if f[0] == prep:
            ant = f[1:]
            if all(p2(con,a) for a in ant):
                return True
    return False


print(provar([["a"],["b"],["c","a","d"],["d","a","b"]],"d"))
print(p2([["a"],["b"],["c","a","d"],["d","a","b"]],"c"))

