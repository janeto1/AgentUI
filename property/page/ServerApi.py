# -*- coding: utf-8 -*-
# @Time : 2024/6/13 11:25
# @Author : ruanyf1
import traceback
from urllib.parse import urlencode
import requests
from utils.LoggerDecorator import UIlogging
from property.page.SelectDataFromDb import MysqlDB
from setting import HOME_API_URL, EXTERNAL_URL
from utils.TimeTool import now_str
import logging

"""
接口服务
"""
# HOME_API_URL = r'https://testagentapigateway.taiwu.com/'
logger = logging.getLogger(__name__)


class ServerApi:

    @UIlogging
    def property_search(self, headers: dict, tradeType: str, propertyEffectiveNo: str) -> str:
        """
        房源查询接口
        :param page:
        :param headers:
        :param type:
        :param roomNo:
        :return:
        """
        try:
            url = r'propertysearch/api/v1/propertyEffectives/pageAllList/1/20'
            params = {'defaultOpen': '1',
                      'propertyStatus': '1',  # 1-上架 2-交易 3-下架 4-无效
                      'type': '1',  # 房源列表类型 1-我的房源 2-合作房源 3-全部房源 4-共享池
                      'tradeTypeFlgCode': tradeType,  # 交易类型 0未知 1出售/求购 2出租/求租
                      'propertyName': propertyEffectiveNo}
            queryStr = urlencode(params)
            fullUrl = f'{HOME_API_URL}{url}?{queryStr}'
            resp = requests.get(url=fullUrl, headers=headers, verify=False)
            logger.info(f"Starting func propertysearch\n apiRequest: {fullUrl}\n apiReponse: {resp.json()} \n")
            return resp.json()
        except Exception as e:
            logger.error(
                f"Func propertysearch\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def property_scan_detail(self, headers: dict, roomNo: str) -> dict:
        """
        无效房源详情
        :param headers:
        :param roomNo:
        :return:
        """
        try:
            url = f'agent/api/v1/scan/rooms/detail/{roomNo}/1'
            fullUrl = f'{HOME_API_URL}{url}'
            resp = requests.get(url=fullUrl, headers=headers, verify=False)
            logger.info(
                f"Starting func property_scan_detail\n apiRequest: {fullUrl}\n apiReponse: {resp.json()} \n")
            return resp.json()
        except Exception as e:
            logger.error(f"Func property_scan_detail\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def sms_code(self, headers: dict, propertyEffectiveNo: str) -> str:
        """
         获取房源验真手机号码,并查询第一个号码已下发的验证码
        :param page:
        :param headers:
        :param roomNo:
        :return:
        """
        try:
            url = f'agent/api/v1/smsCheckController/getSendSmsInfo/{propertyEffectiveNo}'
            fullUrl = f'{HOME_API_URL}{url}'
            resp = requests.get(url=fullUrl, headers=headers, verify=False)
            respJson = resp.json().get('data')
            if len(respJson) > 0:
                ownerID = respJson[0]['ownerId']
                db = MysqlDB()
                smsCode = db.select_sms_code(ownerID)
                logger.info(f"Starting func sms_code\n apiRequest: {fullUrl}\n apiReponse: {resp.json()} \n")
                return smsCode
            else:
                raise ValueError('房源验真号码为空！！！')
        except Exception as e:
            logger.error(f"Func sms_code\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def vr_task_status(self, vrCode: str) -> str:
        """
         vr模型订单状态回写
        :param page:
        :param headers:
        :param roomNo:
        :return:
        """
        try:
            url = f'externalCallback/api/v1/zq/vr/status/callback'
            headers = {"Content-Type": "application/json"}
            fullUrl = f'{EXTERNAL_URL}{url}'
            params = {
                "hid": vrCode,
                "mid": vrCode,
                "status": 2  # 注：status:2 生成权益，必须调用2，再调用3
            }
            resp = requests.post(url=fullUrl, headers=headers, json=params, verify=False)
            logger.info(f"Starting func vr_task_status\n apiRequest: {fullUrl}\n apiReponse: {resp.content} \n")
        except Exception as e:
            logger.error(f"Func vr_task_status\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

        @UIlogging
        def api_flow_search(self, applyUser: str, subject: str, receiverUserAccount: str) -> str:
            """
             查询待我处理接口，获取流程编号
            :param page:
            :param headers:
            :param roomNo:
            :return:
            """
            try:
                url = f'agent/api/v1/workflow/list/todoList'
                headers = {"Content-Type": "application/json"}
                fullUrl = f'{EXTERNAL_URL}{url}'
                params = {
                    "pageNum": 1,
                    "pageSize": 10,
                    "mainInfoId": "",
                    "applyStart": now_str('%Y-%m-%d'),
                    "applyEnd": now_str('%Y-%m-%d'),
                    "subject": subject,
                    "receiveStart": "",
                    "receiveEnd": "",
                    "moduleName": "",
                    "applyViewIdList": [],
                    "code": "",
                    "title": "",
                    "applyUser": applyUser,
                    "receiverUserAccount": "xudl2",
                    "flowStatus": "",
                    "curTaskName": ""
                }
                resp = requests.post(url=fullUrl, headers=headers, json=params, verify=False)
                logger.info(f"Starting func api_flow_search\n apiRequest: {fullUrl}\n apiReponse: {resp.content} \n")
                # todo(写入文件结果，发送消息清理数据脚本)
            except Exception as e:
                logger.error(f"Func vr_task_status\n apiRequest: {fullUrl}\n failed with an exception: {e}")
                logger.error(f"Stack trace: {traceback.format_exc()}")
                raise
