

domains = { "R1" : [1,2,3,4],
            "R2" : [1,2,3,4],
            "R3" : [1,2,3,4],
            "R4" : [1,2,3,4] }

edges = [ (v1,v2) for v1 in domains for v2 in domains if v1 != v2 ]

def queen_constrain(v1,x1,v2,x2):
    # v = queen (row)
    # x = column 
    if x1 == x2:
        return False
    l1 = int(v1[1:]) # queen number 1
    l2 = int(v2[1:]) # queen number 2
    return abs(x1-x2) != abs(l1-l2)

constraints = { (v1,v2): queen_constrain for v1,v2 in edges }

print(str(constraints))
