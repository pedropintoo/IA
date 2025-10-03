class Sum:
    def __init__(self,e1,e2):
        self.e1=e1
        self.e2=e2
    def evaluate(self,var_value): # vv = valor da variavel
        return self.e1.evaluate(var_value) + self.e2.evaluate(var_value)
    def __str__(self):
        return str(self.e1) + "+" + str(self.e2)

class Product:
    def __init__(self,e1,e2):
        self.e1=e1
        self.e2=e2
    def evaluate(self,var_value): # vv = valor da variavel
        return self.e1.evaluate(var_value) * self.e2.evaluate(var_value)
    def __str__(self):
        return str(self.e1) + "*" + str(self.e2)

class Const:
    def __init__(self,c):
        self.c = c
    def evaluate(self,vv):
        return self.c
    def __str__(self):
        return str(self.c)
    
class Var:
    def evaluate(self,vv):
        return vv
    def __str__(self):
        return str("x")

# y = 2x + 1
y = Sum(Product(Const(2),Var()), Const(1))
print(y) # 2*x+1

# x=5 => y=11
print(y.evaluate(5))