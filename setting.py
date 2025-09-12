# -*- coding: utf-8 -*-
# @Time : 2024/5/13
# @Author : ruanyf1

# Test Env
# 项目名称
APP_TITLE = 'AgentUI'
# UI经纪人空间
HOME_ENV_URL = r'https://uathome.taiwu.com/login'
# API经纪人空间
HOME_API_URL = r'https://uatagentapigateway.taiwu.com/'
# 外部服务，例如VR回调
EXTERNAL_URL = r"https://uatexternalapigateway.taiwu.com/"

## run_type: 0-获取客源方、房源方一条线账号，1-指定账号运行
RUN_TYPE = 0

# 客源方
C_AGENT_ACCT = 'liugy13'
C_AGENT_NO = '1131336'
C_AGENT_PWD = 'taiwu@uat.1234'
C_AGENT_PWD_ENTRY = "gsaAguXQNp7MG75YRcUW0qalQH7Z3BZVNMLNdxs3gKywNahO7kqQjYM89FOgwSnSGczJAIGvGOAcmqoBMurl8BFpbvWXEyadGcNWbQ56pS31yr013me4+wbkcYTnLAhddalrZQMHNmpNQiceeLNwrG0NraUb1hTkGkxc3XWaJaDoo+tdoHK4g6xshv2xJxDl9kSaucJCTvgHjkCwjudyHDVmPul8oAoaI8bfV61SNNDENvVZfDv3PXFnQ5B8OKm173VSS5RtKw0fTIs/aCK0wAXlH5vtsyZJRnsB3lZaDyJXkopDVGEYhmcwbZyplHRu67eovCFoII8Y2ei4joTayA=="

# 房源方
P_AGENT_ACCT = 'zhaobq'
P_AGENT_NO = '1023560'
P_AGENT_PWD = 'taiwu@uat.1234'
P_AGENT_PWD_ENTRY = "gsaAguXQNp7MG75YRcUW0qalQH7Z3BZVNMLNdxs3gKywNahO7kqQjYM89FOgwSnSGczJAIGvGOAcmqoBMurl8BFpbvWXEyadGcNWbQ56pS31yr013me4+wbkcYTnLAhddalrZQMHNmpNQiceeLNwrG0NraUb1hTkGkxc3XWaJaDoo+tdoHK4g6xshv2xJxDl9kSaucJCTvgHjkCwjudyHDVmPul8oAoaI8bfV61SNNDENvVZfDv3PXFnQ5B8OKm173VSS5RtKw0fTIs/aCK0wAXlH5vtsyZJRnsB3lZaDyJXkopDVGEYhmcwbZyplHRu67eovCFoII8Y2ei4joTayA=="

# 密码管理-默认密码
DEFAULT_PWD = 'taiwu@uat.1234'

# 指定用户
AGENT_INFO = {
    "agentAcct": "rencx",
    "agentEmpNo": "1110486",
    "agentName": "任春旭",
    "agentPwd": "taiwu@uat.1234",
    "shopAcct": "yangtq1",
    "shopEmpNo": "1090566",
    "shopName": "杨天琪",
    "shopPwd": "taiwu@uat.123",
    "zjAcct": "wangting3",
    "zjEmpNo": "1085547",
    "zjName": "王婷",
    "zjPwd": "taiwu@uat.1234",
    "fzAcct": "liulang",
    "fzEmpNo": "1021693",
    "fzName": "刘浪",
    "fzPwd": "taiwu@uat.1234",
    "syzAcct": "heqx",
    "syzEmpNo": "1001856",
    "syzName": "何庆霞",
    "syzPwd": "taiwu@uat.1234"
}

# 摄影师
MANAGER_PHOTOGRAPHER = 'liaoly'
MANAGER_PHOTOGRAPHER_PWD = 'test.1234'
MANAGER_PHOTOGRAPHER_NAME = '廖丽艳'

# 企微 webhook
# WEBHOOK = 'https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=d07fad25-c83d-4e24-a24c-944c073c75c7'

# 日志路径
LOG_PATH_PRO = r'C:\autoTesting\log'
LOG_PATH = r'D:\code\AgentUI\log'
# 测试数据
DATA_PATH = r'D:\code\AgentUI\report'

# Allure报告地址
REPORT_PATH_PRO = r'C:\autoTesting\report'
REPORT_PATH = r'D:\code\AgentUI\report'
