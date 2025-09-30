# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import logging
from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class AnYuanSearch(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)



    @UIlogging
    def choice_first_trade(self, newPage: Page, keyword: str) -> Page:
        """
        交易列表选择第一个案子
        :param newPage:
        :param keyword: MT31、ZT31、NT0 二手、租赁、一手
        :return:
        """
        tradeDetail = None
        newPage.wait_for_timeout(2000)
        for frame in newPage.frames:
            if "trade?url=" in frame.url:
                target_frame = frame
                break
        locator = target_frame.get_by_text(keyword).nth(0)
        if locator.count() > 0:
            with newPage.expect_popup() as popup_info:
                locator.first.click()
            tradeDetail = popup_info.value
        return tradeDetail
