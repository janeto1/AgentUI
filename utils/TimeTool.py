# -*- coding: utf-8 -*-
# @Time : 2024/5/14 18:00
# @Author : ruanyf1
"""
时间处理函数
"""

import time
import datetime
from functools import wraps
from typing import Text


def timestamp():
    """时间戳"""
    return time.time()


def time_to_str(dt: datetime, fmt="%Y-%m-%d %H:%M:%S") -> str:
    """格式化时间"""
    return dt.strftime(fmt)


def now_str(fmt: str = "%Y%m%d%H%M%S") -> str:
    """
    获取当前格式化时间
    :param fmt "%Y%m%d %H%M%S  %Y-%m-%d %H:%M:%S.%f
    """
    return datetime.datetime.now().strftime(fmt)


def time_before(days: int) -> tuple:
    """
    当前时间减去days
    :param days:
    :return:返回开始结束时间，开始时间小，结束时间大
    """
    today = datetime.datetime.now()
    past_date = today - datetime.timedelta(days=days)
    return past_date.strftime("%Y-%m-%d"), today.strftime("%Y-%m-%d")


def time_after(days: int, cursor: int = 0) -> tuple:
    """
    当前时间加上days
    :param days: 天数间隔
    :param cursor: 偏移量，正数表示未来，0表示当天，负数表示过去
    :return:返回开始时间和结束时间，开始时间小，结束时间大
    """
    today = datetime.datetime.now()
    target_date = today + datetime.timedelta(days=cursor)
    end_date = target_date + datetime.timedelta(days=days)
    
    # 确保返回的时间顺序正确（开始时间 <= 结束时间）
    if target_date <= end_date:
        return target_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")
    else:
        return end_date.strftime("%Y-%m-%d"), target_date.strftime("%Y-%m-%d")


def next_monday(fmt: str = "%Y-%m-%d") -> str:
    """
    获取下周周一的日期
    :param fmt: 日期格式，默认为"%Y-%m-%d"
    :return: 格式化后的下周周一日期字符串
    """
    today = datetime.datetime.now()
    days_ahead = 7 - today.weekday()  # 计算距离本周一的天数
    if days_ahead <= 0:  # 如果今天是周一或之后的日期
        days_ahead += 7  # 则计算到下周周一的天数
    next_monday_date = today + datetime.timedelta(days=days_ahead)
    return next_monday_date.strftime(fmt)


def last_month(fmt: str = "%Y-%m") -> str:
    """
    获取上个月的日期
    :param fmt: 日期格式，默认为"%Y-%m"
    :return: 格式化后的上个月日期字符串
    """
    today = datetime.datetime.now()
    # 获取上个月的第一天
    if today.month == 1:
        last_month_first_day = today.replace(year=today.year - 1, month=12, day=1)
    else:
        last_month_first_day = today.replace(month=today.month - 1, day=1)
    return last_month_first_day.strftime(fmt)


def timestamp_conversion(time_str: Text) -> int:
    """
    将日期转换成时间戳
    :param time_str:
    :return:
    """
    try:
        datetime_format = datetime.strptime(str(time_str), "%Y-%m-%d %H:%M:%S")
        timestamp = int(
            time.mktime(datetime_format.timetuple()) * 1000.0
            + datetime_format.microsecond / 1000.0
        )
        return timestamp
    except ValueError as exc:
        raise ValueError('日期格式错误, 需要传入得格式为 "%Y-%m-%d %H:%M:%S" ')


def time_conversion(time_num: int):
    """
    时间戳转换成日期
    :param time_num:
    :return:
    """
    if isinstance(time_num, int):
        time_stamp = float(time_num / 1000)
        time_array = time.localtime(time_stamp)
        other_style_time = time.strftime("%Y-%m-%d %H:%M:%S", time_array)
        return other_style_time


def sleep(seconds=1.0):
    """
    睡眠时间
    """
    time.sleep(seconds)


def running_time(func):
    """函数运行时间"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = timestamp()
        res = func(*args, **kwargs)
        print("校验元素done！用时%.3f秒！" % (timestamp() - start))
        return res

    return wrapper


def get_weekday() -> int:
    """
    获取当前星期几
    :return: 0=周一, 1=周二, 2=周三, 3=周四, 4=周五, 5=周六, 6=周日
    """
    return datetime.datetime.now().weekday()


def is_tuesday() -> bool:
    """
    判断今天是否是周二
    :return: True表示今天是周二，False表示不是
    """
    return datetime.datetime.now().weekday() == 1


if __name__ == '__main__':
    for i in range(1):
        print(i)
