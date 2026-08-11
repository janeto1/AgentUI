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
    失败截图报告（钩子方式，无需在每个断言处编写）
    当 call 阶段失败（即测试方法中 assert 失败）时，自动对所有仍处于打开状态的页面对象截图，
    并附加到 allure 报告中。这样能精确捕获失败现场页面（如房源详情页），
    而不会因 teardown 关闭子页面后只截到主列表页。
    :param item: 测试用例对象
    :param call: 测试阶段（setup / call / teardown）
    :return:
    """

    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "report", "screenshot")

    # 确保截图目录存在
    if not os.path.exists(report_dir):
        os.makedirs(report_dir, exist_ok=True)

    outcome = yield
    report = outcome.get_result()

    # 仅在测试用例主体（call）失败时截图；此时 teardown 尚未执行，所有子页面仍在
    if report.when != "call" or not report.failed:
        return

    test_name = report.nodeid.split("::")[-1].replace("()", "")
    current_time = now_str(fmt='%Y-%m-%d_%H-%M-%S')

    # 1. 收集所有页面对象：遍历 funcargs，找出所有 Playwright Page 实例（含主页面与子页面）
    pages = []
    seen = set()

    # 优先读取 item.instance.pages_to_cleanup
    test_instance = getattr(item, "instance", None)
    if test_instance and hasattr(test_instance, "pages_to_cleanup"):
        page_list = test_instance.pages_to_cleanup
        if isinstance(page_list, list) and len(page_list) > 0:
            latest_page = page_list[-1]  # 只取最后一个实例的页面
            if isinstance(latest_page, Page):
                page_id = id(latest_page)
                if page_id not in seen:
                    seen.add(page_id)
                    pages.append(("biz_latest_page", latest_page))

    for arg_name, arg_value in item.funcargs.items():
        candidates = []
        # 直接是 Page 类型
        if isinstance(arg_value, Page):
            candidates.append(arg_value)
        # 对象持有 .page 属性（如各种 Page Object）
        elif hasattr(arg_value, 'page') and isinstance(getattr(arg_value, 'page', None), Page):
            candidates.append(getattr(arg_value, 'page'))

        for p in candidates:
            page_id = id(p)
            # 去重，跳过已经从pages_to_cleanup收集过的页面
            if page_id in seen:
                continue
            seen.add(page_id)
            pages.append((arg_name, p))

    if not pages:
        print("未能获取到任何页面对象，无法截图")
        return

    # 2. 对每个仍打开的页面截图并 attach 到 allure
    for arg_name, p in pages:
        try:
            if p.is_closed():
                print(f"[截图跳过] 页面 {arg_name} 已关闭")
                continue
            # 打印真实页面URL用于调试校验
            print(f"【{arg_name}】截图时页面URL:", p.url)
            p.wait_for_load_state("load", timeout=5000)
            screenshot_bytes = p.screenshot(full_page=True)
            allure.attach(
                screenshot_bytes,
                name=f"{test_name}-{arg_name}-failed-{current_time}",
                attachment_type=allure.attachment_type.PNG
            )
            # 同时落盘一份，方便本地排查
            screenshot_file_path = os.path.join(report_dir, f"{test_name}-{arg_name}-{current_time}-failed.png")
            with open(screenshot_file_path, "wb") as f:
                f.write(screenshot_bytes)
            print(f"失败截图已保存: {screenshot_file_path}")
        except Exception as e:
            print(f"保存页面 {arg_name} 失败截图时发生异常: {str(e)}")
