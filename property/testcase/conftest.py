# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1
import allure
from playwright.sync_api import sync_playwright, Page
from property.testcase.PropertyUpshelf import PropertyUpShelf
import pytest
from login.page.Login import Login
from property.page.PropertyDetail import PropertyDetail
from property.page.PropertySearch import PropertySearch
from property.page.PropertyEntrust import PropertyEntrust
from property.page.WorkFlow import WorkFlow


# 初始化全局日志对象
# logger = GlobalLoggingDriver.get_instance().get_logger()


@pytest.fixture(scope="session")
def browser_chrome():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    yield browser
    browser.close()
    p.stop()


@pytest.fixture(scope="class")
def page(browser_chrome) -> None:
    """
    初始化页面对象
    :param browser_chrome:
    :return:
    """
    context = browser_chrome.new_context(no_viewport=True)
    page = context.new_page()
    yield page
    page.close()
    context.close()


@pytest.fixture(scope="class")
def login(page):
    """
    初始化登录对象
    :param page:
    :return:
    """
    return Login(page)


@pytest.fixture(scope="class")
def proDetail(page):
    """
    初始化房源详情对象
    :param page:
    :return:
    """
    return PropertyDetail(page)


@pytest.fixture(scope="class")
def proSearch(page):
    """
    初始化房源搜索对象
    :param page:
    :return:
    """
    return PropertySearch(page)


@pytest.fixture(scope="class")
def proEntrust(page):
    """
    初始化委托对象
    :param page:
    :return:
    """
    return PropertyEntrust(page)


@pytest.fixture(scope="class")
def flow(page):
    """
    初始化流程方法
    :param page:
    :return:
    """
    return WorkFlow(page)


@pytest.fixture(scope="class")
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
