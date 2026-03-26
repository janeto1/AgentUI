# -*- coding: utf-8 -*-
# @Time : 2025/8/30
# @Author : ruanyf1

"""
接口服务
"""
import logging
import traceback

import requests

from setting import HOME_API_URL, HOME_MAIN_URL, RUN_TYPE, AGENT_INFO, MANAGE_INFO, DEFAULT_PWD
from utils.LoggerDecorator import UIlogging

logger = logging.getLogger(__name__)


class ServerApi:

    @UIlogging
    def login_system(self, acct: str, pwd: str):
        """
        登录系统获取token
        :param acct:
        :param pwd:
        :return:
        """
        try:
            url = r'fe-home/home/api/v1/accounts/login'
            fullUrl = f'{HOME_MAIN_URL}{url}'
            headers = {"source": 'workbench', "channel": "1", "Content-Type": "application/json"}
            params = {"account": acct, "password": pwd}
            resp = requests.post(url=fullUrl, headers=headers, json=params, verify=False)
            return resp.json()['data']
            logger.info(f"Starting func vr_task_status\n apiRequest: {url}\n apiReponse: {resp.content} \n")
        except Exception as e:
            logger.error(f"Func vr_task_status\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def get_employees_card(self, token: str, empNo: str) -> str:
        """
        获取人员信息
        :param headers:
        :param empNo:
        :return:
        """
        try:
            # type = 1 根据工号查询; typ3 = 2 根据组织id查询
            # empLevel 员工层级(0:职能;1:经纪人;2:店长;3:总监;4:副总;5:事业总;)
            url = f'hr/api/v1/employees/cards/{empNo}?type=1'
            fullUrl = f'{HOME_API_URL}{url}'
            headers = {"accessToken": token, "source": 'agent', "channel": "1"}
            resp = requests.get(url=fullUrl, headers=headers, verify=False)
            logger.info(f"Starting func get_employees_card\n apiRequest: {fullUrl}\n apiReponse: {resp.json()} \n")
            return resp.json()['data']
        except Exception as e:
            logger.error(f"Func get_employees_card\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def load_employees_card(self, user: str, pwd: str, empNo: str) -> dict:
        """
        获取经纪人信息
        :param user:
        :param pwd:
        :param empNo:
        :param run_type: 0 一条线、1 指定账号
        :return:
        """
        acount_agent = dict()
        if RUN_TYPE == 1:
            acount_agent = AGENT_INFO
        else:
            # 调用接口获取员工信息
            acount_agent = self.api_employees_card(user, pwd, empNo, MANAGE_INFO)
        return acount_agent

    @UIlogging
    def api_employees_card(self, user: str, pwd: str, empNo: str, manage_info: dict) -> dict:
        """
        登录信息集合
        :param user: 业务员账号
        :param pwd:  业务员密码
        :param empNo: 业务员工号
        :param manage_info: 幕僚账号
        :return:
        """
        api = ServerApi()
        token = api.login_system(acct=user, pwd=pwd)
        data = api.get_employees_card(token=token, empNo=empNo)
        result = dict()
        # 员工层级(0:职能;1:经纪人;2:店长;3:总监;4:副总;5:事业总;)
        emplevelDict = {1: 'agent', 2: 'shop', 3: 'zj', 4: 'fz', 5: 'syz'}
        try:
            if not data or not isinstance(data, list):
                return None
            for key, val in emplevelDict.items():
                for item in data:
                    if item['empLevel'] == key:
                        result[val + 'Role'] = val
                        result[val + 'Acct'] = item['empAccount']
                        result[val + 'EmpNo'] = item['empNo']
                        result[val + 'Name'] = item['empName']
                        result[val + 'Pwd'] = DEFAULT_PWD
            # 扩展幕僚账号
            result.update(manage_info)
            result['mlPwd'] = DEFAULT_PWD

            return result
        except Exception as e:
            raise Exception(f"人事接口数据异常: {str(e)}")