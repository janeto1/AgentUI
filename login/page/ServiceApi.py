# -*- coding: utf-8 -*-
# @Time : 2025/8/30
# @Author : ruanyf1

"""
接口服务
"""
import logging
import traceback

import requests

from setting import HOME_API_URL, HOME_MAIN_URL
from utils.LoggerDecorator import UIlogging

# HOME_API_URL = r'https://testagentapigateway.taiwu.com/'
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
