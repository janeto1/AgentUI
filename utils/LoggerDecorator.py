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


if __name__ == '__main__':
    pass
