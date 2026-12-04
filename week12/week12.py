# #1
# list1=[1,2,3,4]
# list2=["red","green","black"]
# list3=list1+list2
# print(list3)
#
# #2
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
# def myfunction(list1,list2):
#     for i in list1:
#         f i in list2:
#         print(i)
#         print(myfunction(list_a,list_b))

# 3
# def palindrome(a):
#     reversed_list = []
#     for elem in a:
#         reversed_list.insert(0, elem)
#         if a == reversed_list:
#             print("palindrome")
#         else:
#             print("not palindrome")
#
# a = [1, 2, 3, 2, 1]
# b = [4, 5, 6]
# palindrome(a)

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
#
# a = [10, 3, 8, 10, 2]
# print(second_largest(a))

# def filter_range(a_list):
#     result = []
#     for i in a_list:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
# a = [5, 10, 25, 50, 51, 33, 8]
# print(filter_range(a))

#exam questions

# def interleaveString(string1, string2):
#     result = ""
#     for i in range (len(string1)):
#         result += string1[i] + string2[i]
#     return result
#
# print(interleaveString("CAT", "DOG"))

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))

# passed = 0
# failed = 0
# count = 0
# total = 0
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     score = int(input("Enter score: "))
#
# print("passed: ", passed)
# print("failed: ", failed)
# if count == 0:
#     print("No score entered")
# else:
#     print("Average:", total / count)


