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

        # 轮询所有 frame（含嵌套子 iframe），等待关键词出现
        max_wait = 15000
        poll_interval = 1000
        elapsed = 0

        while elapsed < max_wait:
            for frame in newPage.frames:
                try:
                    locator = frame.get_by_text(keyword).first
                    if locator.count() > 0:
                        with newPage.expect_popup() as popup_info:
                            locator.click()
                        tradeDetail = popup_info.value
                        return tradeDetail
                except Exception:
                    continue
            newPage.wait_for_timeout(poll_interval)
            elapsed += poll_interval

        logging.error(f"等待 {max_wait}ms 后仍未找到 keyword='{keyword}'，frame URLs: {[f.url for f in newPage.frames]}")
        return tradeDetail

    @UIlogging
    def select_trade_condition(self, newPage: Page, tradeNo: str) -> Page:
        """
        根据条件筛选案源
        :param newPage:
        :param tradeNo:
        :return:
        """
        newPage.get_by_label("案源：").click()
        newPage.get_by_label("案源：").fill(tradeNo)
        newPage.get_by_role("button", name="搜索").click()
