def outer_function():
    def inner_function():
      print("I am inner function")

    inner_function()

outer_function()