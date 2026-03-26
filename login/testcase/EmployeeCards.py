# -*- coding: utf-8 -*-
# @Time : 2025/8/30
# @Author : ruanyf1
from playwright.async_api import Page
from login.page.ServiceApi import ServerApi
from login.page.model import AgentInfo


class EmployeeCards:

    def __init__(self, ):
        self.server_api = ServerApi()

    def employee_cards(self, user: str, pwd: str, empNo: str) -> AgentInfo:
        """
        获取人员组织架构信息
        :param acct: 域账号
        :param pwd: 密码
        :param empNo: 域账ID
        :return:
        """
        employees = self.server_api.load_employees_card(user=user, pwd=pwd, empNo=empNo)
        agent_info = AgentInfo(**employees)
        return agent_info
