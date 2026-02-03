# -*- coding: utf-8 -*-
# @Time : 2024/4/18 15:40
# @Author : ruanyf1
import functools
import logging
import traceback
from utils.LoggingDriver import LoggingDriver

"""
日志装饰器
"""


class GlobalLoggingDriver:
    _instance = None
    _log_driver = None

    @staticmethod
    def get_instance():
        if GlobalLoggingDriver._instance is None:
            GlobalLoggingDriver._instance = LoggingDriver(log_level=logging.DEBUG)
        return GlobalLoggingDriver._instance

    def get_logger(self):
        if self._log_driver is None:
            self._log_driver = self._instance.get_logger()
        return self._log_driver

    @property
    def instance(self):
        return self._instance


# ==================== 核心装饰器：严格模式（主流程使用） ====================
def UIlogging(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger = logging.getLogger(__name__)
        # logger = GlobalLoggingDriver.get_instance().get_logger()
        try:
            args_repr = ', '.join(f"{a}" for a in args)
            kwargs_repr = ', '.join(f"{k}: {v!r}" for k, v in kwargs.items())
            all_args_repr = ', '.join(filter(None, [args_repr, kwargs_repr]))
            logger.info(
                f"Starting function {func.__name__}\nDescription: {{{func.__doc__}}}\nArguments: {{{all_args_repr}}}\n")
            result = func(*args, **kwargs)
            logger.info(f"Finished function {func.__name__} returned {result!r}")
            return result
        except Exception as e:
            logger.error(
                f"Function {func.__name__}\nDescription: {{{func.__doc__}}}\nArguments: {{{all_args_repr}}}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    return wrapper


def UIloggingTest(logger):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                logger.info(f"Starting function {func.__name__}\nDescription: {{{func.__doc__}}}\n")
                result = func(*args, **kwargs)
                logger.info(f"Finished function {func.__name__}")
                return result
            except Exception as e:
                logger.error(f"Function {func.__name__}\nDescription: {{{func.__doc__}}} failed with an exception: {e}")
                logger.error(f"Stack trace: {traceback.format_exc()}")
                raise

        return wrapper

    return decorator


# ==================== 新增装饰器：宽松模式（弹框操作专用） ====================
def safe_popup_operation(operation_name: str = None):
    """
    弹框安全操作装饰器：捕获异常+记录日志，不中断流程
    专用于弹框/提示等辅助操作，失败不影响主流程
    :param operation_name: 操作名称（用于日志），默认为函数名
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            logger = logging.getLogger(__name__)
            name = operation_name or func.__name__.replace('_', ' ').title()
            try:
                result = func(*args, **kwargs)
                logger.debug(f"[{name}] 执行成功")
                return result
            except Exception as e:
                # 关键：仅记录警告，不抛出异常（保证流程继续）
                error_summary = str(e).split('\n')[0][:150]  # 取首行摘要
                logger.warning(
                    f"[{name}] 执行失败（已跳过）: {error_summary}\n"
                    f"详细: {traceback.format_exc()[:500]}"  # 限制堆栈长度
                )
                return None

        return wrapper

    return decorator


if __name__ == '__main__':
    pass
