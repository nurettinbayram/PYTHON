# name = "nurettin"
# age = 25
# print(f"My name is {name} and i am {age} years old.")

# numbers = [2,4,6,8,10]
# for i in numbers:
#     print(i**2)


# inp = input("Enter a word : ")
# rInp = inp[::-1]
# print(rInp)
# if inp == rInp:
#     print("This is a palindrome!")

# for i in range(0,21):
#     x=i
#     if i%15==0:
#         x = "FizzBuzz"
#
#     elif i%3==0:
#         x = "Fiz"
#
#     elif i%5==0:
#         x = "Buzz"
#     print(x)

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     if n<0:
#         return "Negative numbers do not have factorial!"
#     x=1
#     for i in range(1,n+1):
#         x*=i
#     return x
#
# print(factorial(0))


# try:
#     num = int(input("Enter a number : "))
#     result = 10/num
#     print(result)
#
# except ValueError:
#     print("Please enter a valid number!")
# except ZeroDivisionError:
#     print("Division by zero is not allowed!")
# except Exception as e:
#     print(f"An unexpected error occurred : {e}")
#     print(f"Exception type: {type(e)}")  # türünü verir
#     print(f"Exception class name: {e.__class__.__name__}")  # sadece ismini verir

i = "result : {r:10.2}".format(r =2/7)
print(i)

name_sort = sorted("nurettin")
print(name_sort)

li = [i for i in "nino"]
print(li)

