# -*- coding: utf-8 -*-
# @Time : 2024/4/16 10:15
# @Author : ruanyf1
import allure
import pytest
from login.page.Login import Login
from property.page.AllEstates import AllEstates


@allure.feature("全部楼盘")
class TestAllEstates:

    @pytest.fixture(scope="class")
    def page(self, browser_chrome) -> None:
        context = browser_chrome.new_context()
        page = context.new_page()
        page.set_viewport_size({"width": None, "height": None})
        login = Login(page)
        login.shop_login_resbility("weixl8", "test.1234", "https://testagent.taiwu.com/")
        yield page
        page.close()
        context.close()

    @pytest.fixture(scope="class")
    def assgin(self, page):
        return AllEstates(page)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长分配主责任人")
    def test_select_main(self, assgin) -> None:
        """
        主责任人分配
        :return:
        """
        assgin.click_estate_title()
        newPage = assgin.click_btn_assgin()
        assgin.select_all_building(newPage)
        assgin.select_main(newPage, "程勇")
        assgin.submit_form(newPage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长分配辅助人")
    def test_select_sub(self, assgin) -> None:
        """
        主责任辅助人
        :return:
        """
        assgin.click_estate_title()
        newPage = assgin.click_btn_assgin()
        assgin.select_all_building(newPage)
        assgin.select_sub(newPage, "杨壮")
        assgin.submit_form(newPage)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长分配主负责人和辅助人")
    def test_select_main_sub(self, assgin) -> None:
        """
        主责任辅助人
        :return:
        """
        assgin.click_estate_title()
        newPage = assgin.click_btn_assgin()
        assgin.select_all_building(newPage)
        assgin.select_main_sub(newPage, "程勇", "杨壮")
        assgin.submit_form(newPage)


if __name__ == '__main__':
    pytest.main([])
