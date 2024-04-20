# -*- coding: utf-8 -*-
# @Time : 2024/4/18 14:53
# @Author : ruanyf1

def ifnull(data, type):
    """
    将字段类型为str的None，返回空字符串
    :param data:
    :param type:
    :return:
    """
    if (data is None or len(data) <= 0) and type == 'str':
        return ''
    else:
        return data
