# -*- coding: utf-8 -*-
# @Time : 2024/6/13 11:09
# @Author : ruanyf1
"""
处理正则相关函数
"""
import re

from utils.LoggerDecorator import UIlogging


@UIlogging
def match_value(pattern: str, data: str) -> str:
    """
    通过正则匹配到第一个关键字的值
    :param pattern: 匹配模式
    :param data: 匹配信息
    :return:
    """
    match = re.search(pattern, data)
    if match:
        value = match.group(1)
        return value
    else:
        raise KeyError(f'{pattern} No match {data}')
