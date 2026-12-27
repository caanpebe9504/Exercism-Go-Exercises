#def is_armstrong_number(number):
 #   if number == 0:
  #      return True
   # original = number
    #digits = []
    #while number > 0:
     #   digits.append(number % 10)
      #  number //= 10
    #power = len(digits)
    #total_sum = sum(digit ** power for digit in digits)
    #return total_sum == original

def is_armstrong_number(number):

    if number == 0:
        
        return True

    original = number
    digits = []

    while number > 0:
        digits.append(number % 10)
        number //= 10

    power = len(digits)
    total_sum = sum(digit ** power for digit in digits)
    return total_sum == original
