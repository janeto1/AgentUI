# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1
import shutil

import allure
from playwright.sync_api import sync_playwright, Page
import pytest
from utils.LoggerDecorator import GlobalLoggingDriver
from utils.SendMsg import send_wechat_msg
import os
from utils.TimeTool import now_str
from setting import *

# 初始化全局日志对象
logger = GlobalLoggingDriver.get_instance().get_logger()


@pytest.fixture(scope="session")
def browser_chrome():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    yield browser
    # context = browser.new_context()
    # yield context
    # context.close()
    browser.close()
    p.stop()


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


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    失败截图报告
    :param item:
    :param call:
    :return:
    """
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "report", "screenshot")
    outcome = yield
    report = outcome.get_result()
    # 检查测试是否失败
    if report.when == "call" and report.failed:
        # 获取页面对象
        page: Page = item.funcargs.get("page")
        if page:
            # 使用测试用例的名称和当前时间生成截图文件名
            test_name = report.nodeid.split("::")[-1].replace("()", "")
            current_time = now_str(fmt='%Y-%m-%d_%H-%M-%S')
            screenshot_file_name = f"{test_name}-{current_time}-failed.png"
            screenshot_file_path = os.path.join(report_dir, screenshot_file_name)
            # 截取并保存屏幕截图
            page.screenshot(path=screenshot_file_path)
            # 将截图作为附件添加到Allure报告中
            with open(screenshot_file_path, "rb") as image_file:
                allure.attach(
                    image_file.read(),
                    name=f"{test_name} failed at {current_time} screenshot",
                    attachment_type=allure.attachment_type.PNG
                )

#
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_sessionfinish(session, exitstatus):
#     total = session.testscollected
#     passed = len([item for item in session.items if item.passed])
#     failed = len([item for item in session.items if item.failed])
#
#     results_dir = os.path.join("report", f"allure-results")
#
#     # 构建消息内容
#     message = f"""
#     AgentUI自动化测试完成：
#     总共用例 {total} 条
#     通过用例 {passed} 条
#     失败用例 {failed} 条
#     报告地址: {results_dir}
#     """
#     # 发送消息到企业微信
#     send_wechat_msg(WEBHOOK, message, results_dir)
#     yield
