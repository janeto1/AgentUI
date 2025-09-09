# -*- coding: utf-8 -*-
# @Time : 2024/7/7 9:53
# @Author : ruanyf1
import os
from urllib.parse import unquote

from utils.ReMatch import match_value

"""
基础工具处理包
"""


def file_path(menu: str, sub: str, filename: str) -> str:
    """
    返回根目录下两层级目录名称
    :param menu: 二级目录
    :param filename:文件名称
    :return:
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sibling_dir = os.path.dirname(current_dir)  # 更正这里为获取父目录，而非同级
    data_dir = os.path.join(sibling_dir, menu, sub)
    case_path = os.path.join(data_dir, filename)
    return case_path


def match_url_value(pattern: str, currUrl: str) -> str:
    """
    根据正则表达式获取规定格式的值
    :param currUrl:
    :param pattern:
    :return:
    """
    value_encoded = match_value(pattern, currUrl)
    value = unquote(value_encoded) if value_encoded else None
    return value


if __name__ == '__main__':
    print(file_path("property", "data", "test"))
