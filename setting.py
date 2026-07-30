# -*- coding: utf-8 -*-
# @Time : 2024/5/13
# @Author : ruanyf1
from config.ConfigLoader import load_config

CONFIG_NAME = ""
RUN_TYPE = 0
APP_TITLE = ""
HOME_ENV_URL = ""
HOME_MAIN_URL = ""
HOME_API_URL = ""
FLOW_CENTER_URL = ""
EXTERNAL_URL = ""
C_AGENT_ACCT = ""
C_AGENT_NO = ""
# C_AGENT_PWD = ""
C_AGENT_PWD_ENTRY = ""
P_AGENT_ACCT = ""
P_AGENT_NO = ""
# P_AGENT_PWD = ""
P_AGENT_PWD_ENTRY = ""
DEFAULT_PWD = ""
AGENT_INFO = {}
MANAGE_INFO = {}
LOG_PATH = ""
DATA_PATH = ""
REPORT_PATH = ""
MANAGER_PHOTOGRAPHER = ""
MANAGER_PHOTOGRAPHER_PWD = ""
MANAGER_PHOTOGRAPHER_NAME = ""
WEBHOOK = None
CUST_PHONE_TAKE_LOOK_SALE = ""
CUST_PHONE_TAKE_LOOK_RENT = ""
CUST_PHONE_ADD_SALE = ""
CUST_PHONE_ADD_RENT = ""
CUST_PHONE_FOLLOW = ""
PROPERTY_PHONE = ""
ENTRUST_PHONE = ""
TRADE_PHONE = ""
AGENT_HOME_URL = ""
MANAGER_HOME_URL = ""


def init(config_name="uat", run_type=0):
    global CONFIG_NAME, RUN_TYPE
    global APP_TITLE, HOME_ENV_URL, HOME_MAIN_URL, HOME_API_URL, FLOW_CENTER_URL, EXTERNAL_URL,AGENT_HOME_URL, MANAGER_HOME_URL
    global C_AGENT_ACCT, C_AGENT_NO, C_AGENT_PWD, C_AGENT_PWD_ENTRY
    global P_AGENT_ACCT, P_AGENT_NO, P_AGENT_PWD, P_AGENT_PWD_ENTRY
    global DEFAULT_PWD, AGENT_INFO, MANAGE_INFO
    global LOG_PATH, DATA_PATH, REPORT_PATH
    global MANAGER_PHOTOGRAPHER, MANAGER_PHOTOGRAPHER_PWD, MANAGER_PHOTOGRAPHER_NAME
    global WEBHOOK
    global CUST_PHONE_TAKE_LOOK_SALE, CUST_PHONE_TAKE_LOOK_RENT, CUST_PHONE_ADD_SALE, CUST_PHONE_ADD_RENT, CUST_PHONE_FOLLOW
    global PROPERTY_PHONE, ENTRUST_PHONE, TRADE_PHONE

    # 加载配置
    CONFIG_NAME = config_name
    config = load_config(config_name)

    # 项目名称
    APP_TITLE = config['APP_TITLE']

    ## run_type: 0-获取客源方、房源方一条线账号，1-指定账号运行
    RUN_TYPE = run_type  # 会被 main.py 动态覆盖

    ## 环境地址
    HOME_ENV_URL = config["ENV_URLS"]["HOME_ENV_URL"]
    HOME_MAIN_URL = config["ENV_URLS"]["HOME_MAIN_URL"]
    HOME_API_URL = config["ENV_URLS"]["HOME_API_URL"]
    FLOW_CENTER_URL = config["ENV_URLS"]["FLOW_CENTER_URL"]
    EXTERNAL_URL = config["ENV_URLS"]["EXTERNAL_URL"]
    AGENT_HOME_URL = config["ENV_URLS"]["AGENT_HOME_URL"]
    MANAGER_HOME_URL = config["ENV_URLS"]["MANAGER_HOME_URL"]

    # 客源方
    C_AGENT_ACCT = config["C_AGENT"]["ACCT"]
    C_AGENT_NO = config["C_AGENT"]["NO"]
    # C_AGENT_PWD = config["C_AGENT"]["PWD"]
    C_AGENT_PWD_ENTRY = config["PWD_ENTRY"]

    # 房源方
    P_AGENT_ACCT = config["P_AGENT"]["ACCT"]
    P_AGENT_NO = config["P_AGENT"]["NO"]
    # P_AGENT_PWD = config["P_AGENT"]["PWD"]
    P_AGENT_PWD_ENTRY = config["PWD_ENTRY"]

    # 密码管理-默认密码
    DEFAULT_PWD = config["DEFAULT_PWD"]

    # 指定用户
    AGENT_INFO = config["AGENT_INFO"]

    # 管理后台账号
    MANAGE_INFO = config["MANAGE_INFO"]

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

    # 号码管理
    phone_mgr = config.get("PHONE_MANAGER", {})
    # 客源号码-按场景独立
    CUST_PHONE_TAKE_LOOK_SALE = phone_mgr.get("CUST_PHONE_TAKE_LOOK_SALE", "")
    CUST_PHONE_TAKE_LOOK_RENT = phone_mgr.get("CUST_PHONE_TAKE_LOOK_RENT", "")
    CUST_PHONE_ADD_SALE = phone_mgr.get("CUST_PHONE_ADD_SALE", "")
    CUST_PHONE_ADD_RENT = phone_mgr.get("CUST_PHONE_ADD_RENT", "")
    CUST_PHONE_FOLLOW = phone_mgr.get("CUST_PHONE_FOLLOW", "")
    # 房源号码
    PROPERTY_PHONE = phone_mgr.get("PROPERTY_PHONE", "")
    # 委托号码
    ENTRUST_PHONE = phone_mgr.get("ENTRUST_PHONE", "")
    # 交易号码
    TRADE_PHONE = phone_mgr.get("TRADE_PHONE", "")
