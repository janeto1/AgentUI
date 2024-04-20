# -*- coding: utf-8 -*-
# @Time : 2024/4/15 19:25
# @Author : ruanyf1
from playwright.sync_api import Page, Locator, sync_playwright

from utils.LoggerDecorator import UIlogging, UIloggingTest


class Login:

    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def openPage(self, url: str) -> None:
        """
        打开登录页面
        :param url:
        :return:
        """
        self.page.goto(url)

    @UIlogging
    def inputUserName(self, user: str) -> None:
        """
        输入用户名
        :param user:
        :return:
        """
        loc = self.page.get_by_placeholder("请输入账号")
        loc.click()
        loc.fill(user)

    @UIlogging
    def inputPassword(self, password: str) -> None:
        """
        输入密码
        :param password:
        :return:
        """
        loc = self.page.get_by_placeholder("请输入密码")
        loc.click()
        loc.fill(password)

    @UIlogging
    def clickLoginBtn(self, ) -> None:
        """
        点击登录按钮
        :return:
        """
        self.page.get_by_role("button", name="立即登录").click()

    @UIlogging
    def closeResposiblityPop(self, ) -> None:
        """
        关闭责任盘弹框
        :return:
        """
        loc = self.page.get_by_role("button", name="Close")
        if loc:
            loc.click()

    @UIlogging
    def closeRecommendPop(self, ) -> None:
        """
        关闭首页主推盘
        :return:
        """
        loc = self.page.get_by_text("跳过")
        if loc:
            loc.click()

    @UIlogging
    def shopLoginResbility(self, userName: str, password: str, url: str) -> None:
        """
        责任盘店长登录用户空间
        :param userName: 用户名
        :param password: 密码
        :param url: url
        :return:
        """
        self.openPage(url)
        self.inputUserName(userName)
        self.inputPassword(password)
        self.clickLoginBtn()
        self.closeResposiblityPop()

    @UIlogging
    def agentLoginResbility(self, userName: str, password: str, url: str) -> None:
        """
        责任盘经纪人登录用户空间
        :param userName: 用户名
        :param password: 密码
        :param url: url
        :return:
        """
        self.openPage(url)
        self.inputUserName(userName)
        self.inputPassword(password)
        self.clickLoginBtn()

    @UIlogging
    def logoutAgent(self, page: Page) -> None:
        """
        当前页面句柄退出经纪人空间
        :return:
        """
        page.locator("xpath=//span[@class='agent-header-username va-middle']").click()
        page.get_by_text("安全退出").click()
        page.get_by_role("button", name="确定").click()

    @UIlogging
    def getLoginSuccessFlag(self, ) -> Locator:
        """
        获取成功登录标识
        :return:
        """
        return self.page.get_by_role("banner")

    @UIlogging
    def getLoginErrMsg(self, ) -> Locator:
        """
        用户名错误信息
        :return:
        """
        return self.page.locator("form")

    @UIlogging
    def closePage(self, ):
        """
        关闭当前页面
        :return:
        """
        self.page.close()


if __name__ == '__main__':
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    lg = Login(context.new_page())
    lg.openPage("https://testagent.taiwu.com/")
    lg.inputUserName("weixl8")
    lg.inputPassword("test.1234")
    lg.closePage()
