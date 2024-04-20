# -*- coding: utf-8 -*-
# @Time : 2024/4/16 15:46
# @Author : ruanyf1
import allure
import pytest
from login.page.Login import Login
from property.page.PropertyUpShelf import PropertyUpShelf
from property.page.WorkFlow import WorkFlow


@allure.feature("二手房源上架")
class TestPropertyUpShelf:

    @pytest.fixture(scope="class")
    def page(self, context_chrome):
        page = context_chrome.new_page()
        yield page
        page.close()

    @pytest.fixture(scope="class")
    def login(self, page):
        return Login(page)

    @pytest.fixture(scope="class")
    def upshelf(self, page):
        return PropertyUpShelf(page)

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("上架划盘内+无号码+无效二手房源")
    def test_sale_upshelf(self, login, upshelf) -> None:
        login.agentLoginResbility("zhujy8", "test.1234", "https://testagent.taiwu.com/")
        upshelf.click_property_title()
        upshelf.select_invalid_property()
        newPage = upshelf.choice_first_property()
        upshelf.property_phone_manage(newPage)
        upShelfPage = upshelf.sale_property_upshelf(newPage)
        upshelf.fill_property_upshelf(upShelfPage)
        login.logoutAgent(newPage)
        shopLogin = Login(newPage)
        shopLogin.shopLoginResbility("xuww", "test.1234", "https://testagent.taiwu.com/")
        flow = WorkFlow(newPage)
        shopPage = flow.home_position()
        flowDetailPage = flow.search_todo_flow_common(shopPage)
        flow.submit_flow_upshelf(flowDetailPage)
        flow.close_flow_page(flowDetailPage)
        # loc = upshelf.check_sucess_submit(newPage) //太快了
        # expect(loc).to_have_text("你已经申请过该房源上架，请通知店长及时审核!")


if __name__ == '__main__':
    pytest.main([])
