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


@pytest.fixture(scope="session")
def property_efftive_no(browser_chrome):
    """
    前置生成二手房源编号
    :param browser_chrome:
    :return:
    """
    context = browser_chrome.new_context(no_viewport=True)
    page = context.new_page()
    try:
        upshelf = PropertyUpShelf(page)
        property_efftive_no = upshelf.sale_property_upshelf()
        yield property_efftive_no
    finally:
        page.close()
        context.close()

