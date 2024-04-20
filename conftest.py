# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1
import json

import requests
from playwright.sync_api import sync_playwright
import pytest
from utils.LoggerDecorator import GlobalLoggingDriver
import os
import shutil

from utils.SendMsg import send_wechat_msg

# 初始化全局日志对象
logger = GlobalLoggingDriver.get_instance().get_logger()


@pytest.fixture(scope="session")
def context_chrome():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    yield context
    context.close()
    browser.close()
    p.stop()


#
# @pytest.hookimpl(hookwrapper=True)
# def pytest_sessionstart():
#     if GlobalLoggingDriver.instance is None:
#         logger = GlobalLoggingDriver.get_instance().setup_logging()
#     yield


@pytest.hookimpl(hookwrapper=True)
def pytest_sessionstart():
    """
    清理之前的allure报告数据
    :return:
    """
    allure_report_dir = "report/allure-results"
    if os.path.exists(allure_report_dir):
        shutil.rmtree(allure_report_dir)
    os.makedirs(allure_report_dir, exist_ok=True)

    yield


# def pytest_terminal_summary(terminalreporter, exitstatus, config):
#     """
#     执行结束发送企微通知
#     :param terminalreporter:
#     :param exitstatus:
#     :param config:py
#     :return:
#     """
#     webhook_url = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_TOKEN"
#     allure_report_url = "https://allure/date.html"
#     total = terminalreporter.stats.get('total', 0)
#     passed = terminalreporter.stats.get('passed', 0)
#     failed = terminalreporter.stats.get('failed', 0)
#     message = f"""
#          AgentUI自动化测试完成：\n
#          总共用例 {total} 条\n
#          通过用例 {passed} 条\n
#          失败用例 {failed} 条\n
#          报告地址: {webhook_url}"""
#     send_wechat_msg(webhook_url, message, allure_report_url)
