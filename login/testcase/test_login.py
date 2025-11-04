# -*- coding: utf-8 -*-
# @Time : 2024/4/20 16:18
# @Author : ruanyf1
import os
import pytest
import allure
from playwright.sync_api import expect
from login.page.Login import Login
from utils.YamlParse import YamlParse as yp
from utils.DataHanding import ifnull
from utils.BaseTool import file_path


@allure.feature("经纪人空间登录")
class TestLogin:

    @pytest.fixture(scope="class")
    def page(self, browser_chrome) -> None:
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
    def login(self, page):
        """
        初始化base对象
        :param page:
        :return:
        """
        return Login(page)

    # @pytest.fixture(scope="class", params=yp.read_yaml(file_path('login', 'data', 'DataLogin.yaml'), 'test_shop_login'))
    def case_shopLogin(self, request):
        """
        加载所有测试用例，并根据函数名返回
        :param request:
        :return:
        """
        print(1)
        pass
        # return request.param

    # @pytest.fixture(scope="class",
    #                 params=yp.read_yaml(file_path('login', 'data', 'DataLogin.yaml'), 'test_agent_login'))
    def case_agentLogin(self, request):
        """
        加载所有测试用例，并根据函数名返回
        :param request:
        :return:
        """
        pass
        # return request.param

    # @pytest.fixture(scope="class", params=yp.read_yaml(file_path('login', 'data', 'DataLogin.yaml'), 'test_login_fail'))
    def case_loginFail(self, request):
        """
        加载所有测试用例，并根据函数名返回
        :param request:
        :return:
        """
        pass
        # return request.param

    @pytest.mark.skip
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长登录系统")
    def test_shop_login(self, page, login, case_shopLogin) -> None:
        """
        登录测试
        :param login:
        :param test_case:
        :return:
        """
        login.open_page("https://testagent.taiwu.com/")
        param = case_shopLogin['data']
        expectTitle = case_shopLogin['expect']['title']
        login.input_user_name(param['userName'])
        login.input_password(param['passWord'])
        login.click_login_btn('立即登录')
        login.close_resposiblity_pop()
        expect(login.get_login_success_flag()).to_contain_text(expectTitle)
        login.logout_agent(page)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人登录系统")
    def test_agent_login(self, page, login, case_agentLogin) -> None:
        """
        登录测试
        :param login:
        :param test_case:
        :return:
        """
        login.open_page("https://testagent.taiwu.com/")
        param = case_agentLogin['data']
        expectTitle = case_agentLogin['expect']['title']
        login.input_user_name(param['userName'])
        login.input_password(param['passWord'])
        login.click_login_btn('立即登录')
        expect(login.get_login_success_flag()).to_contain_text(expectTitle)
        login.logout_agent(page)

    @pytest.mark.skip
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("域账号密码为空测试")
    def test_login_fail(self, page, login, case_loginFail) -> None:
        """
        登录失败异常提示
        :return:
        """
        login.open_page("https://testagent.taiwu.com/")
        param = case_loginFail['data']
        expectTitle = case_loginFail['expect']['title']
        login.input_user_name(ifnull(param.get('userName'), 'str'))
        login.input_password(ifnull(param.get('passWord'), 'str'))
        login.click_login_btn('立即登录')
        expect(login.get_login_err_msg()).to_contain_text(expectTitle)


if __name__ == '__main__':
    pytest.main([])
