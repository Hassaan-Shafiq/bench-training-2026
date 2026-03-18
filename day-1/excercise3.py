


num = int(input("Enter a number between 1-12: "))
numb= int(num)

while numb < 1 or numb > 12:
    print("Please enter a number between 1-12")
    numb = int(input("Enter a number between 1-12: "))

i=1
while i <= numb:
      result= numb * i
      print(str(i) + " * " + str(numb) + "= " + str(result) )
      i += 1







