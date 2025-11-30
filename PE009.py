#!/usr/bin/env python
# -*coding:UTF-8-*-
"""
@Project hello_world
@File PE009.py
@Author Haosen Luo
@Date 2025/1/10 23:22


特殊毕达哥拉斯三元组
毕达哥拉斯三元组由三个自然数a<b<C组成，并满足
a2+b2=c2
例如，32+42=9十16=25=52。
有且只有一个毕达哥拉斯三元组满足a+b十c=1000。求这个三元组的乘积abc。


"""


def main():
    for a in range(1, 334, 1):
        for b in range(1, 1000 - a, 1):
            c = 1000 - a - b
            if a ** 2 + b ** 2 == c ** 2:
                return a * b * c, a, b, c


if __name__ == '__main__':
    res = main()
    print(res)
