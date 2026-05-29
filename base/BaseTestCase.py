# base/BaseTestCase.py
# -*- coding: utf-8 -*-
import logging
from utils.TimeTool import is_tuesday

logger = logging.getLogger(__name__)


class BaseTestCase:
    """
    测试基类 - 提供通用的 teardown 清理机制
    支持：页面关闭、弹框关闭等多种清理类型
    """

    def setup_method(self, method):
        """每条用例执行前初始化清理列表"""
        self.pages_to_cleanup = []  # 需要关闭的页面列表
        self.popups_to_cleanup = []  # 需要关闭的弹框列表 [(page, popup_text), ...]

    def teardown_method(self, method):
        """每条用例执行后自动清理（无论成功或失败）"""
        # 1. 关闭页面
        if hasattr(self, 'pages_to_cleanup') and len(self.pages_to_cleanup) > 0:
            for page in self.pages_to_cleanup:
                try:
                    if page:  # and not page.is_closed():
                        page.close()
                        logger.info(f"[Teardown] 已关闭页面: {page.url}")
                except Exception as e:
                    logger.info(f"[Teardown Warning] 关闭页面失败: {e}")

        # 2. 关闭弹框
        if hasattr(self, 'popups_to_cleanup') and len(self.popups_to_cleanup) > 0:
            for page, popup_text in self.popups_to_cleanup:
                try:
                    from base.BasePage import BasePage
                    base_page = BasePage(page)
                    base_page.close_popup(page, popup_text)
                    logger.info(f"[Teardown] 已关闭弹框: {popup_text}")
                except Exception as e:
                    logger.info(f"[Teardown Warning] 关闭弹框失败: {e}")

        # 3. 清空列表，避免影响下一条用例
        if hasattr(self, 'pages_to_cleanup'):
            self.pages_to_cleanup.clear()
        if hasattr(self, 'popups_to_cleanup'):
            self.popups_to_cleanup.clear()

    def register_page_cleanup(self, *pages):
        """
        注册需要关闭的页面
        用法：self.register_page_cleanup(page1, page2)
        """
        for page in pages:
            if page and hasattr(page, 'close'):
                self.pages_to_cleanup.append(page)

    def register_popup_cleanup(self, page, popup_text="Close"):
        """
        注册需要关闭的弹框
        :param page: 页面对象
        :param popup_text: 弹框关闭按钮文本
        用法：self.register_popup_cleanup(page, "取消")
        """
        self.popups_to_cleanup.append((page, popup_text))
