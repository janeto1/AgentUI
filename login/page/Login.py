# -*- coding: utf-8 -*-
# @Time : 2024/4/15 19:25
# @Author : ruanyf1
import re

from setting import *
from utils.YamlParse import YamlParse as yp
from playwright.sync_api import Page, Locator, sync_playwright
from base.BasePage import BasePage, auto_check_errors
from login.page.ServiceApi import ServerApi
from utils.BaseTool import file_path
from utils.LoggerDecorator import UIlogging
import time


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
        # 重置URL
        try:
            self.page.goto("about:blank", wait_until="commit", timeout=500)
        except Exception as e:
            pass

        # 允许页面重定向
        self.page.goto(url, wait_until="commit", timeout=1000)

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
    def agent_login(self, userName: str, password: str, url: str) -> Page:
        """
        经纪人登录用户空间
        :param userName: 用户名
        :param password: 密码
        :param url: url
        :return:
        """
        # 从总部首页跳出
        for _ in range(3):
            try:
                self.open_page(url)
                if self.is_element_visible(".avatar-img"):
                    self.logout_home()
                break
            except Exception:
                time.sleep(0.3)

        # 执行登录
        self.open_page(url)
        self.input_user_name(userName)
        self.input_password(password)
        self.click_login_btn('登 录')
        self.close_login_popup(self.page, "Close")
        self.open_menu(self.page)
        # self.close_recommend_pop()
        return self.page

    @UIlogging
    def logout_home(self, ):
        """
        登出Home首页
        :return:
        """
        self.page.locator(".avatar-img").first.click()
        self.page.get_by_text("退出登录").click()

    @UIlogging
    def logout_manager(self, login_name: str, page: Page) -> None:
        """
        退出管理后台登录
        :return:
        """
        # page.get_by_role("menuitem", name=f"{login_name} ").locator("div").first.click(timeout=2000)
        # page.get_by_role("menuitem", name=f"{login_name} ").locator("div").first.hover()
        # logout_menu = page.get_by_role("menuitem", name="退出")
        # logout_menu.click()
        # confirm_button = page.get_by_role("button", name="确定")
        # confirm_button.click()

        # 新首页管理后台登出
        page.locator("header span").filter(has_text=re.compile(fr"^{login_name}$")).click()
        page.get_by_text("安全退出").click()
        page.get_by_role("button", name="确定").click()
        page.wait_for_timeout(1500)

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
            user_text = page.get_by_role("banner").get_by_text(f"{login_name}").nth(1)
            if user_text.is_visible() and user_text.count() > 0:
                user_text.click()

        # page.get_by_role("button", name=f"{login_name} ").click()
        page.get_by_text("安全退出").click()
        page.get_by_role("button", name="确定").click()
        page.wait_for_timeout(1500)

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
            acount_agent = self.api_employees_card(user, pwd, empNo)
        # 增加管理端账号
        acount_agent.update(MANAGE_INFO)
        return acount_agent

    @UIlogging
    def api_employees_card(self, user: str, pwd: str, empNo: str) -> dict:
        """
        跟进经纪人信息，查询一条线账号，房源列表查询接口，样例如下
        {
            "agentAcct": "rencx",
            "agentEmpNo": "1110486",
            "agentName": "任春旭",
            "agentPwd": "888888888888",
            "shopAcct": "yangtq1",
            "shopEmpNo": "1090566",
            "shopName": "杨天琪",
            "shopPwd": "99999999",
            "zjAcct": "wangting3",
            "zjEmpNo": "1085547",
            "zjName": "王婷",
            "zjPwd": "taiwu@uat.1234",
            "fzAcct": "liulang",
            "fzEmpNo": "1021693",
            "fzName": "刘浪",
            "fzPwd": "taiwu@uat.1234",
            "syzAcct": "heqx",
            "syzEmpNo": "1001856",
            "syzName": "何庆霞",
            "syzPwd": "taiwu@uat.1234"
        }

        :param user: 用户账号
        :param pwd: 用户密码
        :param empNo: 用户number
        :return:
        """
        api = ServerApi()
        token = api.login_system(acct=user, pwd=pwd)
        data = api.get_employees_card(token=token, empNo=empNo)
        result = dict()
        # 员工层级(0:职能;1:经纪人;2:店长;3:总监;4:副总;5:事业总;)
        emplevelDict = {1: 'agent', 2: 'shop', 3: 'zj', 4: 'fz', 5: 'syz'}
        try:
            if not data or not isinstance(data, list):
                return None
            for key, val in emplevelDict.items():
                for item in data:
                    if item['empLevel'] == key:
                        result[val + 'Acct'] = item['empAccount']
                        result[val + 'EmpNo'] = item['empNo']
                        result[val + 'Name'] = item['empName']
                        result[val + 'Pwd'] = DEFAULT_PWD
            return result
        except Exception as e:
            raise Exception(f"人事接口数据异常: {str(e)}")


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
