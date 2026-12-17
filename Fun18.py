def outer_fun():
    print("Inside outer function")
    def inner_fun():
        print("Inside inner function")
    return inner_fun

x = outer_fun()  # returns inner function
x()
