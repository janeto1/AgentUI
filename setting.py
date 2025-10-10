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
C_AGENT_ACCT = 'zhaobq'
C_AGENT_NO = '1023560'
C_AGENT_PWD = 'taiwu@Uat.1234'
C_AGENT_PWD_ENTRY = "nLNNpI1yVVR6VNG8JA3TO5mo8hdXT1+nXRWtQzMPSJpmChPHKXxgjWUxp+gNS+PG55HhbpjdBqilOZBxzvY2xvTCUHSn4XIA0v3DuVJJLXGktSqdXP4MF0oij9wHedPeeib4GYmjA6DWDMJcA9KkpZqx1VET7QYpiGdowzbZJuoxLGvan67dldeGA5ax8kyM3S8txzPeYBo7YcoaOMxAEwu4sI9YaOoX/eUo1QG1hFuC9qL091rHeHbd8cpesIFflOXyCLC+lLVQA4iPIycvxQv9+IPMQUgl87yFhC8ksaVYaayLDPtLs7SP0Q88MilxX0epkwrWQX2rfMT0esZ8ew=="

# 房源方
P_AGENT_ACCT = 'zhaobq'
P_AGENT_NO = '1023560'
P_AGENT_PWD = 'taiwu@uat.1234'
P_AGENT_PWD_ENTRY = "nLNNpI1yVVR6VNG8JA3TO5mo8hdXT1+nXRWtQzMPSJpmChPHKXxgjWUxp+gNS+PG55HhbpjdBqilOZBxzvY2xvTCUHSn4XIA0v3DuVJJLXGktSqdXP4MF0oij9wHedPeeib4GYmjA6DWDMJcA9KkpZqx1VET7QYpiGdowzbZJuoxLGvan67dldeGA5ax8kyM3S8txzPeYBo7YcoaOMxAEwu4sI9YaOoX/eUo1QG1hFuC9qL091rHeHbd8cpesIFflOXyCLC+lLVQA4iPIycvxQv9+IPMQUgl87yFhC8ksaVYaayLDPtLs7SP0Q88MilxX0epkwrWQX2rfMT0esZ8ew=="

# 密码管理-默认密码
DEFAULT_PWD = 'taiwu@uat.1234'

# 指定用户
AGENT_INFO = {
    # "agentAcct": "wangyq38",
    # "agentEmpNo": "1086454",
    # "agentName": "王延庆",
    # "agentPwd": "G2ixDimNFionUXv3213",
    # "shopAcct": "xudl2",
    # "shopEmpNo": "1064250",
    # "shopName": "徐达林",
    # "shopPwd": "G2ixDimNFionUXv3213",
    # "zjAcct": "zhanghs15",
    # "zjEmpNo": "1088052",
    # "zjName": "张会升",
    # "zjPwd": "G2ixDimNFionUXv3213",
    # "fzAcct": "dengchuan",
    # "fzEmpNo": "1021693",
    # "fzName": "邓川",
    # "fzPwd": "taiwu@uat.1234",
    # "syzAcct": "heqx",
    # "syzEmpNo": "1001856",
    # "syzName": "何庆霞",
    # "syzPwd": "taiwu@uat.1234"

    "agentAcct": "wangcc39",
    "agentEmpNo": "1132130",
    "agentName": "王聪聪",
    "agentPwd": "tw.416991",
    "shopAcct": "liqy18",
    "shopEmpNo": "1103360",
    "shopName": "李青玉",
    "shopPwd": "tw.771158",
    "zjAcct": "wangyl4",
    "zjEmpNo": "1019287",
    "zjName": "王亚立",
    "zjPwd": "wyl.168188",
    "fzAcct": "dengchuan",
    "fzEmpNo": "1021693",
    "fzName": "邓川",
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
LOG_PATH = r'C:\autoTesting\log'
LOG_PATH_TEST = r'D:\code\AgentUI\log'
# 测试数据
DATA_PATH = r'C:\autoTesting\report'
DATA_PATH_TEST = r'D:\code\AgentUI\report'

# Allure报告地址
REPORT_PATH = r'C:\autoTesting\report'
REPORT_PATH_TEST = r'D:\code\AgentUI\report'
