# -*- coding: utf-8 -*-
# @Time : 2024/4/15 19:25
# @Author : ruanyf1
import re

from setting import *
from playwright.sync_api import Page, Locator, sync_playwright
from base.BasePage import BasePage, auto_check_errors
from utils.LoggerDecorator import UIlogging


class Login(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def open_page(self, url: str) -> None:
        """
        打开登录页面
        :param url:
        :return:
        """
        # 清除登录态，确保下次访问进入登录页而非被自动重定向
        try:
            self.page.context.clear_cookies()
            self.page.evaluate("localStorage.clear()")
            self.page.evaluate("sessionStorage.clear()")
        except Exception:
            pass

        # 先跳转到空白页，卸载旧页面的 ServiceWorker/WebSocket/JS 状态，再导航到目标 URL
        # 避免多次登录后跨域导航卡死
        try:
            self.page.goto("about:blank", wait_until="domcontentloaded", timeout=5000)
        except Exception:
            pass

        self.page.goto(url, wait_until="domcontentloaded", timeout=5000)
        # 存在未登出情况，再次退出重新登录
        self.close_logout_popup(self.page)
        # 老总部首页
        logout_buttons = self.page.locator("//div[@class='tw-account-right']")
        self.logout_home(url, logout_buttons)
        # 新总部首页
        logout_buttons_new = self.page.get_by_role("banner").locator("svg")
        self.logout_home(url, logout_buttons_new)

    @UIlogging
    def input_user_name(self, user: str) -> None:
        """
        输入用户名
        :param user:
        :return:
        """
        loc = self.page.get_by_placeholder("请输入公司账号")
        loc.click()
        loc.fill(user)

    @UIlogging
    def input_password(self, password: str) -> None:
        """
        输入密码
        :param password:
        :return:
        """
        loc = self.page.get_by_placeholder("请输入登录密码")
        loc.click()
        loc.fill(password)

    @UIlogging
    def click_login_btn(self, btnName: str) -> None:
        """
        点击登录按钮
        :return:
        """
        self.page.get_by_role("button", name=btnName).click()

    @UIlogging
    def close_resposiblity_pop(self, ) -> None:
        """
        关闭责任盘弹框
        :return:
        """
        try:
            loc = self.page.wait_for_selector("xpath=//span[text()='责任盘待分配提醒']/following-sibling::button",
                                              state="attached",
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
            loc = self.page.wait_for_selector('text="跳过"', timeout=1000)
            loc.click()
        except Exception:
            print("2秒找不到推广弹框继续执行")

    @UIlogging
    def close_recommend_pop(self, ) -> None:
        """
        关闭首页主推盘
        :return:
        """
        try:
            loc = self.page.get_by_text("跳过")
            if loc:
                loc.click()
        except Exception:
            print("2秒找不到推广弹框继续执行")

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
        self.click_login_btn('立即登录')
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
        self.click_login_btn('立即登录')
        self.close_pop_win()

    @UIlogging
    @auto_check_errors(check_type="strict")
    def agent_login(self, userName: str, password: str, role: str) -> Page:
        """
        统一登录
        :param role: 角色编号 ml: 幕僚 ,agent: 经纪人, shop: 店长, zj: 总监, fz: 副总, syz: 事业总
        :param userName:
        :param password:
        :param url:
        :return:
        """
        # 执行登录
        self.open_page(HOME_ENV_URL)
        self.input_user_name(userName)
        self.input_password(password)
        self.click_login_btn('登 录')
        # self.close_login_popup(self.page, "Close")
        self.close_home_popup_by_role(self.page, role)
        self.open_menu(self.page)
        # self.close_recommend_pop()
        return self.page

    @UIlogging
    def logout_home(self, url: str, locator: Locator):
        """
        登出Home首页
        :return:
        """
        try:
            locator.wait_for(state="visible", timeout=1000)
            if locator.is_enabled() and locator.count() > 0:
                locator.first.click()
                self.page.get_by_text("退出登录").click()
                self.page.goto(url, wait_until="domcontentloaded", timeout=60000)
        except Exception:
            # 元素不存在或超时，说明没有未登出情况，继续正常流程
            pass

    @UIlogging
    def logout_manager(self, login_name: str, page: Page) -> None:
        """
        退出管理后台登录
        :return:
        """
        # 新首页管理后台登出
        # page.locator("header span").filter(has_text=re.compile(fr"^{login_name}$")).click()
        # page.get_by_text("安全退出").click()
        # page.get_by_role("button", name="确定").click()

        page.locator(".el-avatar-header").click()
        page.get_by_text("安全退出", exact=True).click()
        page.get_by_role("button", name="确定").click()

        page.wait_for_timeout(1000)

    @UIlogging
    def logout_agent(self, login_name: str, page: Page) -> None:
        """
        当前页面句柄退出经纪人空间
        :return:
        """
        user_button = page.get_by_role("button", name=f"{login_name} ")
        if user_button.is_visible() and user_button.count() > 0:
            user_button.click()
        else:
            # 兼容新首页
            user_text = page.locator(f"xpath=//span[text()='{login_name}']/following-sibling::i")
            if user_text.is_visible():
                user_text.click()

        page.get_by_text("安全退出").click()
        page.get_by_role("button", name="确定").click()
        page.wait_for_timeout(1000)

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

    def debug_pause(self, ):
        """
        页面调试使用
        :return:
        """
        self.page.pause()

    @UIlogging
    def load_employees_card(self, user: str, pwd: str, empNo: str) -> dict:
        """
        获取经纪人信息
        :param user:
        :param pwd:
        :param empNo:
        :param run_type: 0 一条线、1 指定账号
        :return:
        """
        acount_agent = dict()
        if RUN_TYPE == 1:
            acount_agent = AGENT_INFO
        else:
            # 调用接口获取员工信息
            acount_agent = self.api_employees_card(user, pwd, empNo, MANAGE_INFO)
        return acount_agent

    # @UIlogging
    # def api_employees_card(self, user: str, pwd: str, empNo: str, manage_info: dict) -> dict:
    #     """
    #     登录信息集合
    #     :param user: 业务员账号
    #     :param pwd:  业务员密码
    #     :param empNo: 业务员工号
    #     :param manage_info: 幕僚账号
    #     :return:
    #     """
    #     api = ServerApi()
    #     token = api.login_system(acct=user, pwd=pwd)
    #     data = api.get_employees_card(token=token, empNo=empNo)
    #     result = dict()
    #     # 员工层级(0:职能;1:经纪人;2:店长;3:总监;4:副总;5:事业总;)
    #     emplevelDict = {1: 'agent', 2: 'shop', 3: 'zj', 4: 'fz', 5: 'syz'}
    #     try:
    #         if not data or not isinstance(data, list):
    #             return None
    #         for key, val in emplevelDict.items():
    #             for item in data:
    #                 if item['empLevel'] == key:
    #                     result[val + 'Role'] = val
    #                     result[val + 'Acct'] = item['empAccount']
    #                     result[val + 'EmpNo'] = item['empNo']
    #                     result[val + 'Name'] = item['empName']
    #                     result[val + 'Pwd'] = DEFAULT_PWD
    #         # 扩展幕僚账号
    #         result.update(manage_info)
    #         result['mlPwd'] = DEFAULT_PWD
    #
    #         return result
    #     except Exception as e:
    #         raise Exception(f"人事接口数据异常: {str(e)}")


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
