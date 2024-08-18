# -*- coding: utf-8 -*-
# @Time : 2024/6/27 22:25
# @Author : ruanyf1
from playwright.async_api import Dialog
from playwright.sync_api import Page, Browser, Locator
from utils.LoggerDecorator import UIlogging


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def get_curr_url(self, newPage: Page):
        """
        获取当前页面url
        :param newPage:
        :return:
        """
        return newPage.evaluate('() => window.location.href')

    @UIlogging
    def api_headers(self, newPage: Page, source: str):
        """
        返回不同系统的请求头
        :param newPage:
        :param source: 经纪人空间 agent 管理后台 mananger
        :return:
        """
        context = newPage.context.cookies()
        token = ''
        for item in context:
            if 'token' in item['name']:
                token = item['value']
        # context = self.page.context.cookies()
        # token = context[0]['value']
        headers = {"accessToken": token, "source": source, "channel": "1"}
        return headers

    @UIlogging
    def close_page(self, newPage: Page):
        """
        关闭任意页面对象
        :return:
        """
        newPage.close()

    @UIlogging
    def close_other_page(self, newPage: Page, browser: Browser):
        """
        关闭非当前页面的其他窗口
        :return:
        """
        currTitle = newPage.title()
        for page in browser.contexts()[0].pages:
            # 检查页面标识符，如果不是当前页面的标识符，则关闭该页面
            if currTitle != page.title():
                page.close()

    @UIlogging
    def wait_for_alert(self, newPage: Page, msg: str, timeout=60000):
        """
        等待页面alert提醒
        :param newPage:
        :param msg: 申请成功
        :param timeout:
        :return:
        """
        alert = newPage.wait_for_selector("role=alert", timeout=timeout)
        if msg not in alert.text_content():
            raise Exception(f"页面alert {msg} 弹框提示响应超时！！！'")

    @UIlogging
    def open_new_page(self, menu: str, newPage: Page) -> Page:
        """
        功能按钮打开新页面资源
        :param menu: 选择菜单
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as openNewPage:
            newPage.get_by_text(menu).first.click()
        return openNewPage.value

    @UIlogging
    def get_text(self, loc: Locator) -> str:
        """
        根据元素定位获取文本
        :param menu: 选择菜单
        :param newPage:
        :return:
        """
        element = self.page.wait_for_selector(loc)
        return element.text_content()

    @UIlogging
    def batch_upload_file(self, newPage: Page, fileLoc: str, filePath: str) -> None:
        """
        批量上传定位元素列表
        :param newPage:
        :return:
        """
        optionLocs = newPage.locator(fileLoc)
        for elem in optionLocs.all():
            # 上传所有文件
            file_input_locator = elem.locator("xpath=//input[@type='file']")
            file_input_locator.first.set_input_files(filePath)
            # 小树苗加载
            newPage.wait_for_timeout(timeout=1000)
