# -*- coding: utf-8 -*-
# @Time : 2026/7/23
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo
from utils.BaseTool import file_path

"""
房源跟进P1用例
"""

# 附件图片
image_path = file_path('property', 'data', 'upload.png')

# 跟进内容
FOLLOW_CONTENT = "房源管理-二手房源-我的房源-房源列表-跟进-理盘+附件测试"


@allure.feature("房源跟进用例")
class TestPropertyFollow(BaseTestCase):

    @pytest.mark.P1
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("经纪人-二手房源列表-跟进（理盘+附件）")
    def test_agent_property_follow(self, login,
                                   property_efftive_no,
                                   proSearch,
                                   proDetail,
                                   proEmployee: AgentInfo):
        """
        经纪人二手房源列表跟进（理盘+附件），并进入房源详情校验维护记录
        :param login:
        :param proSearch:
        :param proDetail:
        :param proEmployee:
        :return:
        """
        # property_efftive_no = "TWS2026080100010"

        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)

        with allure.step("- 房源管理-搜索房源"):
            proSearch.select_property_byNo(property_efftive_no, "买卖")

        with allure.step("- 房源列表-发起跟进（理盘+附件）"):
            proSearch.property_search_follow_with_attachment(loginPage, FOLLOW_CONTENT, image_path)

        with allure.step("- 进入房源详情校验维护记录"):
            detailPage = proSearch.choice_first_property()
            self.register_page_cleanup(detailPage)
            login.check_page(detailPage)

        with allure.step("- 校验跟进内容和理盘目的"):
            proDetail.open_follow_record_tab(detailPage)
            # 跟进数据异步回写，轮询等待维护记录中出现跟进内容（最多约 15s）
            follow_content_loc = detailPage.get_by_text(FOLLOW_CONTENT).first
            try:
                follow_content_loc.wait_for(state="visible", timeout=15000)
            except Exception:
                assert False, f"维护记录中未找到跟进内容：{FOLLOW_CONTENT}"
            assert detailPage.get_by_text("目的：理盘").first.is_visible(timeout=5000), (
                "维护记录中未找到理盘目的"
            )

        with allure.step("- 校验附件预览"):
            proDetail.open_follow_attachment_preview(detailPage)
            assert proDetail.is_attachment_preview_open(detailPage), "附件预览窗口未打开，附件可能上传失败"
            proDetail.close_follow_attachment_preview(detailPage)

        with allure.step("- 关闭房源详情页并登出"):
            login.close_page(detailPage)
            login.logout_agent(proEmployee.agentName, loginPage)
