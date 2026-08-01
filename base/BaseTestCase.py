# base/BaseTestCase.py
# -*- coding: utf-8 -*-
import logging

logger = logging.getLogger(__name__)


class BaseTestCase:
    """
    测试基类 - 提供通用的 teardown 清理机制
    支持：页面关闭、弹框关闭、登出清理等多种清理类型
    """

    # 管理后台角色集合（使用 logout_manager 登出）
    MANAGER_ROLES = {"zj", "fz", "syz"}

    def setup_method(self, method):
        """每条用例执行前初始化清理列表"""
        self.pages_to_cleanup = []  # 需要关闭的页面列表
        self.popups_to_cleanup = []  # 需要关闭的弹框列表 [(page, popup_text), ...]
        self.logout_cleanups = []  # 需要执行的登出列表 [(login_obj, page, user_name), ...]

    def teardown_method(self, method):
        """每条用例执行后自动清理（无论成功或失败）
        清理顺序：先关闭弹框 → 再执行登出 → 最后关闭页面
        """
        # 1. 关闭弹框（先关弹框，方便后续登出操作）
        if hasattr(self, 'popups_to_cleanup') and len(self.popups_to_cleanup) > 0:
            for page, popup_text in self.popups_to_cleanup:
                try:
                    from base.BasePage import BasePage
                    base_page = BasePage(page)
                    base_page.close_popup(page, popup_text)
                    logger.info(f"[Teardown] 已关闭弹框: {popup_text}")
                except Exception as e:
                    logger.info(f"[Teardown Warning] 关闭弹框失败: {e}")

        # 2. 执行登出清理（确保每次用例结束后都登出，避免影响同class后续用例）
        if hasattr(self, 'logout_cleanups') and len(self.logout_cleanups) > 0:
            for login_obj, page, user_name, logout_type in self.logout_cleanups:
                try:
                    # 快速检查是否已处于登录页（已登出则跳过，避免重复登出耗时~30s）
                    if page.get_by_role("button", name="登 录").count() > 0:
                        logger.info(f"[Teardown] 用户 {user_name} 已登出，跳过")
                        continue

                    if logout_type == "manager":
                        login_obj.logout_manager(user_name, page)
                    else:
                        login_obj.logout_agent(user_name, page)
                    logger.info(f"[Teardown] 已执行登出: {user_name}")
                except Exception as e:
                    logger.info(f"[Teardown Warning] 登出失败: {e}")

        # 3. 关闭页面
        if hasattr(self, 'pages_to_cleanup') and len(self.pages_to_cleanup) > 0:
            for page in self.pages_to_cleanup:
                try:
                    if page:  # and not page.is_closed():
                        page.close()
                        logger.info(f"[Teardown] 已关闭页面: {page.url}")
                except Exception as e:
                    logger.info(f"[Teardown Warning] 关闭页面失败: {e}")

        # 4. 清空列表，避免影响下一条用例
        if hasattr(self, 'pages_to_cleanup'):
            self.pages_to_cleanup.clear()
        if hasattr(self, 'popups_to_cleanup'):
            self.popups_to_cleanup.clear()
        if hasattr(self, 'logout_cleanups'):
            self.logout_cleanups.clear()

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

    @staticmethod
    def _is_manager_role(role: str) -> bool:
        """
        判断角色是否为管理后台角色
        管理后台角色使用 logout_manager，其他使用 logout_agent
        """
        return role in BaseTestCase.MANAGER_ROLES

    def register_logout_cleanup(self, login_obj, page, user_name: str, role: str = "agent"):
        """
        注册登出清理，teardown 时自动执行登出（无论用例成功或失败）
        自动根据 role 判断使用 logout_agent 还是 logout_manager：
          - 管理后台角色（zj/fz/syz）→ 调用 logout_manager
          - 其他角色（agent/shop/ml 等）→ 调用 logout_agent

        :param login_obj: Login 对象（即测试方法中的 login fixture）
        :param page: 需要登出的页面
        :param user_name: 用户名（用于定位登出按钮）
        :param role: 角色编号，与 agent_login 的 role 参数一致，
                     如 "agent","shop","zj","ml","fz","syz"
        用法：
            loginPage = login.agent_login(proEmployee.agentAcct, ..., proEmployee.agentRole)
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)
        """
        # 自动判断登出类型
        logout_type = "manager" if self._is_manager_role(role) else "agent"

        # 管理后台角色在登出前需要先关闭管理后台专属弹框
        if logout_type == "manager":
            self.register_popup_cleanup(page, "Close")

        self.logout_cleanups.append((login_obj, page, user_name, logout_type))
