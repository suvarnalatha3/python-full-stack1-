class Sample:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address
        del self.name               # Deleted inside constructor
                
    def m1(self):
        del self.age                # Deleted inside instance method
        
s = Sample("Rama", 30, "Kakinada")
del s.address                       # Deleted outside class
print(f"My name is {s.name} and my age is {s.age} and my address is {s.address}")
