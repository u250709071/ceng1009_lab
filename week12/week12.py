# def combine_list(list1, list2):
#     combine = list1 + list2
#     print(combine)
# combine_list([1, 2, 3], ["red", "green", "yellow"])



# def print_common_elemenets(list1, list2):
#     for element in list1:
#         if element in list1:
#             print(element)
#     a = [1, 2, 3, 4, 5]
#     b = [4, 5, 6, 7, 8, 9]
#     print_common_elemenets(a, b)



# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0,elem)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# a = [1, 2, 3, 2, 1]
# b = [4, 5, 6]
# check_palindrome(a)
# check_palindrome(b)



# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
# a = [10, 3, 8, 10, 2]
# print(second_largest(a))



# def filter_range(a_list):
#     result = []
#     for elem in a_list:
#         if elem >= 10 and elem <= 50:
#             result.append(elem)
#     return result
# a = [25, 35, 4, 45, 60, 100]
# print(filter_range(a))



# def interLeaveString(stirng1, stirng2):
#     result = ""
#     for i in range(len(stirng1)):
#         result += stirng1[i] + stirng2[i]
#     return result
# print(interLeaveString("abc", "def"))



# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total  == n
# print(isStrong(145))



# passed = 0
# fail = 0
# total = 0
# count = 0
# score = int(input("enter score: "))
# while score != -1:
#     if score >= 60:
#         passed += 1
#     else:
#         fail += 1
#     total += score
#     count += 1
#     score = int(input("enter score: "))
# print("Passes: ", passed)
# print("Fails: ", fail)
# if count == 0:
#     print("No score entered")
# else:
#     print("Average: ", total/count)



# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
#
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
#
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)