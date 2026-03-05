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
from utils.SessionManager import GlobalSessionManager
from customer.testcase.AddCustomer import AddCustomer
from typing import Any, Generator, NamedTuple, TYPE_CHECKING

if TYPE_CHECKING:
    from login.page.HomePage import HomePage
    from login.page.Login import Login

# 初始化全局日志对象
logger = GlobalLoggingDriver.get_instance().get_logger()


class SessionBundle(NamedTuple):
    """
    角色会话捆绑包
    :param page: 页面对象
    :param login: 登录页面对象
    :param home_page: 首页页面对象
    :param login_name: 登录名称
    """
    page: 'Page'
    login: 'Login'
    home_page: 'HomePage'
    login_name: str


@pytest.fixture(scope="session")
def browser_chrome():
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False, args=["--start-maximized"])
    yield browser
    browser.close()
    p.stop()


@pytest.fixture(scope="session")
def role_sessions(browser_chrome):
    """
    为每个角色创建独立的浏览器上下文（session 级别）
    整个测试周期只创建一次，不同角色之间互不干扰
    :param browser_chrome:
    :return: {role_name: {'context': context, 'page': page}}
    """
    # 定义所有可能的角色
    # roles = ['agent', 'shop', 'zj', 'fz', 'syz', 'ml']
    roles = ['agent', 'shop', 'zj']
    sessions = {}

    for role in roles:
        context = browser_chrome.new_context(no_viewport=True)
        page = context.new_page()
        sessions[role] = {'context': context, 'page': page}
        # 注册到会话管理器
        GlobalSessionManager.register_role(role, context, page)

    yield sessions

    # 清理所有会话
    GlobalSessionManager.close_all()


@pytest.fixture(scope="class")
def page(browser_chrome, request) -> Generator[Page, Any, None]:
    """
    创建一个浏览器上下文，并返回一个页面对象
    支持两种模式：
    1. 独立模式：创建新的浏览器上下文（默认）
    2. 角色会话模式：如果测试请求了角色 session fixture，则复用该角色的 page
    
    :param browser_chrome:
    :param request: pytest request 对象，用于获取当前测试的 fixture 信息
    :return:
    """
    # 检查当前测试是否使用了角色 session fixture
    # 通过检查 request.fixturenames 判断
    role_session_map = {
        'agent_session': 'agent',
        'shop_session': 'shop',
        'zj_session': 'zj'
    }

    # 查找是否有角色 session fixture
    used_role = None
    for fixture_name, role_name in role_session_map.items():
        if fixture_name in request.fixturenames:
            used_role = role_name
            break

    # 如果有角色 session，复用该角色的 page；否则创建独立的 page
    if used_role:
        # 从 GlobalSessionManager 获取已注册的角色 page
        page = GlobalSessionManager.get_page(used_role)
        if page:
            logger.debug(f"[page] 复用角色 '{used_role}' 的 session page")
        else:
            # Fallback: 创建独立 page
            context = browser_chrome.new_context(no_viewport=True)
            page = context.new_page()
            logger.warning(f"[page] 未找到角色 '{used_role}' 的 session，创建独立 page")
            yield page
            page.close()
            context.close()
            return
    else:
        # 独立模式：创建新的浏览器上下文
        context = browser_chrome.new_context(no_viewport=True)
        page = context.new_page()
        logger.debug("[page] 创建独立 page")
        yield page
        page.close()
        context.close()
        return

    # 复用角色 session 的 page
    yield page


@pytest.fixture(scope="class")
def login(page):
    """
    初始化登录对象
    :param page:
    :return:
    """
    return Login(page)


# ========== 角色级别的 fixture（每个角色只登录一次）==========
# 适用场景：P0 用例，需要聚合登录，减少重复登录耗时

@pytest.fixture(scope="class")
# def agent_session(role_sessions)-> Generator[SessionBundle, Any, None]:
def agent_session(role_sessions) -> None:
    """
    经纪人登录控制，（session 级别，只登录一次）
    :param role_sessions:
    :return: SessionBundle - 包含 page, login, homePage, loginName
    """
    role = 'agent'
    session_page = role_sessions[role]['page']

    # 初始化账户信息
    employee = EmployeeCards(session_page)
    proEmployee = employee.employee_cards(user=P_AGENT_ACCT, pwd=P_AGENT_PWD_ENTRY, empNo=P_AGENT_NO)

    # 检查是否已登录
    if not GlobalSessionManager.is_logged_in(role):
        logger.info(f"\n{'=' * 60}")
        logger.info(f"[首次] {role} 角色执行登录...")
        logger.info(f"{'=' * 60}\n")

        role_login = Login(session_page)
        role_login.agent_login(
            proEmployee.agentAcct,
            proEmployee.agentPwd,
            proEmployee.agentRole
        )

        # 标记为已登录
        user_info = {
            'userName': proEmployee.agentAcct,
            'role': role,
            'empNo': proEmployee.agentEmpNo,
            'name': proEmployee.agentName
        }

        GlobalSessionManager.mark_logged_in(role, user_info)
    else:
        logger.info(f"\n[复用] {role} 角色已登录，复用会话\n")

    # yield SessionBundle(
    #     page=session_page,
    #     login=Login(session_page),
    #     home_page=HomePage(session_page),
    #     login_name=proEmployee.agentName
    # )


@pytest.fixture(scope="class")
def shop_session(role_sessions) -> Generator[SessionBundle, Any, None]:
    """
    店长角色登录 fixture（session 级别，只登录一次）
    :param role_sessions:
    :return: SessionBundle - 包含 page, login, homePage, loginName
    """
    role = 'shop'
    session_page = role_sessions[role]['page']

    # 初始化账户信息
    employee = EmployeeCards(session_page)
    proEmployee = employee.employee_cards(user=P_AGENT_ACCT, pwd=P_AGENT_PWD_ENTRY, empNo=P_AGENT_NO)

    # 检查是否已登录
    if not GlobalSessionManager.is_logged_in(role):
        logger.info(f"\n{'=' * 60}")
        logger.info(f"[首次] {role} 角色执行登录...")
        logger.info(f"{'=' * 60}\n")

        role_login = Login(session_page)
        role_login.agent_login(
            proEmployee.shopAcct,
            proEmployee.shopPwd,
            proEmployee.shopRole
        )

        user_info = {
            'userName': proEmployee.shopAcct,
            'role': role,
            'empNo': proEmployee.shopEmpNo,
            'name': proEmployee.shopName
        }
        GlobalSessionManager.mark_logged_in(role, user_info)
    else:
        logger.info(f"\n[复用] {role} 角色已登录，复用会话\n")

    yield SessionBundle(
        page=session_page,
        login=Login(session_page),
        home_page=HomePage(session_page),
        login_name=proEmployee.shopName

    )


@pytest.fixture(scope="class")
def zj_session(role_sessions) -> Generator[SessionBundle, Any, None]:
    """
    总监角色登录 fixture（class级别，但通过 GlobalSessionManager 实现 session 效果）
    :param role_sessions:
    :return: SessionBundle - 包含 page, login, homePage, loginName
    """
    role = 'zj'
    session_page = role_sessions[role]['page']

    # 初始化账户信息
    employee = EmployeeCards(session_page)
    proEmployee = employee.employee_cards(user=P_AGENT_ACCT, pwd=P_AGENT_PWD_ENTRY, empNo=P_AGENT_NO)

    # 检查是否已登录
    if not GlobalSessionManager.is_logged_in(role):
        logger.info(f"\n{'=' * 60}")
        logger.info(f"[首次] {role} 角色执行登录...")
        logger.info(f"{'=' * 60}\n")

        role_login = Login(session_page)
        role_login.agent_login(
            proEmployee.zjAcct,
            proEmployee.zjPwd,
            proEmployee.zjRole
        )

        user_info = {
            'userName': proEmployee.zjAcct,
            'role': role,
            'empNo': proEmployee.zjEmpNo,
            'name': proEmployee.zjName
        }
        GlobalSessionManager.mark_logged_in(role, user_info)
    else:
        logger.info(f"\n[复用] {role} 角色已登录，复用会话\n")

    yield SessionBundle(
        page=session_page,
        login=Login(session_page),
        home_page=HomePage(session_page),
        login_name=proEmployee.zjName
    )


@pytest.fixture(scope="class")
def homePage(page):
    """
    初始化首页（Class级别 - 手动控制模式）
    :param page: class级别的 page
    :return:
    """
    return HomePage(page)


@pytest.fixture(scope="class")
def proEmployee(page):
    """
    初始化房源经纪人
    :param page:
    :return:
    """
    employee = EmployeeCards(page)
    yield employee.employee_cards(user=P_AGENT_ACCT, pwd=P_AGENT_PWD_ENTRY, empNo=P_AGENT_NO)


@pytest.fixture(scope="class")
def custEmployee(page):
    """
    初始化客户经纪人
    :param page:
    :return:
    """
    employee = EmployeeCards(page)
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
    :param page:
    :return:
    """
    params = getattr(request, 'param', {})
    user = params.get('empAcct')
    pwd = params.get('empPwd')
    empNo = params.get('empNo')
    employee = EmployeeCards(page)
    yield employee.employee_cards(user=user, pwd=pwd, empNo=empNo)


def create_ziyuan_fixture(browser_chrome, employees, ziyuan_type, trade_type, screenshot_name, phone=None):
    """
    创建房客fixture的通用函数
    :param browser_chrome:
    :param ziyuan_type: property customer
    :param trade_type:  sale rent single
    :param screenshot_name: 截图名称
    :return:
    """
    context = browser_chrome.new_context(no_viewport=True)
    page = context.new_page()
    ziyuan_no = None
    try:
        if ziyuan_type == 'property':
            upshelf = PropertyUpShelf(page)
            if trade_type == 'sale':
                property_no = upshelf.sale_property_upshelf(employees)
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
def property_efftive_no(browser_chrome, proEmployee):
    """
    前置生成二手房源编号
    :param browser_chrome:
    :return:
    """
    yield from create_ziyuan_fixture(browser_chrome, proEmployee, 'property', 'sale', 'property_sale_no')


@pytest.fixture(scope="class")
def property_rent_no(browser_chrome, proEmployee):
    """
    前置生成租赁房源编号
    :param browser_chrome:
    :return:
    """
    yield from create_ziyuan_fixture(browser_chrome, proEmployee, 'property', 'rent', 'property_rent_no')


@pytest.fixture(scope="class")
def property_single_no(browser_chrome, proEmployee):
    """
    前置生成租赁-合租房源编号
    :param browser_chrome:
    :return:
    """
    yield from create_ziyuan_fixture(browser_chrome, proEmployee, 'property', 'single', 'property_single_no')


@pytest.fixture(scope="class")
def customer_sale_no(browser_chrome, custEmployee, request):
    """
    前置生成二手房源编号
    使用样例：
    @pytest.mark.parametrize("customer_sale_no", [{"phone": "13917141480"}],indirect=True)
    def test_check_common_entrust(self, customer_sale_no) -> None:
        print(customer_sale_no)
    :param browser_chrome:
    :return:
    """
    params = getattr(request, 'param', {})
    phone = params.get('phone')
    yield from create_ziyuan_fixture(browser_chrome, custEmployee, 'customer', 'sale', 'customer_sale_no', phone)


@pytest.fixture(scope="class")
def customer_rent_no(browser_chrome, custEmployee, request):
    """
    前置生成租赁房源编号
    :param browser_chrome:
    :return:
    """
    params = getattr(request, 'param', {})
    phone = params.get('phone')
    yield from create_ziyuan_fixture(browser_chrome, custEmployee, 'customer', 'rent', 'customer_rent_no', phone)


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
    :param item:
    :param call:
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
