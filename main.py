
import pandas as pd

data = pd.read_csv("data/prices.csv")
prices = data["Price"].tolist()


def linear_scan(prices):
    min_price = prices[0]
    min_price_day = 0

    max_profit = 0
    buy_day = 0
    sell_day = 0

    for i in range(1, len(prices)):
        profit = prices[i] - min_price

        if profit > max_profit:
            max_profit = profit
            buy_day = min_price_day
            sell_day = i

        if prices[i] < min_price:
            min_price = prices[i]
            min_price_day = i

    return max_profit, buy_day, sell_day


def divide_conquer(prices):
    changes = []

    for i in range(1, len(prices)):
        changes.append(prices[i] - prices[i - 1])

    def max_subarray(left, right):
        if left == right:
            return changes[left], left, right

        mid = (left + right) // 2

        left_sum, left_start, left_end = max_subarray(left, mid)
        right_sum, right_start, right_end = max_subarray(mid + 1, right)

        cross_left_sum = 0
        temp_sum = 0
        cross_left = mid

        for i in range(mid, left - 1, -1):
            temp_sum += changes[i]

            if temp_sum > cross_left_sum:
                cross_left_sum = temp_sum
                cross_left = i

        cross_right_sum = 0
        temp_sum = 0
        cross_right = mid + 1

        for i in range(mid + 1, right + 1):
            temp_sum += changes[i]

            if temp_sum > cross_right_sum:
                cross_right_sum = temp_sum
                cross_right = i

        cross_sum = cross_left_sum + cross_right_sum

        if left_sum >= right_sum and left_sum >= cross_sum:
            return left_sum, left_start, left_end

        elif right_sum >= left_sum and right_sum >= cross_sum:
            return right_sum, right_start, right_end

        return cross_sum, cross_left, cross_right

    if len(changes) == 0:
        return 0, None, None

    profit, start, end = max_subarray(0, len(changes) - 1)

    if profit <= 0:
        return 0, None, None

    return profit, start, end + 1


linear_profit, linear_buy, linear_sell = linear_scan(prices)
dc_profit, dc_buy, dc_sell = divide_conquer(prices)

print("Max Profit Finder")
print("------------------")

print("\nLinear Scan:")
print("Maximum Profit:", linear_profit)
print("Buy Day:", linear_buy + 1)
print("Sell Day:", linear_sell + 1)

print("\nDivide and Conquer:")
print("Maximum Profit:", dc_profit)
print("Buy Day:", dc_buy + 1 if dc_buy is not None else None)
print("Sell Day:", dc_sell + 1 if dc_sell is not None else None)
