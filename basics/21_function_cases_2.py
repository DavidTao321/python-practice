# 定义一个函数，用于根据传入的一批商品信息(商品名、价格、数量)、优惠(优惠券、积分抵扣)、运费信息计算订单的总金额。
# 具体规则如下:
# 1.优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
# 2.积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元(且抵扣金额不能超过商品总价，积分只能整百抵扣)。

def cost(*args,coupon=0,score=0,express=0.0):
    total = [goods[1]*goods[2] for goods in args]
    total_cost = sum(total)

    if total_cost>=5000 and coupon<=total_cost:
        total_cost -=coupon

    if total_cost>=5000 and score//100<=total_cost:
        total_cost -=score//100

    total_cost += express
    return total_cost

a=cost(("鼠标",1,22),("电脑",22,5),("手表",444,2),coupon=33,score=555,express=9.9)
print(a)