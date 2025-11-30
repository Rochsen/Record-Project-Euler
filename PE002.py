#!/usr/bin/env python
# -*coding:UTF-8-*-
"""
@Project ProjectEuler
@File PE002.py
@Author Haosen Luo
@Date 2024/12/8 22:43
"""

"""
偶斐波那契数
斐波那契数列中的每一项都是前两项的和。由1和2开始生成的斐波那契数列的前10项为：
1,2,3,5,8,13,21,34,55,89,...
考虑该斐波那契数列中不超过四百万的项，求其中为偶数的项之和。
"""


def main(n):
    total, a1, a2 = 0, 1, 2

    while a1 <= n:
        if a1 % 2 == 0:
            total += a1

        a1, a2 = a2, a1 + a2

    return total


if __name__ == '__main__':
    print(main(4e6))
