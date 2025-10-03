def find_root(f,a,b):
    f_a = f(a)
    f_b = f(b)
    
    if f_a * f_b > 0:
        return None
    
    window = b-a
    if window < 0.0001:
        return a #or b
    
    c = a + window/2
    
    if f_a * f(c) < 0:
        return find_root(f, a, c)
    else:
        return find_root(f, c, b)
    
f = lambda x: 2*x - 4

print(find_root(f,-2,5))
