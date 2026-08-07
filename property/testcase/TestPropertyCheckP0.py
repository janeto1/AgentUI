# -*- coding: utf-8 -*-
# @Time : 2025/9/2
# @Author : ruanyf1
import re

import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo

"""
房源P0检查
"""


@allure.feature("房源P0用例检查")
class TestPropertyCheckP0(BaseTestCase):

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-二手房源列表P0用例")
    def test_agent_property_search(self, login, proSearch, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_agent:
        :return:
        """
        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_popup_cleanup(loginPage)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)

        with allure.step("- 检查上架房源"):
            proSearch.navigate_to_property_management(loginPage)
            login.select_by_role(loginPage, "menuitem", "上架房源")
            login.check_page(loginPage)

        with allure.step("- 检查房源任务"):
            login.select_by_text(loginPage, "房源任务")
            login.select_by_role(loginPage, "menuitem", "任务跟踪")
            login.check_page(loginPage)

        with allure.step("- 检查房源任务-买卖"):
            login.select_by_role(loginPage, "tab", "买卖")
            login.check_page(loginPage)

        with allure.step("- 检查房源任务-出租"):
            login.select_by_role(loginPage, "tab", "租赁")
            login.check_page(loginPage)

        with allure.step("- 检查房源任务-开发"):
            login.select_by_role(loginPage, "tab", "开发")
            login.check_page(loginPage)

        with allure.step("- 检查二手-我的房源"):
            proSearch.navigate_to_property_management(loginPage)
            login.check_page(loginPage)

        # 没有房源数据，不进行拨打跟进
        has_pro = proSearch.has_propery_data(loginPage)
        if has_pro:
            with allure.step("- 检查二手-我的房源-列表跟进-拨打跟进"):
                phoneNum, times_exhausted = proSearch.property_search_follow()
                if times_exhausted:
                    # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                    assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
                else:
                    # 正常获取明文号码，进行功能验证
                    assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"

        with allure.step("- 检查二手-部门房源"):
            proSearch.select_property_list(0, "部门房源")
            login.check_page(loginPage)

        with allure.step("- 检查二手-全部房源"):
            proSearch.select_property_list(0, "全部房源")
            login.check_page(loginPage)

        with allure.step("- 检查二手-共享池"):
            proSearch.select_property_list(0, "共享池")
            login.check_page(loginPage)

        with allure.step("- 检查租赁-我的房源"):
            login.select_by_text(loginPage, "租赁房源")
            proSearch.select_property_list(1, "我的房源")
            login.check_page(loginPage)

        # 没有房源数据，不进行拨打跟进
        has_pro = proSearch.has_propery_data(loginPage)
        if has_pro:
            with allure.step("- 检查租赁-我的房源-列表跟进-拨打跟进"):
                phoneNum, times_exhausted = proSearch.property_search_follow()
                if times_exhausted:
                    # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                    assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
                else:
                    # 正常获取明文号码，进行功能验证
                    assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"

        with allure.step("- 检查租赁-部门房源"):
            proSearch.select_property_list(1, "部门房源")
            login.check_page(loginPage)

        with allure.step("- 检查租赁-全部房源"):
            proSearch.select_property_list(1, "全部房源")
            login.check_page(loginPage)

        with allure.step("- 检查租赁-共享池"):
            proSearch.select_property_list(1, "共享池")
            login.check_page(loginPage)

        with allure.step("- 经纪人登出"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-二手房源详情-房源维护")
    def test_agent_property_detail(self, login, proSearch, proDetail, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_agent:
        :return:
        """
        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)

        with allure.step("- 检查二手-选择我的房源第一套房源"):
            proSearch.navigate_to_property_management(loginPage)
            # proSearch.select_property_byNo('TWS2026072100017', "买卖")
            # 列表判空：无数据直接跳过房源详情后续用例，避免点击报错
            if not proSearch.has_propery_data(loginPage):
                pytest.skip("二手-我的房源列表无数据，跳过房源详情用例")
            yanzhen = proSearch.property_has_label(loginPage, "已验真")
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        if not yanzhen:
            with allure.step("- 检查二手-我的房源详情-房源维护-申请验真"):
                login.select_by_text(proDetailPage, "申请验真")
                login.check_page(proDetailPage)
                login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-申请挂牌委托"):
            login.select_by_text(proDetailPage, "申请挂牌委托")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-申请VIP委托"):
            login.select_by_text(proDetailPage, "申请VIP委托")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-申请实勘"):
            login.select_by_text(proDetailPage, "实勘管理")
            login.check_page(proDetailPage)
            has_pic = proDetail.property_survey_menu(proDetailPage)
            if has_pic:
                shikanPage = login.open_newpage_by_role(proDetailPage, "button", "预约实勘")
                login.check_page(shikanPage)
                login.close_page(shikanPage)
            else:
                login.select_by_role(proDetailPage, "button", "申请变更")
                login.check_page(proDetailPage)
                proDetail.close_survey_change_dialog(proDetailPage)

        # 验证重构20260721
        # if not yanzhen:
        #     with allure.step("- 检查二手-我的房源详情-房源维护-申请实勘"):
        #         login.select_by_text(proDetailPage, "实勘管理")
        #         login.check_page(proDetailPage)
        #         has_pic = proDetail.property_survey_menu(proDetailPage)
        #         if has_pic:
        #             login.select_by_role(proDetailPage, "button", "预约实勘")
        #             login.check_page(proDetailPage)
        #             login.close_popup(proDetailPage, "Close")
        #         else:
        #             login.select_by_role(proDetailPage, "button", "申请变更")
        #             login.check_page(proDetailPage)
        #             login.close_popup(proDetailPage, "Close")
        if yanzhen:
            # with allure.step("- 检查二手-我的房源详情-房源维护-申请实勘"):
            #     login.select_by_text(proDetailPage, "实勘管理")
            #     login.check_page(proDetailPage)
            #     has_pic = proDetail.property_survey_menu(proDetailPage)
            #     if has_pic:
            #         shikanPage = login.open_newpage_by_role(proDetailPage, "button", "预约实勘")
            #         login.check_page(shikanPage)
            #         login.close_page(shikanPage)
            #     else:
            #         login.select_by_role(proDetailPage, "button", "申请变更")
            #         login.check_page(proDetailPage)
            #         proDetail.close_survey_change_dialog(proDetailPage)

            with allure.step("- 检查二手-我的房源详情-房源维护-房屋核验"):
                login.select_by_text(proDetailPage, "房源维护")
                proDetail.property_weihu_menu(proDetailPage, "房屋核验")
                login.check_page(proDetailPage)
                login.close_popup(proDetailPage, "Close")

            with allure.step("- 检查二手-我的房源详情-房源维护-钥匙管理"):
                login.select_by_text(proDetailPage, "房源维护")
                proDetail.property_weihu_menu(proDetailPage, '钥匙管理')
                login.check_page(proDetailPage)
                login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-申请下架"):
            login.select_by_text(proDetailPage, "房源维护")
            downPage = login.open_newpage_by_text(proDetailPage, "申请下架")
            login.check_page(downPage)
            login.close_page(downPage)

        with allure.step("- 检查二手-我的房源详情-房源维护-售价调整"):
            pricePage = login.open_newpage_by_text(proDetailPage, "售价调整")
            login.check_page(pricePage)
            login.close_page(pricePage)

        with allure.step("- 检查二手-我的房源详情-房源维护-出售信息维护"):
            proDetail.property_weihu_menu(proDetailPage, '出售信息维护')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-交易条件维护"):
            login.select_by_text(proDetailPage, "交易条件维护")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "取消")

        with allure.step("- 检查二手-我的房源详情-房源维护-产权背景维护"):
            proDetail.property_weihu_menu(proDetailPage, '产权背景维护')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-证件材料管理"):
            login.select_by_text(proDetailPage, '证件材料管理')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "关闭")

        with allure.step("- 检查二手-我的房源详情-房源维护-房源电话管理"):
            login.select_by_text(proDetailPage, '房源电话管理')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "关闭")

        with allure.step("- 检查二手-我的房源详情-房源维护-带看要求管理"):
            login.select_by_text(proDetailPage, "房源维护")
            login.select_by_text(proDetailPage, '带看要求管理')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "取消")

        # with allure.step("- 检查二手-我的房源详情-房源维护-带看要求管理"):
        #     proDetail.property_weihu_menu(proDetailPage, '改盘')
        #     login.check_page(proDetailPage)
        #     login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-带看要求管理"):
            login.select_by_text(proDetailPage, '业主信息维护')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-放公"):
            login.select_by_text(proDetailPage, "房源维护")
            proDetail.property_weihu_menu(proDetailPage, 'PASS/放公')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-太屋网业主权限"):
            proDetail.select_by_text(proDetailPage, '太屋网业主权限')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护-必看好房"):
            login.select_by_text(proDetailPage, "房源维护")
            proDetail.property_weihu_menu(proDetailPage, '必看好房')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 经纪人登出"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-租赁房源详情-房源维护")
    def test_agent_rent_detail(self, login, proSearch, proDetail, proEmployee: AgentInfo):
        """
        租赁房源P0用例检查
        :param pro_agent:
        :return:
        """
        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)

        with allure.step("- 检查租赁-选择我的房源第一套房源"):
            proSearch.navigate_to_property_management(loginPage)
            login.wait_for_page(loginPage, timeout=1000)
            login.select_by_text(loginPage, "租赁房源")
            proSearch.select_rent_property_list(loginPage, 1, "我的房源")
            # proSearch.select_property_byNo('TWZ2026040600006', "租赁")
            # 列表判空：无数据直接跳过房源详情后续用例，避免点击报错
            if not proSearch.has_propery_data(loginPage):
                pytest.skip("租赁-我的房源列表无数据，跳过房源详情用例")
            yanzhen = proSearch.property_has_label(loginPage, "已验真")
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        if not yanzhen:
            with allure.step("- 检查租赁-我的房源详情-房源维护-申请验真"):
                login.select_by_text(proDetailPage, "申请验真")
                login.check_page(proDetailPage)
                login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-申请挂牌委托"):
            login.select_by_text(proDetailPage, "申请挂牌委托")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-申请VIP委托"):
            login.select_by_text(proDetailPage, "申请VIP委托")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-房屋核验"):
            proDetail.property_weihu_menu(proDetailPage, '房屋核验')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "关闭")

        # if yanzhen:
        with allure.step("- 检查租赁-我的房源详情-房源维护-照片管理"):
            proDetail.property_weihu_menu(proDetailPage, "照片管理")
            picturePage = login.open_newpage_by_role(proDetailPage, "button", "申请")
            login.check_page(picturePage)
            login.close_page(picturePage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-钥匙管理"):
            proDetail.property_weihu_menu(proDetailPage, '钥匙管理')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-申请下架"):
            login.select_by_text(proDetailPage, "房源维护")
            downPage = login.open_newpage_by_text(proDetailPage, "申请下架")
            login.check_page(downPage)
            login.close_page(downPage)

        with allure.step("- 检查租赁-我的房源详情-房源维护-出租类型变更"):
            typeChangePage = login.open_newpage_by_text(proDetailPage, "出租类型变更")
            login.check_page(typeChangePage)
            login.close_page(typeChangePage)

        with allure.step("- 检查租赁-我的房源详情-房源维护-租金调整"):
            login.select_by_text(proDetailPage, "租金调整")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "取消")

        with allure.step("- 检查租赁-我的房源详情-房源维护-出租信息维护"):
            proDetail.property_weihu_menu(proDetailPage, '出租信息维护')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-房源等级修改"):
            login.select_by_text(proDetailPage, "房源等级修改")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-房源电话管理"):
            login.select_by_text(proDetailPage, '房源电话管理')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "关闭")

        with allure.step("- 检查租赁-我的房源详情-房源维护-放公"):
            login.select_by_text(proDetailPage, "房源维护")
            proDetail.property_weihu_menu(proDetailPage, 'PASS/放公')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护-官网账号权限"):
            proDetail.select_by_text(proDetailPage, '太屋网业主权限')
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 经纪人登出"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-二手房源详情P0用例")
    def test_shop_ershou_property_detail(self, login, proSearch, proDetail, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_agent:
        :return:
        """
        with allure.step("- 店长登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.shopName, proEmployee.shopRole)

        with allure.step("- 检查二手-选择我的房源第一套房源"):
            proSearch.navigate_to_property_management(loginPage)
            # 列表判空：无数据直接跳过房源详情后续用例，避免点击报错
            if not proSearch.has_propery_data(loginPage):
                pytest.skip("二手-我的房源列表无数据，跳过房源详情用例")
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-跟进记录"):
            login.select_by_role(proDetailPage, "tab", "维护记录")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-拜访"):
            login.select_by_role(proDetailPage, "radio", "拜访")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-空看"):
            login.select_by_role(proDetailPage, "radio", "空看")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-意向"):
            login.select_by_role(proDetailPage, "radio", "意向")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-同业动态"):
            login.select_by_role(proDetailPage, "tab", "同业动态")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-理盘"):
            login.select_by_text(proDetailPage, "理盘")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-维护度"):
            maintancePage = login.open_newpage_by_text(proDetailPage, "维护度")
            login.check_page(maintancePage)
            login.close_page(maintancePage)

        with allure.step("- 检查二手-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-房源详情-拨打跟进"):
            phoneNum, times_exhausted = proDetail.properyty_detail_follow(proDetailPage)
            if times_exhausted:
                # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
            else:
                # 正常获取明文号码，进行功能验证
                assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"

        with allure.step("- 检查二手-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 店长登出"):
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-租赁房源详情P0用例")
    def test_shop_rent_property_detail(self, login, proSearch, proDetail, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_shop:      
        :return:
        """
        with allure.step("- 店长登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.shopName, proEmployee.shopRole)

        with allure.step("- 检查租赁-选择我的房源第一套房源"):
            proSearch.navigate_to_property_management(loginPage)
            login.wait_for_page(loginPage, timeout=1000)
            login.select_by_text(loginPage, "租赁房源")
            proSearch.select_rent_property_list(loginPage, 1, "我的房源")
            # 列表判空：无数据直接跳过房源详情后续用例，避免点击报错
            if not proSearch.has_propery_data(loginPage):
                pytest.skip("租赁-我的房源列表无数据，跳过房源详情用例")
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-跟进"):
            login.select_by_role(proDetailPage, "tab", "维护记录")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-房源详情-拨打跟进"):
            phoneNum, times_exhausted = proDetail.properyty_detail_follow(proDetailPage)
            if times_exhausted:
                # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
            else:
                # 正常获取明文号码，进行功能验证
                assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"

        with allure.step("- 检查租赁-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 店长登出"):
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-二手房源列表P0用例")
    def test_zj_property_search(self, login, homePage, proSearch, proEmployee: AgentInfo):
        """
        总监二手房源P0用例检查
        :param pro_zj:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            role = proEmployee.zjRole
            self.register_popup_cleanup(loginPage)
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)

        with allure.step("- 检查二手房源列表"):
            homePage.manager_locator_home_page(loginPage, role)
            proSearch.navigate_to_property_management(loginPage, exact=False)
            login.select_by_role(loginPage, "menuitem", "房源列表")
            login.check_page(loginPage)

        with allure.step("- 检查二手房源列表-列表跟进-拨打跟进"):
            proSearch.property_search_follow_manager()

        with allure.step("- 检查租赁房源列表"):
            proSearch.select_by_text(loginPage, "租赁房源")
            login.check_page(loginPage)

        with allure.step("- 检查租赁房源列表-列表跟进-拨打跟进"):
            proSearch.property_search_follow_manager()

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-二手房源详情P0用例")
    def test_zj_ershou_property_detail(self, login, homePage, proSearch, proDetail, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_zj:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)

        with allure.step("- 检查二手-选择我的房源第一套房源"):
            homePage.manager_locator_home_page(loginPage, role)
            proSearch.navigate_to_property_management(loginPage, exact=False)
            login.select_by_role(loginPage, "menuitem", "房源列表")
            proSearch.select_by_text(loginPage, "二手房源", False)
            proSearch.select_sale_property_list(loginPage)
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-拜访"):
            login.select_by_role(proDetailPage, "radio", "拜访")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-空看"):
            login.select_by_role(proDetailPage, "radio", "空看")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-意向"):
            login.select_by_role(proDetailPage, "radio", "意向")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-维护记录-跟进"):
            login.select_by_role(proDetailPage, "radio", "跟进")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-房源信息"):
            login.select_by_role(proDetailPage, "tab", "房源信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-维护度"):
            maintancePage = login.open_newpage_by_text(proDetailPage, "维护度")
            login.check_page(maintancePage)
            login.close_page(maintancePage)

        with allure.step("- 检查二手-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-理盘"):
            login.select_by_text(proDetailPage, "理盘")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查二手-房源详情-拨打跟进"):
            phoneNum, times_exhausted = proDetail.manager_properyty_detail_follow(proDetailPage)
            if times_exhausted:
                # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
            else:
                # 正常获取明文号码，进行功能验证
                assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"

        with allure.step("- 检查二手-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("- 检查二手-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-租赁房源详情P0用例")
    def test_zj_rent_property_detail(self, login, homePage, proSearch, proDetail, proEmployee: AgentInfo):
        """
        二手房源P0用例检查
        :param pro_zj:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)

        with allure.step("- 检查租赁-选择我的房源第一套房源"):
            homePage.manager_locator_home_page(loginPage, role)
            proSearch.navigate_to_property_management(loginPage)
            login.select_by_role(loginPage, "menuitem", "房源列表")
            proSearch.select_rent_property_list(loginPage, 0, "租赁房源")
            login.wait_for_page(loginPage, timeout=1000)
            proDetailPage = proSearch.choice_first_property()
            self.register_page_cleanup(proDetailPage)
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-带看"):
            login.select_by_role(proDetailPage, "radio", "带看")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-委托"):
            login.select_by_role(proDetailPage, "radio", "委托")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-操作日志"):
            login.select_by_role(proDetailPage, "radio", "操作日志")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-维护记录-跟进"):
            login.select_by_role(proDetailPage, "radio", "跟进")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-房源信息"):
            login.select_by_role(proDetailPage, "tab", "房源信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-权益人"):
            login.select_by_role(proDetailPage, "tab", "权益人")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-照片及VR"):
            login.select_by_role(proDetailPage, "tab", "照片及VR")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-楼盘信息"):
            login.select_by_role(proDetailPage, "tab", "楼盘信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-发布信息"):
            login.select_by_role(proDetailPage, "tab", "发布信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-推荐客源"):
            login.select_by_role(proDetailPage, "tab", "推荐客源")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-成交信息"):
            login.select_by_role(proDetailPage, "tab", "成交信息")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情TAB-任务跟踪"):
            login.select_by_role(proDetailPage, "tab", "任务跟踪")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情-房源分"):
            login.select_by_text(proDetailPage, "房源分")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-我的房源详情-房源维护"):
            login.select_by_text(proDetailPage, "房源维护")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情-发任务"):
            login.select_by_text(proDetailPage, "发任务")
            login.check_page(proDetailPage)
            login.close_popup(proDetailPage, "Close")

        with allure.step("- 检查租赁-房源详情-拨打跟进"):
            phoneNum, times_exhausted = proDetail.manager_properyty_detail_follow(proDetailPage)
            if times_exhausted:
                # 真实号码次数用尽，页面仅展示脱敏号码，无法校验明文，仅确认脱敏格式
                assert re.search(r'\d{3}\*{4}\d{4}', phoneNum.strip()), f"次数用尽时未返回脱敏号码: {phoneNum}"
            else:
                # 正常获取明文号码，进行功能验证
                assert re.search(r'\d{7,15}', phoneNum.strip()), f"真实号码未正常获取（非明文）: {phoneNum}"

        with allure.step("- 检查租赁-我的房源详情-下一套"):
            login.select_by_text(proDetailPage, "下一套")
            login.check_page(proDetailPage)

        with allure.step("- 检查租赁-我的房源详情-上一套"):
            login.select_by_text(proDetailPage, "上一套")
            login.check_page(proDetailPage)

        with allure.step("- 清理数据"):
            login.close_page(proDetailPage)

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)
