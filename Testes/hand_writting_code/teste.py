def f(x,y,z):
    if y==[]:
        return [x]
    if z(x, y[0]):
        return [x]+y
    return [y[0]] + f(x,y[1:],z)
    
print(f(3,[1,2,4,5],lambda x,y: x<y))

