def outer_function():
    def inner_function():
      print("I am inner function")

    inner_function()

outer_function()

#First the outer function gets execute then the inner function gets execute