#def square(number):

   # if number < 1 or number > 64:
    #    raise ValueError("square must be between 1 and 64")
   #return 2 ** (number - 1)
#def total():
 #   suma_total = 0
  #  for x in range(1, 65):
   #     suma_total = suma_total + square(x)
    #return suma_total

def square(number):

    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)

def total():

    return sum(square(x) for x in range(1,65))
