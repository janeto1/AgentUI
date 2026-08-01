# -*- coding: utf-8 -*-
# @Time : 2026/7/23
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo

"""
房源拜访用例
"""


@allure.feature("房源拜访用例")
class TestPropertyVisit(BaseTestCase):

    @pytest.mark.P2
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("经纪人-房源详情-发起拜访")
    def test_agent_property_visit(self, login, property_efftive_no, proSearch, proDetail, proEmployee: AgentInfo):
        """
        经纪人发起房源拜访，填写拜访表单、发起验证、修改预约、校验拜访记录
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        # property_no = "TWS2026071600005"

        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)

        with allure.step("- 房源管理-搜索房源"):
            proSearch.select_property_byNo(property_efftive_no, "买卖")

        with allure.step("- 打开房源详情并发起拜访"):
            detailPage = proSearch.choice_first_property()
            self.register_page_cleanup(detailPage)
            login.check_page(detailPage)
            visitPage = proDetail.start_visit(detailPage)
            self.register_page_cleanup(visitPage)

        with allure.step("- 填写拜访表单"):
            proDetail.fill_visit_form(visitPage)

        with allure.step("- 发起验证并校验验证方式"):
            proDetail.start_visit_verify(visitPage)
            assert visitPage.get_by_text("短信链接").first.is_visible(timeout=5000), "拜访验证页未找到'短信链接'"
            assert visitPage.get_by_text("复制链接").first.is_visible(timeout=5000), "拜访验证页未找到'复制链接'"
            assert visitPage.get_by_text("扫码分享").first.is_visible(timeout=5000), "拜访验证页未找到'扫码分享'"
            proDetail.close_visit_verify_dialog(visitPage)

        with allure.step("- 修改预约"):
            proDetail.modify_visit_appointment(visitPage)

        with allure.step("- 关闭拜访表单"):
            login.close_page(visitPage)

        with allure.step("- 校验拜访记录"):
            proDetail.open_visit_record_tab(detailPage)
            # 拜访记录异步回写，轮询等待"待认定"状态出现（最多约 15s）
            visit_status_loc = detailPage.get_by_text("待认定").nth(1)
            try:
                visit_status_loc.wait_for(state="visible", timeout=15000)
            except Exception:
                assert False, "拜访记录中未找到'待认定'状态"
            visitDetailPage = proDetail.open_visit_detail(detailPage)
            self.register_page_cleanup(visitDetailPage)
            login.check_page(visitDetailPage)
            login.close_page(visitDetailPage)

        with allure.step("- 关闭房源详情页并登出"):
            login.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, loginPage)
