class Sample:
    a = 10                    # Static inside class
    
    def __init__(self):
        Sample.b = 20         # Static inside constructor
            
    def m1(self):
        Sample.c = 30         # Static inside instance method
        
    @classmethod
    def m2(cls):
        Sample.d = 40         # Static inside class method
        
    @staticmethod
    def m3():
        Sample.e = 50         # Static inside static method

s = Sample()
Sample.f = 60                 # Static outside the class
