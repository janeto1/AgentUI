# -*- coding: utf-8 -*-
# @Time : 2024/4/15 20:11
# @Author : ruanyf1
import shutil

import os
import allure
from playwright.sync_api import sync_playwright, Page
import pytest

from login.page.HomePage import HomePage
from login.page.Login import Login
from login.testcase.EmployeeCards import EmployeeCards
from property.testcase.PropertyUpshelf import PropertyUpShelf
from setting import *
from utils.LoggerDecorator import GlobalLoggingDriver
from utils.TimeTool import now_str
from customer.testcase.AddCustomer import AddCustomer

# 初始化全局日志对象
logger = GlobalLoggingDriver.get_instance().get_logger()


# ========== 新增：统一的上下文创建工具 ==========
def _create_monitored_context(browser, set_response_monitor=True):
    """
    创建带响应监控的浏览器上下文
    :param browser: browser_chrome fixture
    :param set_response_monitor: 是否启用 500+ 响应监控
    :return: (context, page)
    """
    context = browser.new_context(no_viewport=True)
    page = context.new_page()

    if set_response_monitor:
        _add_response_monitor(context)

    return context, page


def _add_response_monitor(context):
    """
    为浏览器上下文添加 500+ HTTP 响应监控
    监听 context 层面的 response 事件，覆盖该 context 下所有 page
    """
    context.on("response", lambda resp: (
        logger.warning(f"[HTTP 服务器 4XX 请求错误 {resp.status}] {resp.url.split('?')[0]}")
        if 400 <= resp.status < 500 else
        logger.error(f"[HTTP 服务器  5XX 请求错误{resp.status}] {resp.url.split('?')[0]}")
        if resp.status >= 500 else
        None
    ))


@pytest.fixture(scope="session")
def browser_chrome():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    yield browser
    browser.close()
    p.stop()


@pytest.fixture(scope="class")
def page(browser_chrome) -> None:
    """
    初始化页面对象
    :param browser_chrome:
    :return:
    """
    context, page = _create_monitored_context(browser_chrome)
    page.set_default_timeout(10000)  # 全局默认超时设置
    yield page
    page.close()
    context.close()


@pytest.fixture(scope="class")
def login(page):
    """
    初始化登录对象
    :param page:
    :return:
    """
    return Login(page)


@pytest.fixture(scope="class")
def homePage(page):
    """
    初始化首页（Class级别 - 手动控制模式）
    :param
    page: class级别的
    page
    :return:
    """
    return HomePage(page)


@pytest.fixture(scope="class")
def proEmployee(page):
    """
    初始化房源经纪人
    :param
    page:
    :return:
    """
    employee = EmployeeCards()
    yield employee.employee_cards(user=P_AGENT_ACCT, pwd=P_AGENT_PWD_ENTRY, empNo=P_AGENT_NO)


@pytest.fixture(scope="class")
def custEmployee(page):
    """
    初始化客户经纪人
    :param
    page:
    :return:
    """
    employee = EmployeeCards()
    yield employee.employee_cards(user=C_AGENT_ACCT, pwd=C_AGENT_PWD_ENTRY, empNo=C_AGENT_NO)


@pytest.fixture(scope="class")
def employees(page, request):
    """
    获取人员组织架构，架构密码在login模块控制
    使用demo

    @pytest.mark.parametrize("employees", [{"empAcct": "rencx", "empPwd": "taiwu@uat.1234", "empNo": "1110486"}],
                             indirect=True)
    def test_check_common_entrust(self, employees) -> None:
        print(employees)

    :param
    page:
    :return:
    """

    params = getattr(request, 'param', {})
    user = params.get('empAcct')
    pwd = params.get('empPwd')
    empNo = params.get('empNo')
    employee = EmployeeCards()
    yield employee.employee_cards(user=user, pwd=pwd, empNo=empNo)


def create_ziyuan_fixture(browser_chrome, employees, ziyuan_type, trade_type, screenshot_name, phone=None):
    """
    创建房客fixture的通用函数
    :param
    browser_chrome:
    :param
    ziyuan_type: property
    customer
    :param
    trade_type: sale
    rent
    single
    :param
    screenshot_name: 截图名称
    :return:
    """

    context = browser_chrome.new_context(no_viewport=True)
    page = context.new_page()
    ziyuan_no = None
    try:
        if ziyuan_type == 'property':
            upshelf = PropertyUpShelf(page)
            if trade_type == 'sale':
                property_no = upshelf.sale_property_upshelf(employees, phone)
            elif trade_type == 'rent':
                property_no = upshelf.rent_property_upshelf('整租', employees)
            else:
                property_no = upshelf.rent_property_upshelf('合租', employees)
            ziyuan_no = property_no

        if ziyuan_type == 'customer':
            cust = AddCustomer(page)
            if trade_type == 'sale':
                customer_no = cust.add_sale_customer(phone, employees)
            else:  # rent
                customer_no = cust.add_rent_customer(phone, employees)
            ziyuan_no = customer_no
        yield ziyuan_no
    except Exception as e:
        # 异常处理和截图逻辑
        try:
            report_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "report",
                                      "screenshot")
            if not os.path.exists(report_dir):
                os.makedirs(report_dir, exist_ok=True)

            current_time = now_str(fmt='%Y-%m-%d_%H-%M-%S')
            screenshot_file_name = f"fixture_{screenshot_name}_failed-{current_time}.png"
            screenshot_file_path = os.path.join(report_dir, screenshot_file_name)

            page.screenshot(path=screenshot_file_path, full_page=True)
            print(f"Fixture失败截图已保存: {screenshot_file_path}")
        except Exception as screenshot_error:
            print(f"保存Fixture失败截图时发生异常: {str(screenshot_error)}")
        raise e
    finally:
        page.close()
        context.close()


@pytest.fixture(scope="class")
def property_efftive_no(browser_chrome, proEmployee, request):
    """
    前置生成二手房源编号
    :param
    browser_chrome:
    :return:
    """
    params = getattr(request, 'param', {})
    responsbility = params.get('responsbility')
    yield from create_ziyuan_fixture(browser_chrome, proEmployee, 'property', 'sale', 'property_sale_no', responsbility)


@pytest.fixture(scope="class")
def property_rent_no(browser_chrome, proEmployee):
    """
    前置生成租赁房源编号
    :param
    browser_chrome:
    :return:
    """
    yield from create_ziyuan_fixture(browser_chrome, proEmployee, 'property', 'rent', 'property_rent_no')


@pytest.fixture(scope="class")
def property_single_no(browser_chrome, proEmployee):
    """
    前置生成租赁 - 合租房源编号
    :param
    browser_chrome:
    :return:
    """
    yield from create_ziyuan_fixture(browser_chrome, proEmployee, 'property', 'single', 'property_single_no')


@pytest.fixture(scope="class")
def customer_sale_no(browser_chrome, custEmployee, request):
    """
    前置生成二手房源编号
    使用样例：

    @pytest.mark.parametrize("customer_sale_no", [{"phone": "13917141480"}], indirect=True)
    def test_check_common_entrust(self, customer_sale_no) -> None:
        print(customer_sale_no)

    :param
    browser_chrome:
    :return:
    """

    params = getattr(request, 'param', {})
    phone = params.get('phone')
    yield from create_ziyuan_fixture(browser_chrome, custEmployee, 'customer', 'sale', 'customer_sale_no', phone)


@pytest.fixture(scope="class")
def customer_rent_no(browser_chrome, custEmployee, request):
    """
    前置生成租赁房源编号
    :param
    browser_chrome:
    :return:
    """

    params = getattr(request, 'param', {})
    phone = params.get('phone')
    yield from create_ziyuan_fixture(browser_chrome, custEmployee, 'customer', 'rent', 'customer_rent_no', phone)


@pytest.fixture(scope="session", autouse=True)
def clean_customer_data_before_run():
    """
    UAT环境在用例执行前清理客源重复数据（仅非P0用例）
    生产环境（prod）跳过，避免误删线上数据
    """
    logger.info(f"[CleanCustomerData] 当前环境 CONFIG_NAME={CONFIG_NAME}")
    if CONFIG_NAME not in ('uat', 'debug'):
        logger.info("[CleanCustomerData] 非UAT环境，跳过清理")
        return

    from customer.page.CleanCustomerData import CleanCustomerData
    try:
        cleaner = CleanCustomerData()
        count = cleaner.clean()
        if count > 0:
            logger.info(f"[CleanCustomerData] UAT环境清理完成，共删除 {count} 条客源数据")
        else:
            logger.info("[CleanCustomerData] 无需清理，无匹配的客源数据")
        cleaner.close()
    except Exception as e:
        logger.warning(f"[CleanCustomerData] 清理失败（不影响用例执行）: {e}")


@pytest.hookimpl(hookwrapper=True)
def pytest_sessionstart():
    """
    清理之前的allure报告数据
    :return:
    """

    allure_report_dir = "report/allure-results"
    if os.path.exists(allure_report_dir):
        shutil.rmtree(allure_report_dir)
    os.makedirs(allure_report_dir, exist_ok=True)

    yield


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    失败截图报告
    :param
    item:
    :param
    call:
    :return:
    """

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "report", "screenshot")

    # 确保截图目录存在
    if not os.path.exists(report_dir):
        os.makedirs(report_dir, exist_ok=True)

    outcome = yield
    report = outcome.get_result()

    # 检查测试是否失败
    if report.when == "call" and report.failed:
        # 尝试多种方式获取页面对象
        page = None
        page_names = ["page", "agentLogin", "shopPage", "auditPage", "newPage", "proDetailPage", "customerDetail"]

        # 遍历所有可能的页面对象名称
        for page_name in page_names:
            page = item.funcargs.get(page_name)
            if page:
                break

        # 如果还获取不到，尝试从对象属性中获取
        if not page:
            for arg_name, arg_value in item.funcargs.items():
                # 检查对象是否有 page 属性
                if hasattr(arg_value, 'page'):
                    page = getattr(arg_value, 'page', None)
                    if page:
                        break
                # 检查对象本身是否是 Page 类型
                elif isinstance(arg_value, Page):
                    page = arg_value
                    break

        # 如果仍然没有获取到页面对象，尝试从 fixture 中获取
        if not page:
            # 检查是否有 fixture 返回了 Page 对象
            for arg_name, arg_value in item.funcargs.items():
                if isinstance(arg_value, Page):
                    page = arg_value
                    break

        if page:
            # 生成截图逻辑...
            test_name = report.nodeid.split("::")[-1].replace("()", "")
            current_time = now_str(fmt='%Y-%m-%d_%H-%M-%S')
            screenshot_file_name = f"{test_name}-{current_time}-failed.png"
            screenshot_file_path = os.path.join(report_dir, screenshot_file_name)

            try:
                print("截图时页面 URL:", page.url)
                page.wait_for_load_state("load", timeout=5000)
                page.screenshot(path=screenshot_file_path, full_page=True)
                with open(screenshot_file_path, "rb") as image_file:
                    allure.attach(
                        image_file.read(),
                        name=f"{test_name} failed at {current_time} screenshot",
                        attachment_type=allure.attachment_type.PNG
                    )
                print(f"失败截图已保存: {screenshot_file_path}")
            except Exception as e:
                print(f"保存失败截图时发生异常: {str(e)}")
        else:
            print("未能获取到页面对象，无法截图")
