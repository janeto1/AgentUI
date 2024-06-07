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


def dt_strftime(fmt: str = "%Y%m%d%H%M%S") -> datetime:
    """
    获取当前格式化时间
    :param fmt "%Y%m%d %H%M%S \ %Y-%m-%d %H:%M:%S.%f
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


def time_after(days: int) -> tuple:
    """
    当前时间加上days
    :param days:
    :return:返回结束时间，开始时间小，结束时间大
    """
    today = datetime.datetime.now()
    past_date = today + datetime.timedelta(days=days)
    return today.strftime("%Y-%m-%d"), past_date.strftime("%Y-%m-%d")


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


if __name__ == '__main__':
    print(time_after(3))
