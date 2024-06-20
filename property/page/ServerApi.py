# -*- coding: utf-8 -*-
# @Time : 2024/6/13 11:25
# @Author : ruanyf1
import traceback
from urllib.parse import urlencode
from playwright.async_api import Page
from utils.LoggerDecorator import UIlogging, GlobalLoggingDriver
from property.page.SelectDataFromDb import MysqlDB
import logging

"""
接口服务
"""
baseUrl = r'https://testagentapigateway.taiwu.com/'
logger = logging.getLogger(__name__)


class ServerApi:

    @UIlogging
    def property_search(self, newpage: Page, headers: dict, tradeType: str, roomNo: str):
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
                      'roomNo': roomNo}
            queryStr = urlencode(params)
            fullUrl = f'{baseUrl}{url}?{queryStr}'
            resp = newpage.request.get(url=fullUrl, headers=headers)
            logger.info(f"Starting func propertysearch\n apiRequest: {fullUrl}\n apiReponse: {resp.text()} \n")
            return resp
        except Exception as e:
            logger.error(
                f"Func propertysearch\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def property_scan_detail(self, newpage: Page, headers: dict, roomNo: str):
        """
        无效房源详情
        :param page:
        :param headers:
        :param roomNo:
        :return:
        """
        try:
            url = f'agent/api/v1/scan/rooms/detail/{roomNo}/1'
            fullUrl = f'{baseUrl}{url}'
            resp = newpage.request.get(url=fullUrl, headers=headers)
            logger.info(
                f"Starting func property_scan_detail\n apiRequest: {fullUrl}\n apiReponse: {resp.text()} \n")
            return resp
        except Exception as e:
            logger.error(f"Func property_scan_detail\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise

    @UIlogging
    def sms_code(self, newpage: Page, headers: dict, propertyEffectiveNo: str) -> str:
        """
         获取房源验真手机号码,并查询第一个号码已下发的验证码
        :param page:
        :param headers:
        :param roomNo:
        :return:
        """
        try:
            url = f'agent/api/v1/smsCheckController/getSendSmsInfo/{propertyEffectiveNo}'
            fullUrl = f'{baseUrl}{url}'
            resp = newpage.request.get(url=fullUrl, headers=headers)
            respJson = resp.json().get('data')
            if len(respJson) > 0:
                ownerID = respJson[0]['ownerId']
                db = MysqlDB()
                smsCode = db.select_sms_code(ownerID)
                logger.info(f"Starting func sms_code\n apiRequest: {fullUrl}\n apiReponse: {resp.text()} \n")
                return smsCode
            else:
                raise ValueError('房源验真号码为空！！！')
        except Exception as e:
            logger.error(f"Func property_scan_detail\n apiRequest: {fullUrl}\n failed with an exception: {e}")
            logger.error(f"Stack trace: {traceback.format_exc()}")
            raise
