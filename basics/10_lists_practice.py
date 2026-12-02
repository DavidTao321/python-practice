# s = [1,2,3,4]
# for i in s:
#     print(f"{i}")
from os import remove

from numpy.ma.core import append

# 将用户输入的10个数字和平均值存储到一个列表中，并将列表中的数字进行排序，输出其中的最小值、最大值
# i = 0
# a = []
# while True:
#     if i< 5:
#         s = int(input("请输入一个数字:"))
#         a.append(s)
#         i +=1
#     else:
#         a.sort()
#         print(f"{a} {a[0]} {a[-1]}")
#         break
# num_list = []
# for i in  range(10):
#     s = int(input("请输入数字:"))
#     num_list.append(s)
#
#
# 合并两个列表中的元素，并对合并的结果进行去重处理(去除列表中的重复元素)。
#定义列表
# num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
# num_list2 = [55, 80, 72, 35, 60, 123, 54, 29, 91]
# new_list = []
# for num in num_list1:
#     num_list2.append(num)
# print(f"{num_list2}")
#
# for num in num_list2:
#     if num not in new_list:
#         new_list.append(num)
# print(f"{new_list}")
#
#
#
#
#
# 生成1-20的平方列表。
# num_list = []
# for i in range(1,21):
#     num_list.append(i**2)
# print(f"{num_list}")
#
# num_list = [i**2 for i in range(1,21)]
# print(f"{num_list}")

#
# 2.从如下数字列表中提取所有偶数，并计算其平方，组成一个新的列表。
# new_list = []
num_list = [19, 23, 54, 64, 87, 20, 109, 232, 123, 43, 26, 55, 72]
# for i in num_list:
#     if i%2==0:
#         new_list.append(i**2)
# print(f"{new_list}")
#
#
# new_list = [i**2 for i in num_list if i%2==0]
# print(f"{new_list}")
#





