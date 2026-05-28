# -*- coding: utf-8 -*-
# @Time : 2025/9/2
# @Author : ruanyf1
import re

import allure
import pytest
from jinja2 import TemplateRuntimeError

from base.SessionPageFactory import SessionBundle
from login.page.model import AgentInfo
from property.testcase.PropertyUpshelf import PropertyUpShelf


@allure.feature("房源P0用例检查")
class TestPropertyCheckP0Unit:



    # @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-批量创建租赁房源")
    def test_batch_create_rent_properties(self, browser_chrome, proEmployee):
        """
        批量创建租赁房源测试
        :param browser_chrome: 浏览器实例
        :param proEmployee: 经纪人信息
        :return:
        """
        # 创建新的页面上下文
        context = browser_chrome.new_context(no_viewport=True)
        page = context.new_page()
        
        try:
            # 初始化 PropertyUpShelf 对象
            upshelf = PropertyUpShelf(page)
            
            # 批量创建3个租赁房源
            with allure.step("批量创建3个整租房源"):
                property_nos = upshelf.batch_rent_property_upshelf(count=3, trade_type='整租', employee=proEmployee)
                
            # 打印所有创建的房源编号
            print(f"成功创建 {len(property_nos)} 个租赁房源:")
            for i, no in enumerate(property_nos, 1):
                print(f"  房源{i}: {no}")
                
            # 断言创建了预期数量的房源
            assert len(property_nos) == 3, f"期望创建3个房源，实际创建{len(property_nos)}个"
            
        finally:
            # 清理资源
            page.close()
            context.close()

    # @pytest.mark.P4
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-批量创建二手房源")
    def test_batch_create_sale_properties(self, browser_chrome, proEmployee):
        """
        批量创建二手房源测试
        :param browser_chrome: 浏览器实例
        :param proEmployee: 经纪人信息
        :return:
        """
        # 创建新的页面上下文
        context = browser_chrome.new_context(no_viewport=True)
        page = context.new_page()
        
        try:
            # 初始化 PropertyUpShelf 对象
            upshelf = PropertyUpShelf(page)
            
            # 批量创建2个二手房源
            with allure.step("批量创建2个二手房源"):
                property_nos = upshelf.batch_sale_property_upshelf(count=3, employee=proEmployee, responsbility=False)
                
            # 打印所有创建的房源编号
            print(f"成功创建 {len(property_nos)} 个二手房源:")
            for i, no in enumerate(property_nos, 1):
                print(f"  房源{i}: {no}")
                
            # 断言创建了预期数量的房源
            assert len(property_nos) == 3, f"期望创建10个房源，实际创建{len(property_nos)}个"
            
        finally:
            # 清理资源
            page.close()
            context.close()


    #
    # @pytest.mark.P4
    # @allure.severity(allure.severity_level.BLOCKER)
    # @allure.story("经纪人-二手房源列表P0用例")
    # @pytest.mark.parametrize("property_efftive_no",
    #                          [{"responsbility": False }
    #                           ],
    #                          indirect=True)
    # def test_agent_property_1(self, property_efftive_no):
    #     """
    #     二手房源P0用例检查
    #     :param agent_session:
    #     :return:
    #     """
    #     print(property_efftive_no)
