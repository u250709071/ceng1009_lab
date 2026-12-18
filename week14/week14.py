# infile = open("studentdata.txt", "r")
#
# for line in infile:
#     values = line.split()
#     name = values[0]
#
#     scores = []
#     for item in values[1:]:
#         scores.append(int(item))
#
#     total = sum(scores)
#     average = total / len(scores)
#
#     print(name, "min: ", min(scores), "max: ", max(scores), "average: ", average)
#
# infile.close()
from tabnanny import check


# import turtle
# wn = turtle.Screen()
# wn.setup(660, 460)
# wn.setworldcoordinates(-260, -260, 400, 200)
#
# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
#
# infile = open("mystery.txt", "r")
#
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     if values[0] == "UP":
#         t.up()
#     elif values[0] == "DOWN":
#         t.down()
#     else:
#         x = int(values[0])
#         y = int(values[1])
#         t.goto(x, y)
#
# wn.exitonclick()



# outfile = open("number.txt", "w")
#
# for i in range(5):
#     num = input("enter number" + str(i + 1) + ": ")
#     outfile.write(num + "\n")
# outfile.close()
#
# infile = open("number.txt", "r")
# total = 0
# for line in infile:
#     total += int(line)
# infile.close()
#
# print("the sum is: ", total)



# def count_word(filename, target):
#     count = 0
#     infile = open(filename, "r")
#     for line in infile:
#         for word in line.split():
#             word = word.strip('.,!?;:"()')
#             if word == target:
#                 count += 1
#     infile.close()
#     return count
# result = count_word("python_text.txt", "Python")
# print("'Python' 'appears'", result, "times")



# infile = open("students.txt", "r")
# # names = []
# #
# # for line in infile:
# #     name = line.strip()
# #     if name != "":
# #         names.append(name)
# # infile.close()
# #
# # names.sort()
# #
# # outfile = open("sorted_students.txt", "w")
# # for name in names:
# #     outfile.write(name + "\n")
# # outfile.close()
# #
# # print("Sorted: ", names)
# # print("Saved to sorted_students.txt")



# def remove_blank_lines(source, destination):
#     infile = open(source, "r")
#     outfile = open(destination, "w")
#     kept = 0
#     for line in infile:
#         if line.strip() != "":
#             outfile.write(line)
#             kept += 1
#     infile.close()
#     outfile.close()
#     return kept
#
# lines_kept = remove_blank_lines("messy.txt", "clean.txt")
# print("Kept: ", lines_kept, "lines clean.txt now contains: ")
# check = open("clean.txt", "r")
# print(check.read())
# check.close()



# def filter_even(filename):
#     with open(filename, "r") as file:
#         for line in file:
#             for item in line.split():
#                 number = int(item)
#                 if number % 2 == 0:
#                     print(number)
#
# filter_even("values.txt")
