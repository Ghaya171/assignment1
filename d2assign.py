def even_or_odd(number):
 return "even" if number %2 == 0 else "odd"

def positive_or_negative(number):
 if number > 0:
  return "positive"
 elif number < 0:
  return "negative"
 else:
  return "zero"
 
def square(number):
  return number ** 2

def cube(number):
 return number ** 3

def main():
 number = int(input("enter a number:"))
 parity = even_or_odd(number)
 sign = positive_or_negative(number)
 num_square = square(number)
 num_cube = cube(number)


 print ("\n-- results--")
 print(f"number: {number}")
 print (f"even/odd:{parity}")
 print(f"positive/negative:{sign}")
 print (f"square:{num_square}")
 print(f"cube:{num_cube}")


  
if __name__ == "__main__":
  main()