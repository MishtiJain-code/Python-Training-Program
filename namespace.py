def fun():
  x=10

  def outer():
    y=20

    def inner():
      nonlocal y
      y=40
      print("Outer",y)
    inner()
  outer()

z="hello world"
len(z)
fun()
