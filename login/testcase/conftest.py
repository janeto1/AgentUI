# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1
import allure
from playwright.sync_api import sync_playwright, Page
from property.testcase.PropertyUpshelf import PropertyUpShelf
import pytest
from utils.LoggerDecorator import GlobalLoggingDriver
import os
import shutil

# 初始化全局日志对象
# logger = GlobalLoggingDriver.get_instance().get_logger()


@pytest.fixture(scope="session")
def browser_chrome():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    yield browser
    # context = browser.new_context()
    # yield context
    # context.close()
    browser.close()
    p.stop()

