#local variable:-
def my_function():
    x = 10  # Local variable
    print("Value of x:", x)

my_function()
print("outside function",x)  #do not have scope outside variable

#global variable:-
x = 20  # Global variable

def my_function():
    print("Value of x:", x)

my_function()
print("Outside function:", x)