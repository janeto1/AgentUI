# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import logging
import re

from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class AnYuanSearch(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def create_anyuan(self, newPage: Page) -> Page:
        """
        创建二手案源
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text("创建二手案源").click()
        anyuanPage = page_info.value
        self.check_page(anyuanPage)
        return anyuanPage

    def edit_anyuan(self, newPage: Page, propertyNo: str):
        """
        编辑二手案源
        :param newPage:
        :return:
        """
        logger = logging.getLogger(__name__)
        newPage.wait_for_timeout(1000)
        newPage.get_by_placeholder("请输入房源编号获取房源信息").click()
        newPage.get_by_placeholder("请输入房源编号获取房源信息").fill(propertyNo)
        newPage.get_by_role("button", name="获取房源").click()
        newPage.get_by_label("是否第三方：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_label("是否有内购：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_role("button", name="确定").click()
        newPage.pause()
        target_frame = None
        for frame in newPage.frames:
            if "tradeLoad" in frame.url:
                target_frame = frame
                break
        if target_frame:
            trade_no_cn = target_frame.locator("text=交易编号").text_content().strip()
            trade_no = trade_no_cn.split("：")[-1].strip()
            print("交易编号:", trade_no)
            logger.info(f"交易编号:{trade_no}", )
        newPage.get_by_role("button", name="完成").click()
        self.close_page(newPage)

    @UIlogging
    def choice_first_trade(self, newPage: Page, keyword: str) -> Page:
        """
        交易列表选择第一个案子
        :param newPage:
        :param keyword: MT31、ZT31、NT0 二手、租赁、一手
        :return:
        """
        tradeDetail = None
        newPage.wait_for_timeout(1000)
        for frame in newPage.frames:
            if "trade?url=tradeList" in frame.url:
                target_frame = frame
                break
        locator = target_frame.get_by_text(keyword).nth(0)
        if locator.count() > 0:
            with newPage.expect_popup() as popup_info:
                locator.first.click()
            tradeDetail = popup_info.value
        return tradeDetail
