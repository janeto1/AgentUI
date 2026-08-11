# -*- coding: utf-8 -*-
# @Time : 2025/8/20
# @Author : ruanyf1
import re
from playwright.async_api import Page
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging

"""
经纪人首页
"""


class HomePage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def open_flow_center(self, newPage: Page, list_name: str) -> Page:
        """
        点击首页流程，打开流程中心
        :param newPage:
        :param list_name:
        :return:
        """
        # 兼容新首页
        # newPage.locator("xpath=//*[@id='app']//div[contains(text(),' 流程')]").click()
        newPage.locator("#app li").filter(has_text="流程").get_by_role("img").click()
        with self.page.expect_popup() as page_info:
            self.page.get_by_text(list_name).click()
            flowSearchPage = page_info.value
        self.check_page(flowSearchPage)
        return flowSearchPage

    @UIlogging
    def write_board(self, newPage: Page, content: str):
        """
        白板点击检查
        :param newPage:
        :return:
        """
        newPage.get_by_role("textbox", name="请选择").first.click()
        if content == "自定义":
            newPage.get_by_text(content, exact=True).click()
        else:
            newPage.get_by_text(content, exact=True).nth(1).click()

    @UIlogging
    def write_board_new(self, newPage: Page, content: str):
        """
        首页升级 - 经纪人空间 白板点击检查 20260225
        :param newPage:
        :return:
        """
        newPage.locator("#anchor-whiteboard").get_by_role("textbox", name="请选择").first.click()
        if content == "自定义":
            newPage.get_by_text(content, exact=True).click()
        else:
            newPage.get_by_text(content, exact=True).nth(1).click()

    @UIlogging
    def write_board_manager_new(self, newPage: Page, content: str):
        """
        首页升级 - 管理后台 白板点击检查 20260226
        :param newPage:
        :return:
        """
        newPage.locator("#anchor-whiteboard").get_by_role("textbox", name="请选择").first.click()
        newPage.get_by_text(content, exact=True).click()

    @UIlogging
    def write_board_manager(self, newPage: Page, content: str):
        """
        管理后台白板点击检查
        :param newPage:
        :return:
        """
        newPage.get_by_role("textbox", name="请选择").first.click()
        newPage.get_by_text(content, exact=True).click()

    @UIlogging
    def write_board_manager_match_new(self, newPage: Page, content: str):
        """
        首页升级 - 管理后台 白板点击检查 20260226 - 模糊
        :param newPage:
        :return:
        """
        newPage.locator("#anchor-whiteboard").get_by_role("textbox", name="请选择").first.click()
        newPage.locator("li").filter(has_text=re.compile(f"^{content}$")).click()

    @UIlogging
    def write_board_manager_match(self, newPage: Page, content: str):
        """
        管理后台白板点击检查 - 模糊
        :param newPage:
        :return:
        """
        newPage.get_by_role("textbox", name="请选择").click()
        newPage.locator("li").filter(has_text=re.compile(f"^{content}$")).click()

    @UIlogging
    def home_keyword_exact(self, newPage: Page, tab_name: str) -> None:
        """
        精确搜索关键词：业绩、商机、权益、责任
        :param newPage:
        :param tab_name:
        :return:
        """
        tab_loc = newPage.get_by_text(tab_name, exact=True).first
        # 主动等待元素可见，10秒超时
        tab_loc.wait_for(state="visible", timeout=10000)
        tab_loc.click()

    @UIlogging
    def home_keyword_match(self, newPage: Page, tab_name: str) -> None:
        """
        模糊搜索关键词：业绩排名
        :param newPage:
        :param tab_name:
        :return:
        """
        newPage.get_by_text(tab_name, exact=False).first.click()

    @UIlogging
    def home_newpage(self, newPage: Page, tab_name: str) -> Page:
        """
        精确匹配：考勤、积分
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(tab_name, exact=True).first.click()
        homeNewPage = page_info.value
        homeNewPage.wait_for_load_state("load")  # 等待页面加载完成
        return homeNewPage

    @UIlogging
    def home_newpage_match(self, newPage: Page, tab_name: str, index: int = 0) -> Page:
        """
        模糊匹配：积分
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(tab_name, exact=False).nth(index).click()
        homeNewPage = page_info.value
        homeNewPage.wait_for_load_state("load")  # 等待页面加载完成
        return homeNewPage

    @UIlogging
    def home_newpage_locator(self, newPage: Page, loc_str: str) -> Page:
        """
        跟进loc定位打开新页面：人员盘点
        :param newPage:
        :param loc_str:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.locator(loc_str).first.click()
        homeNewPage = page_info.value
        homeNewPage.wait_for_load_state("load")  # 等待页面加载完成
        return homeNewPage

    @UIlogging
    def home_group_board(self, newPage: Page) -> int:
        """
        管理后台- 店组下钻
        :return:
        """
        # uat调试数据
        # newPage.pause()
        # newPage.get_by_role("textbox", name="选择日期").click()
        # newPage.get_by_role("button", name="7 月").click()
        # newPage.get_by_text("二月", exact=True).click()
        # newPage.get_by_text("3", exact=True).first.click()
        groupLoc = newPage.get_by_role("cell", name=re.compile(r".*）人$")).locator("div")
        groupLoc.first.wait_for(state="visible", timeout=2000)
        groupCnt = groupLoc.count()
        groupLoc.first.click()
        return groupCnt

    @UIlogging
    def home_locator(self, newPage: Page, locatorStr: str = None) -> None:
        """
        根据页面路径定位，支持xpath、css
        :param newPage:
        :return:
        """
        loc = newPage.locator(locatorStr).last
        loc.wait_for(state="visible", timeout=1000)
        loc.click()

    @UIlogging
    def home_locator_count(self, newPage: Page, locatorStr: str = None) -> int:
        """
        根据页面路径定位，返回统计数字
        :param newPage:
        :param locatorStr: 定位器字符串
        :return: 提取的数字
        """
        return self.get_content_by_int(newPage, locatorStr)

    @UIlogging
    def add_work_schedule(self, newPage: Page) -> None:
        """
        添加个人行程
        :param newPage:
        :return:
        """
        # newPage.locator("#app").get_by_text("添加行程").click()
        newPage.locator("span").filter(has_text="添加行程").click()

    @UIlogging
    def get_text_by_index(self, newPage: Page, textName: str) -> None:
        """
        经纪人空间，个人信息入口：包含档案、考勤、积分等 get_text_by_index
        :param newPage:
        :return:
        """
        newPage.get_by_text(textName).nth(1).click()

    @UIlogging
    def get_personal_information(self, newPage: Page, accountName: str) -> None:
        """
        管理后台：考勤入口
        :param newPage:
        :return:
        """
        newPage.locator(".el-avatar-header").click()
        # newPage.locator("span").filter(has_text=accountName).get_by_role("img").click()
        # newPage.locator("div").filter(has_text=re.compile(rf"^{accountName}$")).first.click()

    @UIlogging
    def shop_group_schedule(self, newPage: Page) -> None:
        """
        店组行程
        :param newPage:
        :return:
        """
        newPage.locator("div").filter(has_text=re.compile(r"^每日必做 每日必管 组内行程$")).locator("div").click()

    @UIlogging
    def shop_new_video(self, newPage: Page) -> None:
        """
        店组-新媒体
        :param newPage:
        :return:
        """
        newPage.locator("section").get_by_text("新媒体").click()

    @UIlogging
    def mannager_select_dept(self, newPage: Page, source: str) -> None:
        """
        管理后台选择第一个店组
        :param newPage:
        :param source: left 左侧架构, middle 中间架构
        :return:
        """
        existDept = False
        try:
            if source == "left":
                newPage.get_by_placeholder("部门").click()
            else:
                newPage.get_by_role("textbox", name="请选择", exact=False).last.click()

            # 点击一级架构
            firstLoc = "(//div[@class='el-cascader-panel'])[last()]/div[1]//li[1]"
            if newPage.locator(firstLoc).count() > 0:
                newPage.locator(firstLoc).click()
                newPage.wait_for_timeout(timeout=500)
                # 点击二级架构
                secondLoc = "(//div[@class='el-cascader-panel'])[last()]/div[2]//li[1]"
                if newPage.locator(secondLoc).count() > 0:
                    newPage.locator(secondLoc).click()
                    existDept = True
            return existDept
        except Exception as e:
            # 元素不存在不影响执行
            return existDept

    @UIlogging
    def manager_locator_home_page(self, newPage: Page, role: str = 'agent') -> None:

        """
        管理后台 - 定位首页
        :param newPage:
        :return:
            """

        try:
            mainLoc = newPage.get_by_text("个人中心").first.is_visible(timeout=1000)
            if not mainLoc:
                self.open_menu(newPage)
            else:
                subLoc = newPage.get_by_role("menuitem", name="首页").first.is_visible(timeout=1000)
                if subLoc:
                    return
            newPage.get_by_text("个人中心").click()
            newPage.get_by_role("menuitem", name="首页").click()
            self.close_home_popup_by_role(newPage, role)
            self.open_menu(newPage)

        except Exception as e:
            pass

    @UIlogging
    def agent_locator_home_page(self, newPage: Page, role: str = 'agent') -> None:

        """
        经纪人 - 定位首页
        :param newPage:
        :return:
            """

        try:
            newPage.get_by_text("首页").click()
            self.close_home_popup_by_role(newPage, role)
        except Exception as e:
            pass

    @UIlogging
    def close_flow_popup(self, newPage: Page) -> None:
        """
        关闭待办流程提示框
        :param newPage:
        :param role:
        :return:
        """
        flowLoc = newPage.locator("div").filter(has_text=re.compile(r"^您有\d{1,2}条流程待处理去处理$")).locator("i")
        if flowLoc.count() > 0:
            flowLoc.click()
