# -*- coding: utf-8 -*-
# @Time : 2026/7/23
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo
from setting import CUST_PHONE_FOLLOW
from utils.BaseTool import file_path

"""
客源跟进P1用例
"""

# 附件图片
image_path = file_path('property', 'data', 'upload.png')

# 跟进内容
FOLLOW_CONTENT = "经纪人-客源管理-我的私客-客源列表-跟进-邀约带看-上传附件1个"


@allure.feature("客源跟进用例")
class TestCustomerFollow(BaseTestCase):

    @pytest.mark.P1
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("经纪人-客源列表-跟进（邀约带看+附件）")
    @pytest.mark.parametrize("customer_sale_no",
                             [{"phone": CUST_PHONE_FOLLOW}], indirect=True)
    def test_agent_customer_follow(self, login,
                                   customer_sale_no,
                                   custSearch,
                                   custDetail,
                                   custEmployee: AgentInfo):
        """
        经纪人客源列表跟进（邀约带看+附件），并进入客源详情校验跟进记录
        :param login:
        :param custSearch:
        :param custDetail:
        :param custEmployee:
        :return:
        """
        # customer_no = "K0001406941"

        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(custEmployee.agentAcct, custEmployee.agentPwd, custEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, custEmployee.agentName, custEmployee.agentRole)

        with allure.step("- 客源管理-搜索客源"):
            custSearch.search_customer_byNo(customer_sale_no)

        with allure.step("- 客源列表-发起跟进（邀约带看+附件）"):
            custSearch.customer_search_follow_with_attachment(loginPage, FOLLOW_CONTENT, image_path)

        with allure.step("- 进入客源详情校验跟进记录"):
            detailPage = custSearch.choice_first_customer(loginPage, "agent")
            self.register_page_cleanup(detailPage)
            login.check_page(detailPage)

        with allure.step("- 校验跟进内容和邀约带看目的"):
            custDetail.open_follow_record_tab(detailPage)
            # 跟进数据异步回写，轮询等待跟进记录中出现跟进内容（最多约 15s）
            follow_content_loc = detailPage.get_by_text(FOLLOW_CONTENT).first
            try:
                follow_content_loc.wait_for(state="visible", timeout=15000)
            except Exception:
                assert False, f"跟进记录中未找到跟进内容：{FOLLOW_CONTENT}"
            assert detailPage.get_by_text("目的：邀约带看").first.is_visible(timeout=5000), (
                "跟进记录中未找到邀约带看目的"
            )

        with allure.step("- 校验附件预览"):
            custDetail.open_follow_attachment_preview(detailPage)
            assert custDetail.is_attachment_preview_open(detailPage), "附件预览窗口未打开，附件可能上传失败"
            custDetail.close_follow_attachment_preview(detailPage)

        with allure.step("- 关闭客源详情页并登出"):
            login.close_page(detailPage)
            login.logout_agent(custEmployee.agentName, loginPage)
