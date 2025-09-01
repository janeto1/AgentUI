# -*- coding: utf-8 -*-
# @Time : 2025/8/30
# @Author : ruanyf1

def single_employee_card(data: list, empLevel: str, keyWrod: str) -> str:
    """
    根据员工层级获取工号信息
    :param self:
    :param data:
    :param empLevel:员工层级(0:职能;1:经纪人;2:店长;3:总监;4:副总;5:事业总;)
    :param keyWrod : 关键词
    :return:
    """
    if not data or not isinstance(data, list):
        return None
    for item in data:
        if item['empLevel'] == empLevel:
            return item[keyWrod]
    return None
