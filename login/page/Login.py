# -*- coding: utf-8 -*-
# @Time : 2024/4/15 19:25
# @Author : ruanyf1
import json

from playwright.async_api import Browser
from playwright.sync_api import Page, Locator, sync_playwright

from utils.LoggerDecorator import UIlogging, UIloggingTest


class Login:

    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def open_page(self, url: str) -> None:
        """
        打开登录页面
        :param url:
        :return:
        """
        self.page.goto(url)

    @UIlogging
    def input_user_name(self, user: str) -> None:
        """
        输入用户名
        :param user:
        :return:
        """
        loc = self.page.get_by_placeholder("请输入账号")
        loc.click()
        loc.fill(user)

    @UIlogging
    def input_password(self, password: str) -> None:
        """
        输入密码
        :param password:
        :return:
        """
        loc = self.page.get_by_placeholder("请输入密码")
        loc.click()
        loc.fill(password)

    @UIlogging
    def click_login_btn(self, ) -> None:
        """
        点击登录按钮
        :return:
        """
        self.page.get_by_role("button", name="立即登录").click()

    @UIlogging
    def close_resposiblity_pop(self, ) -> None:
        """
        关闭责任盘弹框
        :return:
        """
        try:
            loc = self.page.wait_for_selector("xpath=//span[text()='责任盘待分配提醒']/following-sibling::button",
                                              timeout=2000)
            loc.click()
        except TimeoutError:
            print("2秒找不到责任盘弹框继续执行")

    @UIlogging
    def close_pop_win(self, ) -> None:
        """
        关闭系统默认上线推广弹框
        :return:
        """
        try:
            loc = self.page.wait_for_selector('text="暂不处理，跳过"', timeout=2000)
            loc.click()
        except Exception:
            print("2秒找不到推广弹框继续执行")

    @UIlogging
    def close_recommend_pop(self, ) -> None:
        """
        关闭首页主推盘
        :return:
        """
        loc = self.page.get_by_text("跳过")
        if loc:
            loc.click()

    @UIlogging
    def shop_login_resbility(self, userName: str, password: str, url: str) -> None:
        """
        责任盘店长登录用户空间
        :param userName: 用户名
        :param password: 密码
        :param url: url
        :return:
        """
        self.open_page(url)
        self.input_user_name(userName)
        self.input_password(password)
        self.click_login_btn()
        self.close_pop_win()
        self.close_resposiblity_pop()

    @UIlogging
    def agent_login_resbility(self, userName: str, password: str, url: str) -> None:
        """
        责任盘经纪人登录用户空间
        :param userName: 用户名
        :param password: 密码
        :param url: url
        :return:
        """
        self.open_page(url)
        self.input_user_name(userName)
        self.input_password(password)
        self.click_login_btn()
        self.close_pop_win()

    @UIlogging
    def logout_agent(self, page: Page) -> None:
        """
        当前页面句柄退出经纪人空间
        :return:
        """
        page.locator("xpath=//span[@class='agent-header-username va-middle']").click()
        page.get_by_text("安全退出").click()
        page.get_by_role("button", name="确定").click()
        page.close()

    @UIlogging
    def get_login_success_flag(self, ) -> Locator:
        """
        获取成功登录标识
        :return:
        """
        return self.page.get_by_role("banner")

    @UIlogging
    def get_login_err_msg(self, ) -> Locator:
        """
        用户名错误信息
        :return:
        """
        return self.page.locator("form")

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
    def close_page(self, newPage: Page):
        """
        关闭当前页面
        :return:
        """
        newPage.close()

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
    def get_curr_url(self, newPage: Page):
        """
        获取当前页面url
        :param newPage:
        :return:
        """
        return newPage.evaluate('() => window.location.href')


if __name__ == '__main__':
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(ignore_https_errors=True)

    lg = Login(context.new_page())
    lg.open_page("https://testagent.taiwu.com/")
    lg.input_user_name("weixl8")
    lg.input_password("test.1234")
    cookies = context.cookies(urls="https://testagent.taiwu.com/")
    for cookie in cookies:
        print(cookie)
    # print(context.cookies())
    lg.close_page()
    # lg.api_test()
