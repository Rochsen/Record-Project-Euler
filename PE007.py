#!/usr/bin/env python
# -*coding:UTF-8-*-
"""
@Project hello_world
@File PE007.py
@Author Haosen Luo
@Date 2025/1/6 20:56

第10001个质数
前6个质数分别是2、3、5、7、11和13。
第10001个质数是多少？
"""
import math


def is_prime(number):

    if number <= 1:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for i in range(3, int(math.sqrt(number)), 2):
        if number % i == 0:
            return False

    return True


count = 1
n = 1

# 当 count = 10001 时，表示第10001个质数产生了
while count != 1000001:
    res = is_prime(n)

    if res:
        count += 1

    n += 1


print(f"count={count}; n={n}")
