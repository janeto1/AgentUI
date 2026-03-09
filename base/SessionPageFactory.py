# -*- coding: utf-8 -*-
# @Time : 2026/3/6
# @Author : ruanyf1
from typing import NamedTuple

from playwright.sync_api import Page

from login.page.HomePage import HomePage
from login.page.Login import Login
from login.page.model import AgentInfo
from login.testcase.EmployeeCards import EmployeeCards
from property.page.PropertySearch import PropertySearch
from property.page.PropertyDetail import PropertyDetail
from property.page.EstateManager import EstateManager
from trade.page.AnYuanSearch import AnYuanSearch
from customer.page.CustomerDetail import CustomerDetail
from customer.page.CustomerSearch import CustomerSearch
from flow.page.FlowCenter import FlowCenter


class SessionBundle(NamedTuple):
    """
    角色会话捆绑包
    :param page: 页面对象
    :param login: 登录页面对象
    :param home_page: 首页页面对象
    :param login_name: 登录名称
    """
    page: 'Page'
    login: 'Login'
    homePage: 'HomePage'
    proSearch: 'PropertySearch'
    proDetail: 'PropertyDetail'
    estateMan: 'EstateManager'
    anyuan: 'AnYuanSearch'
    custSearch: 'CustomerSearch'
    custDetail: 'CustomerDetail'
    flowCenter: 'FlowCenter'
    loginName: str


class SessionPageFactory:
    """会话页面对象工厂类"""

    @staticmethod
    def create_all_pages(session_page: Page):
        """
        创建所有通用的页面对象
        :param session_page: 角色会话的 page
        :return: 包含所有页面对象的字典
        """
        return {
            'page': session_page,
            'login': Login(session_page),
            'homePage': HomePage(session_page),
            'proSearch': PropertySearch(session_page),
            'proDetail': PropertyDetail(session_page),
            'estateMan': EstateManager(session_page),
            'anyuan': AnYuanSearch(session_page),
            'custSearch': CustomerSearch(session_page),
            'custDetail': CustomerDetail(session_page),
            'flowCenter': FlowCenter(session_page)
        }

    @staticmethod
    def create_session_bundle(role_page: Page, employee: AgentInfo, role: str) -> SessionBundle:
        """
        创建完整的 SessionBundle
        :param session_page: 角色会话的 page
        :param proEmployee: 员工信息对象
        :param role: 角色名称
        :return: SessionBundle
        """
        pages = SessionPageFactory.create_all_pages(role_page)

        # 根据角色获取对应的登录名
        login_name_map = {
            'pro_agent': employee.agentName,
            'cust_agent': employee.agentName,
            'pro_shop': employee.shopName,
            'cust_shop': employee.shopName,
            'pro_zj': employee.zjName,
            'cust_zj': employee.zjName
        }
        login_name = login_name_map.get(role, '')

        return SessionBundle(
            page=pages['page'],
            login=pages['login'],
            homePage=pages['homePage'],
            proSearch=pages['proSearch'],
            proDetail=pages['proDetail'],
            estateMan=pages['estateMan'],
            anyuan=pages['anyuan'],
            custSearch=pages['custSearch'],
            custDetail=pages['custDetail'],
            flowCenter=pages['flowCenter'],
            loginName=login_name
        )
