# -*- coding: utf-8 -*-
# @Time : 2024/6/13 11:25
# @Author : ruanyf1
from urllib.parse import urlencode
from playwright.async_api import Page
from utils.LoggerDecorator import UIlogging
from property.page.SelectDataFromDb import MysqlDB

"""
接口服务
"""
baseUrl = r'https://testagentapigateway.taiwu.com/'


class ServerApi:

    @UIlogging
    def propertysearch(self, newpage: Page, headers: dict, tradeType: str, roomNo: str):
        """
        房源查询接口
        :param page:
        :param headers:
        :param type:
        :param roomNo:
        :return:
        """
        url = r'propertysearch/api/v1/propertyEffectives/pageAllList/1/20'
        params = {'defaultOpen': '1',
                  'propertyStatus': '1',  # 1-上架 2-交易 3-下架 4-无效
                  'type': '1',  # 房源列表类型 1-我的房源 2-合作房源 3-全部房源 4-共享池
                  'tradeTypeFlgCode': tradeType,  # 交易类型 0未知 1出售/求购 2出租/求租
                  'roomNo': roomNo}
        queryStr = urlencode(params)
        fullUrl = f'{baseUrl}{url}?{queryStr}'
        return newpage.request.get(url=fullUrl, headers=headers)

    @UIlogging
    def property_scan_detail(self, newpage: Page, headers: dict, roomNo: str):
        """
        无效房源详情
        :param page:
        :param headers:
        :param roomNo:
        :return:
        """
        url = f'agent/api/v1/scan/rooms/detail/{roomNo}/1'
        fullUrl = f'{baseUrl}{url}'
        return newpage.request.get(url=fullUrl, headers=headers)

    @UIlogging
    def sms_code(self, newpage: Page, headers: dict, propertyEffectiveNo: str) -> str:
        """
         获取房源验真手机号码,并查询第一个号码已下发的验证码
        :param page:
        :param headers:
        :param roomNo:
        :return:
        """
        url = f'agent/api/v1/smsCheckController/getSendSmsInfo/{propertyEffectiveNo}'
        fullUrl = f'{baseUrl}{url}'
        resp = newpage.request.get(url=fullUrl, headers=headers)
        respJson = resp.json().get('data')
        if len(respJson) > 0:
            ownerID = respJson[0]['ownerId']
            db = MysqlDB()
            smsCode = db.select_sms_code(ownerID)
            return smsCode
        else:
            raise ValueError('房源验真号码为空！！！')
