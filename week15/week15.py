# def divide(a, b):
#     try:
#         print("program is starting")
#         result = a / b
#         print("the result is:", result)
#     except ZeroDivisionError:
#         print("you can not make zero division")
#     print("program is finished")
#
#
# divide(10, 4)
# divide(5, 0)



# def readposint():
#     while True:
#         text = input("enter a positivce integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n, "is not a positive integer")
#         except ValueError:
#             print(text, "is not integer, try again!")
#
# number = readposint()
# print("the number you entered is: ", number)



# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "bilinmeyen islem"
#     except ValueError:
#         return "Not a number"
#     except ZeroDivisionError:
#         return "you can not divide by zero"
#     return result
#
# while True:
#     text = input("Operation (To quit pess q): ")
#     if text == "q":
#         break
#     print(calculate(text))



# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("you can not divide by zero")
#     else:
#         print("reult", result)
#     finally:
#         print("the process is done")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)



# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalCost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quentitiy = int(cart[item])
#             total += quentitiy * prices[item]
#         except ValueError:
#             print("Invalid cart item")
#         except KeyError:
#             print("The key is not found in cart")
#     return total
#
# print("total cost is: ", totalCost(prices, cart))




















