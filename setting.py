# -*- coding: utf-8 -*-
# @Time : 2024/5/13
# @Author : ruanyf1

# 项目名称
APP_TITLE = 'AgentUI'

## run_type: 0-获取客源方、房源方一条线账号，1-指定账号运行
RUN_TYPE = 0

# ###########################################################生产环境配置
# # # 环境地址
# HOME_ENV_URL = r'https://home.taiwu.com/login'
# HOME_MAIN_URL = r'https://home.taiwu.com/'
# HOME_API_URL = r'https://agentapigateway.taiwu.com/'
# EXTERNAL_URL = r"https://externalapigateway.taiwu.com/"
#
# # 客源方
# C_AGENT_ACCT = 'lijq36'
# C_AGENT_NO = '1123087'
# C_AGENT_PWD = 'G2ixDimNFionUXv3813'
# C_AGENT_PWD_ENTRY = "TkR1VPjNIZhDnFi3ckNQUVu7JJD23SssJzyFfo1b6lOWjH6UB8+ZX/0JlihXmyWG3M5qvlnMth3Gz5woTfCRT0RXs95FpXsGcwlbwRfWLD4HqlHD+COzzbzXe8DBnDm3IVMOqzcL+PvQms8rMCu4Jg9daDUy5s5jGG7/l2M0Uzlt4WOx3OPy5gX3pKWHu5Or6YLNHGUFn7W8NM262WtN5dIgdNEORG/bz1MLGV2wr2DuOIimn05vdHLzL3p3q7RtlikGfXb5YHw8xzIQLufArvb4YkcztZtz488AbkEyY1lwaSKt+28Swy9wxz8BuVDVzLY3jWVce/mAj7nTSx9JqQ=="
#
# # 房源方
# P_AGENT_ACCT = 'cuixq'
# P_AGENT_NO = '1096089'
# P_AGENT_PWD = 'G2ixDimNFionUXv3813'
# P_AGENT_PWD_ENTRY = "TkR1VPjNIZhDnFi3ckNQUVu7JJD23SssJzyFfo1b6lOWjH6UB8+ZX/0JlihXmyWG3M5qvlnMth3Gz5woTfCRT0RXs95FpXsGcwlbwRfWLD4HqlHD+COzzbzXe8DBnDm3IVMOqzcL+PvQms8rMCu4Jg9daDUy5s5jGG7/l2M0Uzlt4WOx3OPy5gX3pKWHu5Or6YLNHGUFn7W8NM262WtN5dIgdNEORG/bz1MLGV2wr2DuOIimn05vdHLzL3p3q7RtlikGfXb5YHw8xzIQLufArvb4YkcztZtz488AbkEyY1lwaSKt+28Swy9wxz8BuVDVzLY3jWVce/mAj7nTSx9JqQ=="
#
# # 密码管理-默认密码
# DEFAULT_PWD = 'G2ixDimNFionUXv3813'
#
# # 指定用户
# AGENT_INFO = {
#     "agentAcct": "wangcc39",
#     "agentEmpNo": "1132130",
#     "agentName": "王聪聪",
#     "agentPwd": "tw.416991",
#     "shopAcct": "liqy18",
#     "shopEmpNo": "1103360",
#     "shopName": "李青玉",
#     "shopPwd": "tw.771158",
#     "zjAcct": "wangyl4",
#     "zjEmpNo": "1019287",
#     "zjName": "王亚立",
#     "zjPwd": "wyl.168188",
#     "fzAcct": "dengchuan",
#     "fzEmpNo": "1021693",
#     "fzName": "邓川",
#     "fzPwd": "taiwu@uat.1234",
#     "syzAcct": "heqx",
#     "syzEmpNo": "1001856",
#     "syzName": "何庆霞",
#     "syzPwd": "taiwu@uat.1234"
# }
#
# # 日志路径
LOG_PATH = r'C:\autoTesting\log'
# 冒烟数据
DATA_PATH = r'C:\autoTesting\report'
# Allure报告地址
REPORT_PATH = r'C:\autoTesting\report'
# ###########################################################生产环境配置


# ###########################################################测试环境配置
# # 测试环境配置
HOME_ENV_URL = r'https://uathome.taiwu.com/login'
HOME_MAIN_URL = r'https://uathome.taiwu.com/'
HOME_API_URL = r'https://uatagentapigateway.taiwu.com/'
EXTERNAL_URL = r"https://uatexternalapigateway.taiwu.com/"

C_AGENT_ACCT = 'cuixq'
C_AGENT_NO = '1096089'
C_AGENT_PWD = 'taiwu@uat.1234'
C_AGENT_PWD_ENTRY = "YVgXhb6DgIbf24uAvmszEd3qRJjkLlcpwHJRdC90Atqh4PQf+rFRjucTp+h3zld7H+MCTfPb4FFnHTZICeZPSlamz7+Ow3qEBe3n+4U8IZJcELItESlUPC9GNiENiG9yp9RzmVTufP9qyg9iUITjdJ5mXxtRNS298i54xCEnFYPBMW4neosjsWQveNdCNrp5WW83LeaDPUkEDjzd9HsCCYfASAaYy8sOrOtRNmfeUZz/gd29Qs0e7cdSwzBrsi3xjU3I0peq1KwuK93kWbNVOChLZ2PIl7lb5n68AVOJRCoT80cOLDMB7QNpOK1b983OptnSMcPu2GZkaupPZoJxUg=="

P_AGENT_ACCT = 'cuixq'
P_AGENT_NO = '1096089'
P_AGENT_PWD = 'taiwu@uat.1234'
P_AGENT_PWD_ENTRY = "YVgXhb6DgIbf24uAvmszEd3qRJjkLlcpwHJRdC90Atqh4PQf+rFRjucTp+h3zld7H+MCTfPb4FFnHTZICeZPSlamz7+Ow3qEBe3n+4U8IZJcELItESlUPC9GNiENiG9yp9RzmVTufP9qyg9iUITjdJ5mXxtRNS298i54xCEnFYPBMW4neosjsWQveNdCNrp5WW83LeaDPUkEDjzd9HsCCYfASAaYy8sOrOtRNmfeUZz/gd29Qs0e7cdSwzBrsi3xjU3I0peq1KwuK93kWbNVOChLZ2PIl7lb5n68AVOJRCoT80cOLDMB7QNpOK1b983OptnSMcPu2GZkaupPZoJxUg=="

DEFAULT_PWD = 'taiwu@uat.1234'

# # 日志路径
# LOG_PATH = r'D:\code\AgentUI\log'
# # 测试数据
# DATA_PATH = r'D:\code\AgentUI\report'
# # Allure报告地址
# REPORT_PATH = r'D:\code\AgentUI\report'

# 指定用户
# AGENT_INFO = {
#     "agentAcct": "zhaobq",
#     "agentEmpNo": "1023560",
#     "agentName": "赵邦强",
#     "agentPwd": "taiwu@uat.1234",
#     "shopAcct": "xudl2",
#     "shopEmpNo": "1064250",
#     "shopName": "徐达林",
#     "shopPwd": "taiwu@uat.1234",
#     "zjAcct": "aiqq",
#     "zjEmpNo": "1006029",
#     "zjName": "艾庆庆",
#     "zjPwd": "taiwu@uat.1234",
#     "fzAcct": "dengchuan",
#     "fzEmpNo": "1021693",
#     "fzName": "邓川",
#     "fzPwd": "taiwu@uat.1234",
#     "syzAcct": "heqx",
#     "syzEmpNo": "1001856",
#     "syzName": "何庆霞",
#     "syzPwd": "taiwu@uat.1234"
# }
# ###########################################################测试环境配置

# 摄影师
MANAGER_PHOTOGRAPHER = 'liaoly'
MANAGER_PHOTOGRAPHER_PWD = 'test.1234'
MANAGER_PHOTOGRAPHER_NAME = '廖丽艳'

# 企微 webhook
# WEBHOOK = 'https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=d07fad25-c83d-4e24-a24c-944c073c75c7'
