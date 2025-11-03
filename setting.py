# -*- coding: utf-8 -*-
# @Time : 2024/5/13
# @Author : ruanyf1
import os
from config.ConfigLoader import load_config

# 加载配置
CONFIG_NAME = "uat"  # 默认值，会被 main.py 动态覆盖
config = load_config(CONFIG_NAME)

# 项目名称
APP_TITLE = config['APP_TITLE']

## run_type: 0-获取客源方、房源方一条线账号，1-指定账号运行
RUN_TYPE = config['RUN_TYPE']  # 会被 main.py 动态覆盖

## 环境地址
HOME_ENV_URL = config["ENV_URLS"]["HOME_ENV_URL"]
HOME_MAIN_URL = config["ENV_URLS"]["HOME_MAIN_URL"]
HOME_API_URL = config["ENV_URLS"]["HOME_API_URL"]
EXTERNAL_URL = config["ENV_URLS"]["EXTERNAL_URL"]

# 客源方
C_AGENT_ACCT = config["C_AGENT"]["ACCT"]
C_AGENT_NO = config["C_AGENT"]["NO"]
C_AGENT_PWD = config["C_AGENT"]["PWD"]
C_AGENT_PWD_ENTRY = config["C_AGENT"]["PWD_ENTRY"]

# 房源方
P_AGENT_ACCT = config["P_AGENT"]["ACCT"]
P_AGENT_NO = config["P_AGENT"]["NO"]
P_AGENT_PWD = config["P_AGENT"]["PWD"]
P_AGENT_PWD_ENTRY = config["P_AGENT"]["PWD_ENTRY"]

# 密码管理-默认密码
DEFAULT_PWD = config["DEFAULT_PWD"]

# 指定用户
AGENT_INFO = config["AGENT_INFO"]

# 日志路径
LOG_PATH = config["PATHS"]["LOG_PATH"]
# 冒烟数据
DATA_PATH = config["PATHS"]["DATA_PATH"]
# Allure报告地址
REPORT_PATH = config["PATHS"]["REPORT_PATH"]

# 摄影师
MANAGER_PHOTOGRAPHER = config["PHOTOGRAPHER"]["ACCT"]
MANAGER_PHOTOGRAPHER_PWD = config["PHOTOGRAPHER"]["PWD"]
MANAGER_PHOTOGRAPHER_NAME = config["PHOTOGRAPHER"]["NAME"]

# 企微 webhook
WEBHOOK = config.get("WEBHOOK")
