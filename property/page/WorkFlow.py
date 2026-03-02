# -*- coding: utf-8 -*-
# @Time : 2024/4/16 22:06
# @Author : ruanyf1
import re
from playwright.sync_api import Page
from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class WorkFlow(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def flow_center(self, ) -> Page:
        """
        打开流程中心
        :return:
        """
        with self.page.expect_popup() as flowPage:
            self.page.get_by_text("全部").click()
        return flowPage.value

    @UIlogging
    def home_position(self, ) -> Page:
        """
        经纪人空间首页流程入口
        """
        with self.page.expect_popup() as flowPage:
            self.page.locator("xpath=//span[contains(text(),'待我处理流程')]").first.click()
        return flowPage.value

    @UIlogging
    def search_todo_flow_common(self, newPage: Page, flowUser: str, flowMsg: str) -> Page:
        """
        根据申请人、流程摘要查询第一条待办流程
        :param newPage:
        :param flowUser:
        :param flowMsg:
        :return:
        """
        newPage.wait_for_timeout(timeout=2000)
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^申请人：$")).get_by_role("textbox").fill(flowUser)
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").click()
        newPage.locator("div").filter(has_text=re.compile(r"^流程摘要：$")).get_by_role("textbox").fill(flowMsg)
        newPage.get_by_role("button", name="搜索").click()
        newPage.wait_for_timeout(timeout=2000)
        with newPage.expect_popup() as flowDetailPage:
            newPage.locator("xpath=//tbody/tr/td[1]").first.click()
        return flowDetailPage.value

    @UIlogging
    def submit_flow_upshelf(self, newPage: Page) -> None:
        """
        店长上架审批
        :param newPage:
        :param headers:
        :param roomNo:
        :return: 返回房源列表
        """
        newPage.wait_for_timeout(2000)
        next_sibling = newPage.locator("xpath=//div[contains(text(),'登盘号码')]/following-sibling::div[1]")
        if next_sibling.text_content().strip() != "暂无":
            newPage.get_by_role("button", name="拨打").click()
            newPage.locator(".key-entrustment > div:nth-child(3)").click()
        newPage.get_by_placeholder("请填写本次上架跟进内容,上架后会生成一条跟进记录").click()
        newPage.get_by_placeholder("请填写本次上架跟进内容,上架后会生成一条跟进记录").fill(
            "上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程")
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(
            "上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程上架成功，自动化测试流程")
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def submit_common_entrust(self, newPage: Page, role: str) -> None:
        """
        店长审核一般委托(不区分一般委托和VIP委托)
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("radio", name="通过").click()
        newPage.get_by_placeholder("请填写审批意见").click()
        newPage.get_by_placeholder("请填写审批意见").fill(f"{role}信息审核通过")
        newPage.wait_for_timeout(2000)
        newPage.get_by_role("button", name="提交").click()

    @UIlogging
    def manager_flow_center(self, propertyEfftiveNo: str) -> Page:
        """
        管理后台-流程中心
        :param newPage:
        :return:
        """
        self.page.locator("#app div").filter(has_text="流程中心").click()
        self.page.get_by_role("menuitem", name="待我处理").click()
        self.page.wait_for_timeout(1000)
        self.page.get_by_placeholder("请输入流程摘要").click()
        self.page.get_by_placeholder("请输入流程摘要").fill(propertyEfftiveNo)
        self.page.wait_for_timeout(1000)
        self.page.get_by_role("button", name=" 查询").click()
        self.page.wait_for_timeout(1000)
        with self.page.expect_popup() as flowDetailPage:
            self.page.locator("xpath=//tbody/tr/td[1]").first.click()
        return flowDetailPage.value

    @UIlogging
    def manager_submit_entrust(self, newPage: Page, role: str) -> None:
        """
         管理后台审核一般委托(不区分一般委托和VIP委托)
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("radio", name="通过").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("textbox", name="请填写审批意见").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("textbox", name="请填写审批意见").fill(f"{role}流程审核通过")
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="提交").click()
        self.wait_for_alert(newPage, '提交成功')  # 等待流程页面提交成功

    @UIlogging
    def manager_submit_vr_flow(self, newPage: Page, role: str) -> None:
        """
         管理后台审核vr上传图片申请
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(1000)
        newPage.locator("label").filter(has_text="全选").get_by_role("checkbox").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("radio", name="通过").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("textbox", name="请填写审批意见").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("textbox", name="请填写审批意见").fill(f"{role}流程审核通过")
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="提交").click()
        self.wait_for_alert(newPage, '提交成功')  # 等待流程页面提交成功

    @UIlogging
    def manager_upload_pictures_flow(self, image_path: str, propertyEfftiveNo: str) -> None:
        """
        摄影师上传照片
        :return:
        """
        self.page.get_by_role("menuitem", name="VR管理").click()
        self.page.get_by_placeholder("请输入房源编号").click()
        self.page.get_by_placeholder("请输入房源编号").fill(propertyEfftiveNo)
        self.page.get_by_role("button", name=" 查询").click()
        self.page.wait_for_timeout(timeout=1000)
        uploadLoc = self.page.get_by_text("上传照片")
        uploadPage = self.open_new_page(locator=uploadLoc, newPage=self.page)
        uploadPage.wait_for_selector("text='卧室'", state="visible")
        uploadPage.wait_for_timeout(timeout=1000)
        # 卧室
        uploadPage.get_by_text("卧室", exact=True).click()
        woshiLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'卧室')]/following-sibling::div//div[@id='upload1']"
        self.batch_upload_file(uploadPage, woshiLoc, image_path)
        # 客/餐厅
        uploadPage.get_by_text("客/餐厅", exact=True).click()
        cantingLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'餐厅')]/following-sibling::div//div[@id='upload2']"
        self.batch_upload_file(uploadPage, cantingLoc, image_path)
        # 卫生间
        uploadPage.get_by_text("卫生间", exact=True).click()
        toiletLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'卫生间')]/following-sibling::div//div[@id='upload3']"
        self.batch_upload_file(uploadPage, toiletLoc, image_path)
        # 户型图
        uploadPage.get_by_text("户型图", exact=True).click()
        huxingLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'户型图')]/following-sibling::div//div[@id='upload10']"
        self.batch_upload_file(uploadPage, huxingLoc, image_path)
        # 厨房
        uploadPage.get_by_text("厨房", exact=True).click()
        kitchenLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'厨房')]/following-sibling::div//div[@id='upload4']"
        self.batch_upload_file(uploadPage, kitchenLoc, image_path)
        # 阳台
        uploadPage.get_by_text("阳台", exact=True).click()
        yangtaiLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'阳台')]/following-sibling::div//div[@id='upload5']"
        self.batch_upload_file(uploadPage, yangtaiLoc, image_path)
        # 玄关
        uploadPage.get_by_text("玄关", exact=True).click()
        xuanguanLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'玄关')]/following-sibling::div//div[@id='upload6']"
        self.batch_upload_file(uploadPage, xuanguanLoc, image_path)
        # 过道
        uploadPage.get_by_text("过道", exact=True).click()
        guodaoLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'过道')]/following-sibling::div//div[@id='upload7']"
        self.batch_upload_file(uploadPage, guodaoLoc, image_path)
        # 外景
        uploadPage.get_by_text("外景", exact=True).click()
        waijingLoc = "xpath=//div[@class='mt-10']//p[contains(text(),'外景')]/following-sibling::div//div[@id='upload8']"
        self.batch_upload_file(uploadPage, waijingLoc, image_path)
        uploadPage.get_by_role("button", name="提交").click()

    @UIlogging
    def close_flow_page(self, newPage: Page) -> None:
        newPage.close()
