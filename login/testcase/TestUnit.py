import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo


@allure.feature("业务首页工作台")
class TestAgentHomePageP0(BaseTestCase):

    # @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页中间模块检查")
    def test_zj_home_middle_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param pro_zj:
        :return:
        """

        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)
            homePage.manager_locator_home_page(loginPage, role)

        with allure.step("- 登录检查首次加载页面"):
            login.check_page(loginPage)

        with allure.step("- 白板-日"):
            homePage.home_keyword_exact(loginPage, "白板")
            login.check_page(loginPage)

        # with allure.step("- 白板-自定义"):
        #     homePage.write_board_manager_new(loginPage, "自定义")
        #     login.check_page(loginPage)
        #
        # with allure.step("- 白板-月"):
        #     homePage.write_board_manager_new(loginPage, "月")
        #     login.check_page(loginPage)
        #
        # with allure.step("- 白板-周"):
        #     homePage.write_board_manager_match_new(loginPage, "周")
        #     login.check_page(loginPage)

        with allure.step("- 总监-店组下钻"):
            groupcnt = homePage.home_group_board(loginPage)
            login.check_page(loginPage)
        with allure.step("- 检查核心数统计"):
            assert groupcnt ==0, f"白板总监下店组数量不足2个{groupcnt}"
        # with allure.step("- 检查人资数据"):
        #     homePage.home_keyword_exact(loginPage, "人资数据")
        #     login.check_page(loginPage)
        #
        # with allure.step("- 新媒体"):
        #     homePage.get_text_by_index(loginPage, '新媒体')
        #     login.check_page(loginPage)
        #
        # with allure.step("- 团队数据"):
        #     homePage.home_keyword_exact(loginPage, "团队数据")
        #     login.check_page(loginPage)
        #
        # with allure.step("- 团队数据-人员盘点"):
        #     existDept = homePage.mannager_select_dept(loginPage, "middle")
        #     if existDept:
        #         has_emploc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
        #         has_empflag = homePage.is_element_visible(has_emploc)
        #         if has_empflag:
        #             pandian_page = homePage.home_newpage_locator(loginPage, has_emploc)
        #             login.check_page(pandian_page)
        #             login.close_page(pandian_page)
        #
        # with allure.step("- 检查团队战报-更多"):
        #     homePage.home_keyword_exact(loginPage, "每日必做")
        #     zhanBao_page = homePage.home_newpage(loginPage, "更多")
        #     login.check_page(zhanBao_page)
        #     login.close_page(zhanBao_page)
        #
        # with allure.step("- 检查必看好房"):
        #     homePage.home_keyword_match(loginPage, "必看好房入")
        #     login.check_page(loginPage)
        #
        # with allure.step("- 检查首页个人档案"):
        #     person_page = homePage.home_newpage(loginPage, "查看档案")
        #     login.check_page(person_page)
        #     login.close_page(person_page)
        #
        # with allure.step("- 业绩排名检查"):
        #     homePage.home_keyword_match(loginPage, "业绩排名")
        #     login.check_page(loginPage)
        #     login.close_popup(loginPage, "Close")
        #
        # with allure.step("- 检查考勤"):
        #     homePage.get_personal_information(loginPage, proEmployee.zjName)
        #     attendance_page = homePage.home_newpage(loginPage, "考勤")
        #     login.check_page(attendance_page)
        #     login.close_page(attendance_page)
        #
        # with allure.step("- 检查公告"):
        #     homePage.select_by_role(loginPage, "button", "消息")
        #     gonggao_page = homePage.home_newpage(loginPage, "查看全部")
        #     login.check_page(gonggao_page)
        #     login.close_page(gonggao_page)
        #
        # with allure.step("- 检查新闻"):
        #     homePage.home_keyword_exact(loginPage, "新闻")
        #     xinwen_page = homePage.home_newpage(loginPage, "查看全部")
        #     login.check_page(xinwen_page)
        #     login.close_page(xinwen_page)

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)
