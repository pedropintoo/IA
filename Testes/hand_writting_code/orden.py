def f(x,y):
    if x==[]:
        return None
    z=f(x[1:],y)
    if z==None or y(x[0],z):
        return x[0]
    return z

print(f([1,2,3,4,5,6,7,8],lambda x,y: x < y))
