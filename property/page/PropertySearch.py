# -*- coding: utf-8 -*-
# @Time : 2024/5/14 11:02
# @Author : ruanyf1
import logging
import re
from playwright.async_api import Page
from playwright.sync_api import Locator
from property.page.ServerApi import ServerApi
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging

logger = logging.getLogger(__name__)
"""
房源列表
"""


class PropertySearch(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def select_property_list(self, index: int, menu_name: str) -> None:
        """
        选择全部房源菜单
        :param index: index=0 二手 index=1 租赁
        :param menu_name: 房源菜单名称
        :return:
        """
        self.page.get_by_role("menuitem", name=menu_name).nth(index).click()

    @UIlogging
    def select_rent_property_list(self, newPage: Page, index: int, menu_name: str) -> None:
        """
        租赁房源详情，走该查询，限定整租房源
        :param index: index=0 管理端 index=1 经纪人端
        :param menu_name: 房源菜单名称
        :return:
        """
        if index == 0:
            newPage.get_by_text(text=menu_name).click()
            newPage.get_by_role("button", name="共享池类型").click()
            newPage.get_by_text("非共享池", exact=True).click()
        else:
            newPage.get_by_role("menuitem", name=menu_name).nth(index).click()
        newPage.get_by_role("button", name="出租类型").click()
        newPage.get_by_role("menuitem", name="整租").click()
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=500)
        newPage.get_by_role("button", name="搜索").first.click()

    @UIlogging
    def select_sale_property_list(self, newPage: Page) -> None:
        """
        管理后台买卖私盘房源
        :param newPage
        :return:
        """
        newPage.get_by_role("button", name="共享池类型").click()
        newPage.get_by_text("非共享池", exact=True).click()
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=500)
        newPage.get_by_role("button", name="搜索").click()

    @UIlogging
    def select_invalid_property(self, tradType: str = "买卖", reponsibilityFlag: bool = False) -> None:
        """
        二手筛选无效房源+划盘内+无电话
        @tradType 买卖 整租 合租
        @reponsibilityFlag 是否是责任盘
        :return:
        """
        self.page.wait_for_timeout(timeout=1000)
        self.page.get_by_role("button", name="状态 ").click()
        self.page.locator("div").filter(has_text=re.compile(r"^无效$")).nth(2).click()
        self.page.get_by_text("范围：").click()
        self.page.get_by_role("button", name="划盘情况 ").click()
        self.page.get_by_text("划盘内").click()
        self.page.get_by_role("button", name="电话状态 ").click()
        self.page.get_by_text("无号码").click()

        if reponsibilityFlag:
            self.page.get_by_text("展开").click()
            self.page.get_by_role("button", name="战略情况 ").click()
            self.page.get_by_text("主营盘").click()
            self.page.wait_for_timeout(timeout=500)
            self.page.get_by_role("button", name="责任盘 ").click()
            self.page.locator("div").filter(has_text=re.compile(r"^我的责任盘$")).nth(2).click()
        elif tradType == "买卖":
            self.page.get_by_text("展开").click()
            self.page.get_by_role("button", name="战略情况 ").click()
            self.page.get_by_text("非责非主").click()
        elif tradType == "合租":
            self.page.get_by_role("button", name="户型 ").click()
            self.page.locator("div").filter(has_text=re.compile(r"^一室$")).nth(2).click()
            self.page.get_by_text("二室").click()
            self.page.get_by_text("三室").click()
            self.page.locator("div").filter(has_text=re.compile(r"^四室$")).nth(2).click()
            self.page.locator("div").filter(has_text=re.compile(r"^五室$")).nth(2).click()
            self.page.locator("div").filter(has_text=re.compile(r"^五室以上$")).nth(2).click()

        # self.page.get_by_placeholder("楼盘名称/地址").click()
        # self.page.get_by_placeholder("楼盘名称/地址").fill("英伦风尚")
        # self.page.get_by_text("小区 英伦风尚 松江 - 九亭").click()
        # self.page.get_by_placeholder("楼号").click()
        # self.page.get_by_placeholder("楼号").fill("7")
        # self.page.get_by_text("号（涞坊路1033弄7号）").click()

        # UAT 环境不稳定，为保证多次查询能查到数据，循环搜索
        # 未达到次数上限前，一旦发现列表有结果元素，就停止继续点击搜索
        max_attempts = 5
        result_loc = self.page.locator("css=#listWrapper section").get_by_role("img").first
        for i in range(max_attempts):
            self.page.get_by_role("button", name="搜索").click()
            self.page.wait_for_timeout(timeout=500)
            if result_loc.count() > 0:
                break
            if i < max_attempts - 1:
                self.page.wait_for_timeout(timeout=500)

    @UIlogging
    def select_my_property(self, ) -> None:
        """
        房源管理-二手房源-我的房源
        :return:
        """
        self.navigate_to_property_management()
        self.page.get_by_role("menuitem", name="我的房源").click()

    @UIlogging
    def select_property_byNo(self, propertyEfftiveNo: str, trade_type: str = None, status: str = None) -> None:
        """
        我的房源-根据房源编号查询
        :param newPage:
        :param status : 针对房源状态筛选
        :param propertyEfftiveNo: 房源编号
        :param trade_type  租赁 、 买卖
        :return:
        """

        self.navigate_to_property_management()

        # 页面加载缓冲
        self.page.wait_for_timeout(timeout=2000)

        if trade_type == "买卖":
            self.page.get_by_role("menuitem", name="部门房源").click()
        else:
            self.page.wait_for_timeout(timeout=1000)
            self.page.get_by_text("租赁房源").click()
            self.page.get_by_role("menuitem", name="部门房源").nth(1).click()

        self.page.get_by_placeholder("房源编号").click()
        self.page.get_by_placeholder("房源编号").fill(propertyEfftiveNo)

        if (status):
            self.page.locator("li").filter(has_text=re.compile(r"^上架$")).locator("i").click()
        self.page.get_by_role("button", name="搜索").click()

    @UIlogging
    def has_propery_data(self, page: Page) -> bool:
        """
        房源列表是否有数据
        :param page:
        :return:
        """
        # 列表判空：避免无数据时点击报错
        list_locator = page.locator("css=#listWrapper section")
        if not self.has_list_data(list_locator):
            logger.warning("房源列表无数据，跳过点击第一套房源")
            return False
        return True

    @UIlogging
    def choice_first_property(self, ) -> Page:
        """
        选择列表第一套房源，并打开房源详情
        :return: 房源详情页 Page
        """
        list_locator = self.page.locator("css=#listWrapper section")
        with self.page.expect_popup() as newPage:
            list_locator.get_by_role("img").first.click()
        properyDetailPage = newPage.value

        # 统一处理房源详情页弹框
        self.close_popup(properyDetailPage, "Close")

        return properyDetailPage

    @UIlogging
    def api_property_search(self, headers: dict, propertyEffectiveNo: str, tradeType: int) -> dict:
        """
        房源列表查询接口
        :param headers:
        :param roomNo:
        :param tradeType: 0未知 1出售/求购 2出租/求租
        :return:
        """
        api = ServerApi()
        newProperty = api.property_search(headers=headers, tradeType=tradeType, propertyEffectiveNo=propertyEffectiveNo)
        return newProperty['data']['records']

    @UIlogging
    def select_entrust_property(self, newPage: Page, property_effective_no, entrust_type) -> Locator:
        """
        查询委托房源
        :param newPage:
        :param property_effective_no:
        :param entrust_type: 挂牌委托、vip委托、无委托
        :return:
        """
        newPage.wait_for_timeout(2000)  # 等待数据标签回写
        newPage.get_by_placeholder("房源编号").click()
        newPage.get_by_placeholder("房源编号").fill(property_effective_no)
        newPage.locator("span").filter(has_text="展开").locator("i").click()
        newPage.get_by_role("button", name="委托 ").click()
        newPage.get_by_role("tooltip").get_by_text(entrust_type.lower()).click()
        newPage.get_by_role("button", name="搜索").click()
        newPage.wait_for_timeout(2000)  # 等待数据标签回写
        return newPage.locator("#listWrapper section").get_by_text(entrust_type, exact=True)

    @UIlogging
    def property_search_follow(self, ) -> tuple:
        """
        房源列表跟进
        :return: (电话号码, 是否真实号码次数用尽脱敏) 元组
        """
        phoneNum = ""
        times_exhausted = False
        self.page.get_by_role("button", name="跟进").first.click()
        try:
            self.page.get_by_text("号码管理").click()
            self.page.get_by_role("button", name="关闭").click()
            self.page.get_by_text("真实号码", exact=True).first.dispatch_event("click")
            self.page.wait_for_timeout(300)

            # 检测是否真实号码次数用尽（el-message--error 提示，会自动消失）
            # 次数用尽时无法查看全号，页面仅展示脱敏号码（如 177****3663）
            times_exhausted = self.page.get_by_text(
                "您今天的查看次数已经用尽，请明天再试。"
            ).first.is_visible()
            if times_exhausted:
                logging.info(f"[property_search_follow] 真实号码次数用尽，返回脱敏号码: {phoneNum}")

            # 等待文本内容更新
            phoneLoc = self.page.locator("xpath=//div[1]/dd/span[1]")
            self.page.wait_for_timeout(500)
            current_text = phoneLoc.first.text_content(timeout=1000)
            phoneNum = current_text.strip() if current_text else ""
            self.page.locator("label").filter(has_text="理盘").click()

            # 跟进改了交互
            # self.page.locator(".tw-phone-icon").first.click()
            self.page.wait_for_timeout(1000)
        finally:
            # 确保关闭所有弹框，避免因异常中断导致后续用例失败
            self.close_popup(self.page, "Close")
        return phoneNum, times_exhausted

    @UIlogging
    def property_search_follow_manager(self, ):
        """
        管理后台列表跟进（不校验真实号）
        :return:
        """
        self.page.get_by_role("button", name="跟进").first.click()
        try:
            self.page.get_by_text("号码管理").click()
            self.page.get_by_role("button", name="关闭").click()
            self.page.get_by_text("真实号码").first.click(timeout=1000)

            self.page.locator("label").filter(has_text="理盘").click()
            # 跟进模块改动，不再需要点击号码按钮拨打
            # self.page.locator(".tw-phone-icon").first.click()
            self.page.wait_for_timeout(1000)
            self.page.mouse.click(600, 600)
        finally:
            # 确保关闭所有弹框，避免因异常中断导致后续用例失败
            self.close_popup(self.page, "Close")

    @UIlogging
    def property_has_label(self, newPage: Page, labelName: str) -> bool:
        """
        检查房源列表，房源信息是否是否存在labelName标签
        :return:
        """
        flag = False
        newPage.wait_for_timeout(500)
        if newPage.locator("#listWrapper section").first.get_by_text(labelName, exact=True).count() > 0:
            flag = True
        return flag

    @UIlogging
    def property_search_follow_with_attachment(self, newPage: Page, content: str, image_path: str) -> None:
        """
        房源列表-跟进（理盘+附件）
        :param newPage:
        :param content: 跟进内容（10~500字）
        :param image_path: 附件图片路径
        :return:
        """
        # 点击列表跟进按钮
        newPage.get_by_role("button", name="跟进").first.click()

        try:
            # 填写跟进内容
            newPage.get_by_placeholder("请输入10~500").click()
            newPage.get_by_placeholder("请输入10~500").fill(content)
            # 选择理盘
            newPage.locator("label").filter(has_text="理盘").click()
            # 上传附件（调用 BasePage 通用上传方法）
            self.upload_file(newPage, image_path, "input[type='file']", 1000, 1000)
            # 提交
            newPage.wait_for_timeout(1500)
            newPage.get_by_role("button", name="提交").click()
            # 等待跟进数据回写（后端/ES 异步写入，避免立即进详情查不到）
            newPage.wait_for_timeout(500)
        finally:
            # 确保关闭所有弹框，避免异常中断
            self.close_popup(newPage, "Close")
