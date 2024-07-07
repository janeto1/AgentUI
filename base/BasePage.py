# -*- coding: utf-8 -*-
# @Time : 2024/6/27 22:25
# @Author : ruanyf1
from playwright.async_api import Dialog
from playwright.sync_api import Page, Browser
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
        # context = self.page.context.cookies()
        token = context[0]['value']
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
