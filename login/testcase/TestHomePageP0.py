# -*- coding: utf-8 -*-
# @Time : 2025/9/4
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo
from setting import HOME_ENV_URL

"""
首页P0检查
经纪人空间：
    功能菜单：白板（日、周、年、月、贴灯、自定义）、业绩、商机、权益、责任、档案、考勤、积分、行程、业绩排行、公告、新闻
    角色：经纪人、店长
    
管理后台：
    功能菜单：白板（日、周、年、月、贴灯、自定义）、业绩、商机、权益、责任、档案、考勤、积分、行程、业绩排行、公告、新闻
    角色：总监
"""


@allure.feature("首页P0用例检查")
class TestHomePageP0:

    @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人首页白板用例检查")
    @pytest.mark.run(order=1)
    def test_agent_write_board(self,
                               login,
                               homePage,
                               proEmployee: AgentInfo) -> None:
        """
        检查首页P0用例
        :param login:
        :param homePage:
        :return:
        """
        with allure.step("1.登录打开首页"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, HOME_ENV_URL)
            login.check_page(loginPage)

        with allure.step("2.检查自定义白板"):
            homePage.write_board(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("3.检查月白板"):
            homePage.write_board(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("4.检查周（贴灯）白板"):
            homePage.write_board(loginPage, "周(贴灯)")
            login.check_page(loginPage)

        with allure.step("5.检查周白板"):
            homePage.write_board(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("6.检查首页TAB-业绩"):
            homePage.home_keyword_exact(loginPage, "业绩")
            login.check_page(loginPage)

        with allure.step("7.检查首页TAB-商机"):
            homePage.home_keyword_match(loginPage, "商机")
            login.check_page(loginPage)

        with allure.step("8.检查首页TAB-权益"):
            homePage.home_keyword_exact(loginPage, "权益")
            login.check_page(loginPage)

        with allure.step("9.检查首页TAB-责任"):
            homePage.home_keyword_exact(loginPage, "责任")
            login.check_page(loginPage)

        with allure.step("10.检查首页个人档案"):
            personPage = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(personPage)
            login.close_page(personPage)

        with allure.step("11.检查首页考勤"):
            attendancePage = homePage.home_newpage(loginPage, "查看")
            login.check_page(attendancePage)
            login.close_page(attendancePage)

        with allure.step("12.检查积分"):
            pointPage = homePage.home_newpage_match(loginPage, "积分")
            login.check_page(pointPage)
            login.close_page(pointPage)

        with allure.step("13.编辑行程"):
            homePage.home_keyword_exact(loginPage, "编辑")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("14.检查查看行程"):
            homePage.home_keyword_exact(loginPage, "行程")
            login.check_page(loginPage)

        with allure.step("15.检查首产出"):
            homePage.home_keyword_exact(loginPage, "产出")
            login.check_page(loginPage)

        with allure.step("16.检查公告"):
            homePage.home_keyword_exact(loginPage, "公告")
            gonggaoPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggaoPage)
            login.close_page(gonggaoPage)

        with allure.step("17.检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwenPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwenPage)
            login.close_page(xinwenPage)

        with allure.step("18.业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长首页白板用例检查")
    @pytest.mark.run(order=1)
    def test_shop_write_board(self,
                              login,
                              homePage,
                              proEmployee: AgentInfo) -> None:
        """
        检查首页P0用例
        :param login:
        :param homePage:
        :return:
        """
        with allure.step("1.登录打开首页"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, HOME_ENV_URL)
            homePage.close_popup(loginPage, "Close")
            homePage.close_duty_popup(loginPage)  # 关闭值班
            login.check_page(loginPage)

        with allure.step("2.检查自定义白板"):
            homePage.write_board(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("3.检查月白板"):
            homePage.write_board(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("4.检查周（贴灯）白板"):
            homePage.write_board(loginPage, "周(贴灯)")
            login.check_page(loginPage)

        with allure.step("5.检查周白板"):
            homePage.write_board(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("6.检查首页TAB-业绩"):
            homePage.home_keyword_exact(loginPage, "业绩")
            login.check_page(loginPage)

        with allure.step("7.检查首页TAB-商机"):
            homePage.home_keyword_exact(loginPage, "商机")
            login.check_page(loginPage)

        with allure.step("8.检查首页TAB-权益"):
            homePage.home_keyword_exact(loginPage, "权益")
            login.check_page(loginPage)

        with allure.step("9.检查首页TAB-责任"):
            homePage.home_keyword_exact(loginPage, "责任")
            login.check_page(loginPage)

        with allure.step("10.检查首页个人档案"):
            personPage = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(personPage)
            login.close_page(personPage)

        with allure.step("11.检查首页考勤"):
            attendancePage = homePage.home_newpage(loginPage, "查看")
            login.check_page(attendancePage)
            login.close_page(attendancePage)

        with allure.step("12.编辑行程"):
            homePage.home_keyword_exact(loginPage, "编辑")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("13.检查下属行程"):
            homePage.home_keyword_exact(loginPage, "检查")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("14.检查查看行程"):
            homePage.home_keyword_exact(loginPage, "行程")
            login.check_page(loginPage)

        with allure.step("15.检查公告"):
            homePage.home_keyword_exact(loginPage, "公告")
            gonggaoPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggaoPage)
            login.close_page(gonggaoPage)

        with allure.step("16.检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwenPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwenPage)
            login.close_page(xinwenPage)

        with allure.step("17.业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监首页白板用例检查")
    @pytest.mark.run(order=1)
    def test_zj_write_board(self,
                            login,
                            homePage,
                            proEmployee: AgentInfo) -> None:
        """
        检查首页P0用例
        :param login:
        :param homePage:
        :return:
        """
        with allure.step("1.登录打开首页"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, HOME_ENV_URL)
            homePage.close_popup(loginPage, "Close")
            homePage.close_duty_popup(loginPage)  # 关闭值班
            login.check_page(loginPage)

        with allure.step("2.检查自定义白板"):
            homePage.write_board_manager(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("3.检查月白板"):
            homePage.write_board_manager(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("4.检查周白板"):
            homePage.write_board_manager_match(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("5.总监-店组下钻"):
            homePage.home_group_board(loginPage)
            login.check_page(loginPage)

        with allure.step("6.检查首页TAB-业绩"):
            homePage.home_keyword_exact(loginPage, "业绩")
            login.check_page(loginPage)

        with allure.step("7.检查首页TAB-人员"):
            homePage.home_keyword_exact(loginPage, "人员")
            login.check_page(loginPage)

        with allure.step("8.检查首页TAB-责任"):
            homePage.home_keyword_exact(loginPage, "责任")
            login.check_page(loginPage)

        with allure.step("9.检查首页个人档案"):
            personPage = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(personPage)
            login.close_page(personPage)

        with allure.step("10.检查首页考勤"):
            attendancePage = homePage.home_newpage(loginPage, "查看")
            login.check_page(attendancePage)
            login.close_page(attendancePage)

        with allure.step("11.编辑行程"):
            homePage.home_keyword_exact(loginPage, "编辑")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("12.检查下属行程"):
            homePage.home_keyword_exact(loginPage, "检查")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("13.检查查看行程"):
            homePage.home_keyword_exact(loginPage, "行程")
            login.check_page(loginPage)

        with allure.step("14.检查公告"):
            homePage.home_keyword_exact(loginPage, "公告")
            gonggaoPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggaoPage)
            login.close_page(gonggaoPage)

        with allure.step("15.检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwenPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwenPage)
            login.close_page(xinwenPage)

        with allure.step("16.业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        login.logout_manager(proEmployee.zjName, loginPage)
