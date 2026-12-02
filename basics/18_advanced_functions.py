#需求:根据传入的这批数据，计算这批数据的最小值，最大值，平均值
# def nate(*args):
#     max_date = max(args)
#     min_data = min(args)
#     sum_data = sum(args)/len(args)
#     return max_date,min_data,round(sum_data,1)
# print(nate(10,20,30,40,50))
#

# #需求:根据传入的这批数据，计算这批数据的最小值，最大值，平均值
# def nate(*args,**kwargs):
#     """
#
#     :param args:不定长位置参数
#     :param kwargs: 不定长关键字参数
#     :return: 平均值
#     """
#     max_date = max(args)
#     min_data = min(args)
#     sum_data = sum(args)/len(args)
#
#     if kwargs.get('round') is not None:
#         sum_data = round(sum_data,kwargs.get('round'))
#
#     if kwargs.get('print'):
#         print(f"平均值为{sum_data}")
#
#     return max_date,min_data,sum_data
# print(nate(10,20,30,40,50,round=3,print=True))
