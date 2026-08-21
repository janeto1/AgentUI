# -*- coding: utf-8 -*-
# @Time : 2025/9/10
# @Author : ruanyf1
import logging

from playwright.async_api import Page

from base.BasePage import BasePage
from utils.LoggerDecorator import UIlogging


class CustomerDetail(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    @UIlogging
    def customer_detail_follow(self, newPage: Page) -> str:
        """
        客源详情跟进
        :param newPage:
        :return:
        """

        newPage.get_by_text("添加跟进").click()
        newPage.locator("#customer-follow-dialog").get_by_text("电话管理").click()
        newPage.get_by_role("button", name="关闭").click()

        newPage.get_by_text("真实号码").first.click()
        # 等待文本内容更新
        self.page.wait_for_timeout(500)
        phoneNumLoc = newPage.locator("xpath=//dd/span")
        phoneNum = phoneNumLoc.first.text_content()

        newPage.locator("label").filter(has_text="剖析客需").click()
        # newPage.locator("dl i").nth(1).click()

        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="取消").click()
        return phoneNum

    @UIlogging
    def which_type_for_customer(self, newPage: Page):
        """
        区分客源类型
        :param newPage:
        :return:
        """
        logger = logging.getLogger(__name__)
        try:
            typeName = "未知"

            buy_locator = newPage.locator("button", has_text="求购")
            try:
                buy_locator.first.wait_for(timeout=1000)  # 等待至少一个匹配项出现
                typeName = "求购"
            except Exception:
                pass

                rent_locator = newPage.locator("button", has_text="求租")
            try:
                rent_locator.first.wait_for(timeout=1000)
                typeName = "求租"
            except Exception:
                pass

            return typeName

        except Exception as e:
            logger.debug(f"检查元素存在性时发生异常: {e}")
            return typeName

    @UIlogging
    def take_look_tab_select(self, newPage: Page) -> None:
        """
        带看记录状态查询
        若此前通过"直接预约带看"进入（有历史带看记录），会残留"预约带看"弹框，
        需在列表检查前关闭。close_popup 抓不到按钮会自动 pass，故无需判断场景。
        :param newPage:
        :return:
        """
        # 关闭可能残留的"预约带看"弹框（场景2才有，场景1无则自动跳过）
        self.close_popup(newPage, "Close")
        newPage.get_by_role("tab", name="维护记录").click()
        newPage.get_by_role("radio", name="带看").click()
        newPage.wait_for_timeout(timeout=500)
        newPage.get_by_text("已反馈(待判定)").click()
        # dkNumLoc = newPage.locator('span:has-text("带看编号：")').first
        # dkNumContent = dkNumLoc.text_content().strip()
        # dkNum = dkNumContent.split("：")[-1].strip()
        # return dkNum

    @UIlogging
    def open_follow_record_tab(self, newPage: Page) -> None:
        """
        客源详情-切换到维护记录tab，并选中"跟进"radio（UI 优化后，跟进记录在维护记录下展示）
        :param newPage:
        :return:
        """
        newPage.get_by_role("tab", name="维护记录").click()
        newPage.wait_for_timeout(timeout=500)
        newPage.get_by_role("radio", name="跟进", exact=True).click()
        newPage.wait_for_timeout(timeout=500)

    @UIlogging
    def select_maintain_record_sub_tab(self, newPage: Page, sub_tab_name: str) -> None:
        """
        客源详情-维护记录tab下切换子类型（跟进/带看/面谈/意向/交易/操作日志）
        :param newPage:
        :param sub_tab_name: 子类型名称
        :return:
        """
        newPage.get_by_role("tab", name="维护记录").click()
        newPage.wait_for_timeout(timeout=500)
        # "跟进"radio 与其他文案容易混淆，使用精确匹配
        if sub_tab_name == "跟进":
            newPage.get_by_role("radio", name=sub_tab_name, exact=True).click()
        else:
            newPage.get_by_role("radio", name=sub_tab_name).click()
        newPage.wait_for_timeout(timeout=500)

    @UIlogging
    def open_follow_attachment_preview(self, newPage: Page) -> None:
        """
        客源详情-维护记录-点击附件（1个）打开图片预览
        :param newPage:
        :return:
        """
        newPage.get_by_text("1个", exact=True).first.click()
        newPage.wait_for_timeout(timeout=1000)

    @UIlogging
    def is_attachment_preview_open(self, newPage: Page, timeout: int = 5000) -> bool:
        """
        客源详情-维护记录-判断附件预览窗口是否打开
        :param newPage:
        :param timeout:
        :return: 预览窗口打开返回 True，否则 False
        """
        return newPage.locator(".el-image-viewer__btn > .el-icon-close").is_visible(timeout=timeout)

    @UIlogging
    def close_follow_attachment_preview(self, newPage: Page) -> None:
        """
        客源详情-维护记录-关闭图片预览
        :param newPage:
        :return:
        """
        newPage.locator(".el-image-viewer__btn > .el-icon-close").click()

    @UIlogging
    def take_look_tab_feedback(self, newPage: Page):
        """
        带看记录反馈页面，并从反馈页 URL 中解析带看编号返回
        URL 示例：.../InitiateTakeLook?customerId=6896445&tradeType=1&takeLookNo=DKS2026070800008
        :param newPage:
        :return: (feedbackPage, takeLookNo)
        """
        from urllib.parse import urlparse, parse_qs
        with newPage.expect_popup() as page_info:
            newPage.get_by_role("button", name="查看反馈").first.click()
        feedbackPage = page_info.value
        # 从反馈页 URL 中解析 takeLookNo
        takeLookNo = ""
        try:
            feedbackPage.wait_for_load_state("load")
            url = feedbackPage.url
            qs = parse_qs(urlparse(url).query)
            takeLookNo = (qs.get("takeLookNo") or [""])[0]
        except Exception:
            pass
        return feedbackPage, takeLookNo
