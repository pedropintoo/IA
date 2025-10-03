from constraintsearch import *

amigos = ["Andre", "Bernardo", "Claudio"]

def r1(a1, i1, a2, i2):
    b1, c1 = i1
    b2, c2 = i2
        
    if b1 == c1 or b2 == c2:
        return False # nao podem ter a mesma bicicleta ou chapéu
        
    if (c1 == "Claudio" and b1 != "Bernardo") or (c2 == "Claudio" and b2 != "Bernardo"):
        return False
    
    return True

def r2(a1, i1, a2, i2):
    b1, c1 = i1
    b2, c2 = i2
        
    if b1 == c1 or b2 == c2:
        return False # nao podem ter a mesma bicicleta ou chapéu
        
    return True

def make_constraints_graph(amigos):
    return { (a1, a2): r1 if (a1=="Andre" and a2=="Bernardo") or (a1=="Bernardo" and a2=="Andre") else r2 
                        for a1 in amigos for a2 in amigos if a1 != a2 }

def make_domain(amigos):
    d = {}
    for a in amigos:
        d[a] = []
        for b in amigos:
            if b == a: continue
            for c in amigos:
                if c == a or c == b: continue
                d[a].append((b,c))
    return d

cs = ConstraintSearch(make_domain(amigos), make_constraints_graph(amigos))

print(cs.search())
print(cs.calls)
