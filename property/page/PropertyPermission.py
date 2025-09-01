# -*- coding: utf-8 -*-
# @Time : 2025/1/6
# @Author : ruanyf1
from playwright.sync_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class PropertyPermission(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def menu_valid(self, ):
        self.page
