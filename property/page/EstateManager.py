# -*- coding: utf-8 -*-
# @Time : 2025/9/5
# @Author : ruanyf1
from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class EstateManager(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # self.api = ServerApi()

    @UIlogging
    def open_estate_manager(self):
        """
        打开楼盘管理(管理后台)
        :return:
        """
        estateManLoc = self.page.locator("#app div").filter(has_text="楼盘管理")
        estateManLoc.wait_for(state="visible", timeout=2000)
        estateManLoc.click()

    @UIlogging
    def my_responsibility(self):
        """
        我的责任盘
        :return:
        """
        self.page.wait_for_load_state(state="load")
        estateManLoc = self.page.get_by_text("楼盘管理")
        estateManLoc.wait_for(state="visible", timeout=2000)
        estateManLoc.click()

    @UIlogging
    def check_take_look_feedback(self, page: Page):
        """
        带看管理-进入带看反馈/审核页面
        清除带看时间默认值后搜索，优先找"查看反馈"，再找"带看审核"，
        都找不到则返回 (None, None)（case 层跳过校验）
        :param page:
        :return: (page_obj, takeLookNo) 反馈/审核页面对象及带看编号，都找不到则返回 (None, None)
        """
        import re
        from urllib.parse import urlparse, parse_qs
        # 选择求购类型
        page.locator("div").filter(has_text=re.compile(r"^交易类型求购求租$")).get_by_placeholder("请选择").click()
        page.locator("li").filter(has_text="求购").click()
        # 清除带看时间默认值
        page.locator("div").filter(has_text=re.compile(r"^带看时间至$")).locator("i").nth(1).click()
        page.get_by_role("button", name="搜索").click()

        popup_page = None

        # 优先找"查看反馈"
        if page.get_by_text("查看反馈").first.is_visible(timeout=2000):
            with page.expect_popup() as page1_info:
                page.get_by_text("查看反馈").first.click()
            popup_page = page1_info.value

        # 兜底找"带看审核"
        if popup_page is None and page.get_by_text("带看审核").first.is_visible(timeout=2000):
            with page.expect_popup() as page2_info:
                page.get_by_text("带看审核").first.click()
            popup_page = page2_info.value

        if popup_page is None:
            return None, None

        # 从 URL 中解析 takeLookNo
        take_look_no = ""
        try:
            popup_page.wait_for_load_state("load")
            qs = parse_qs(urlparse(popup_page.url).query)
            take_look_no = (qs.get("takeLookNo") or [""])[0]
        except Exception:
            pass

        return popup_page, take_look_no

    @UIlogging
    def chocie_first_estate(self, channel: str) -> Page:
        """
        打开第一个楼盘详情
        :param channel: agent/manager
        :return:
        """
        xpath_map = {
            "manager": "//div[@class='flex-justify-between']//div[@class='flex-justify-flex-start']/span[2]",
            "agent": "//div[@class='flex-justify-flex-start']//div[@class='flex-justify-flex-start']/span[2]"
        }
        xpath = xpath_map.get(channel, "")

        estateLoc = self.page.locator(xpath)
        with self.page.expect_popup() as page_info:
            estateLoc.first.click()
        estatePage = page_info.value
        return estatePage
