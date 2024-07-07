# -*- coding: utf-8 -*-
# @Time : 2024/7/7 11:05
# @Author : ruanyf1
import time
import allure
from setting import AGENT_ENV_URL
from utils.ReMatch import match_value


@allure.severity(allure.severity_level.BLOCKER)
@allure.story("经纪人上架二手房源")
def upshelf_property(login, proDetail, proSearch, flow, caseData):
    """
    上架二手房源
    :param login: 登录
    :param proDetail: 房源详情
    :param proSearch: 房源搜索
    :param caseData:测试数据
    :param flow:流
    :param propertyEffectiveNo:房源编号
    :return:
    """
    with allure.step("打开二手无效房源"):
        login.agent_login_resbility(caseData['agent'], caseData['agentPwd'], AGENT_ENV_URL)
        proSearch.click_property_title('房源管理')
    with allure.step("选择第一套房源，完善号码信息"):
        proSearch.select_all_property(0)
        proSearch.select_invalid_property()
        newPage = proSearch.choice_first_property()
        proDetail.property_phone_manage(newPage, caseData['phone'])
    with allure.step("从接口获取室号、楼盘名称"):
        currUrl = login.get_curr_url(newPage)
        pattern = r'roomNo=(R[0-9]+)'
        roomNo = match_value(pattern, currUrl)
        headers = login.api_headers(newPage, 'agent')
        estateName = (proDetail.api_scan_detail(headers, roomNo)).get('estateName')
    with allure.step("填写上架房源信息并提交流程"):
        upShelfPage = proDetail.sale_property_upshelf('出售上架', newPage)
        proDetail.submit_property_upshelf('sale', upShelfPage)
        login.logout_agent(newPage)
    with allure.step("店长审批上架二手房源"):
        login.shop_login_resbility(caseData['shop'], caseData['shopPwd'], AGENT_ENV_URL)
        shopPage = flow.home_position()
        flowDetailPage = flow.search_todo_flow_common(shopPage, caseData['flowApply'], estateName)
        headers = login.api_headers(flowDetailPage, 'agent')
        flow.submit_flow_upshelf(newPage=flowDetailPage)
        time.sleep(10)  # 等待数据回写至ES
        propertyList = proSearch.api_property_search(headers=headers, roomNo=roomNo)
        records = propertyList['data']['records']
        assert len(records) == 1  # 断言新增房源成功
        propertyEffectiveNo = records[0]['propertyEffectiveNo']
        print(f"成功打印房源编号{propertyEffectiveNo}")
        login.logout_agent(shopPage)
        return propertyEffectiveNo
