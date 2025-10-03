class TheTest:
    def __init__(self, name="Pedro"):
        self.name = name
        
    def say_hello(self):
        print(f"Hello World, {self.name}!")
    
x = TheTest()
x.say_hello()  

x = TheTest("João")
x.say_hello()  

