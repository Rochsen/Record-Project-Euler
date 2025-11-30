#!/usr/bin/env python
# -*coding:UTF-8-*-
"""
@Project hello_world
@File 20250123_flb.py
@Author Haosen Luo
@Date 2025/1/23 9:24
"""
import pandas as pd


data = pd.read_excel("C:\\Users\\10291\\Desktop\\merge.xlsx")


data_shanhu = data[data['单位名称'] == '珊瑚']

data_shanhu.to_excel('./2024年珊瑚review表合并.xlsx', index=False)

