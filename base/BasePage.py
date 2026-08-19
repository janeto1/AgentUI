# -*- coding: utf-8 -*-
# @Time : 2024/6/27 22:25
# @Author : ruanyf1
import os
import re
import time
from functools import wraps
from playwright.sync_api import Page, Browser, Locator, Frame

from setting import AGENT_HOME_URL, MANAGER_HOME_URL
from utils.LoggerDecorator import UIlogging
import logging
import datetime

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @UIlogging
    def find_frame_contains_text(self, newPage: Page, text: str, timeout: int = 5000, raise_on_missing: bool = True):
        """
        在无界等微前端生成的 iframe 中查找包含指定文本的 frame。
        遍历 newPage.frames（含子 iframe），返回第一个包含该文本的 frame。
        :param newPage: 主页面 Page 对象
        :param text: 用于匹配的元素文本
        :param timeout: 超时时间（毫秒）
        :param raise_on_missing: 为 True 时找不到抛 TimeoutError；为 False 时返回 None
        :return: 包含文本的 Frame；未找到且 raise_on_missing=False 时返回 None
        :raises TimeoutError: raise_on_missing=True 且超时未找到时抛出
        """
        start = time.time()
        while (time.time() - start) * 1000 < timeout:
            for frame in newPage.frames:
                try:
                    if frame.get_by_text(text).count() > 0:
                        return frame
                except Exception:
                    continue
            newPage.wait_for_timeout(500)
        if raise_on_missing:
            raise TimeoutError(f"在 {timeout}ms 内未找到包含文本 '{text}' 的 iframe")
        return None

    @UIlogging
    def remove_extra_persons_in_frame(self, frame: Frame, timeout: int = 10000) -> None:
        """
        在指定 frame 内删除多余的人员信息，只保留第一个。
        从最后一个"删除"按钮开始点击，避免索引变化导致失败。
        :param frame: 目标 Frame 对象
        :param timeout: 删除操作的总体超时时间（毫秒）
        """
        start = time.time()
        while (time.time() - start) * 1000 < timeout:
            try:
                delete_btns = frame.get_by_text("删除")
                count = delete_btns.count()
                if count <= 1:
                    break
                btn = delete_btns.last
                btn.wait_for(state="visible", timeout=2000)
                btn.click()
                frame.wait_for_timeout(500)
            except Exception:
                frame.wait_for_timeout(500)
                continue

    @UIlogging
    def get_curr_url(self, newPage: Page):
        """
        获取当前页面url
        :param newPage:
        :return:
        """
        # newPage.wait_for_load_state("networkidle")
        newPage.wait_for_timeout(timeout=2000)
        return newPage.evaluate('() => window.location.href')

    @UIlogging
    def api_headers(self, newPage: Page, source: str):
        """
        返回不同系统的请求头
        :param newPage:
        :param source: 经纪人空间 agent 管理后台 mananger
        :return:
        """
        context = newPage.context.cookies()
        token = ''
        for item in context:
            if 'token' in item['name']:
                token = item['value']
        # context = self.page.context.cookies()
        # token = context[0]['value']
        headers = {"accessToken": token, "source": source, "channel": "1"}
        return headers

    @UIlogging
    def close_page(self, newPage: Page):
        """
        关闭任意页面对象
        :return:
        """
        newPage.close()

    @UIlogging
    def close_other_page(self, newPage: Page, browser: Browser):
        """
        关闭非当前页面的其他窗口
        :return:
        """
        currTitle = newPage.title()
        for page in browser.contexts()[0].pages:
            # 检查页面标识符，如果不是当前页面的标识符，则关闭该页面
            if currTitle != page.title():
                page.close()

    @UIlogging
    def wait_for_alert(self, newPage: Page, msg: str, timeout=60000):
        """
        等待页面alert提醒
        :param newPage:
        :param msg: 申请成功
        :param timeout:
        :return:
        """
        # 直接定位包含特定文本的元素
        locator = newPage.get_by_text(msg)
        locator.wait_for(state="visible", timeout=timeout)

        # 验证父元素确实是alert元素
        alert_locator = locator.locator("..")
        if "el-message" not in alert_locator.get_attribute("class", timeout=timeout):
            raise AssertionError(f"找到文本但不是alert消息: {msg}")

        # locator = newPage.locator("div.el-message:has(.el-message__content)")
        # locator.wait_for(timeout=timeout)
        # text = locator.inner_text(timeout=timeout)
        # if msg not in text:
        #     raise AssertionError(f"页面alert {msg} 弹框提示响应超时！！！'")

    @UIlogging
    def open_new_page(self, locator: Locator, newPage: Page) -> Page:
        """
        功能按钮打开新页面资源
        :param menu: 选择菜单
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as openNewPage:
            locator.first.click()
        return openNewPage.value

    @UIlogging
    def get_text(self, loc: Locator) -> str:
        """
        根据元素定位获取文本
        :param menu: 选择菜单
        :param newPage:
        :return:
        """
        element = self.page.wait_for_selector(loc)
        return element.text_content()

    @UIlogging
    def batch_upload_file(self, newPage: Page, fileLoc: str, filePath: str) -> None:
        """
        批量上传定位元素列表
        :param newPage:
        :return:
        """
        optionLocs = newPage.locator(fileLoc)
        for elem in optionLocs.all():
            # 上传所有文件
            file_input_locator = elem.locator("xpath=//input[@type='file']")
            file_input_locator.first.set_input_files(filePath)
            # 小树苗加载
            newPage.wait_for_timeout(timeout=1000)

    @UIlogging
    def open_menu(self, newPage: Page):
        """
        打开折叠菜单，没有跳过
        :param newPage:
        :param menu:
        :return:
        """
        defult_time_wait = 1000
        try:
            zhedie_buttons = newPage.locator(".el-menu-vertical > div")
            zhedie_buttons.wait_for(state="visible", timeout=defult_time_wait)
            if zhedie_buttons.is_enabled(timeout=defult_time_wait) and zhedie_buttons.count() > 0:
                zhedie_buttons.click()
        except:
            pass

    @UIlogging
    def wait_and_click(self, locator, timeout=1000):
        """
        等待元素可见后点击，带异常保护（元素不存在时静默跳过）
        :param locator: Playwright Locator 对象
        :param timeout: 等待超时时间（毫秒），默认 1000ms
        :return:
        """
        try:
            locator.first.wait_for(state="visible", timeout=timeout)
            if locator.first.is_enabled(timeout=timeout) and locator.count() > 0:
                locator.first.click()
                logger.debug(f"首页弹框-成功点击元素: {locator}")
        except Exception as e:
            logger.debug(f"首页弹框-未找到或无法点击元素: {locator}, 错误: {e}")

    @UIlogging
    def has_list_data(self, list_locator, timeout: int = 2000) -> bool:
        """
        判断列表是否存在数据（用于点击前预检，避免空列表点击报错）
        :param list_locator: 列表项定位器（Locator 对象）或 CSS 选择器字符串
        :param timeout: 等待超时（毫秒），默认 2000ms
        :return: True 有数据；False 无数据或超时
        """
        try:
            if isinstance(list_locator, str):
                list_locator = self.page.locator(list_locator)
            list_locator.first.wait_for(state="visible", timeout=timeout)
            return list_locator.count() > 0
        except Exception:
            logger.info(f"列表无数据（定位器: {list_locator}）")
            return False

    @UIlogging
    def _handle_port_reminder(self, newPage: Page):
        """
        端口续费提醒弹框 - 仅经纪人
        适用范围：经纪人
        :param newPage:
        :return:
        """
        port_close = newPage.get_by_label("端口续费提醒").get_by_label("Close")
        self.wait_and_click(port_close)

    @UIlogging
    def _handle_new_year(self, newPage: Page):
        """
        经纪人新年激励
        适用范围：经纪人
        :param newPage:
        :return:
        """
        new_year_buttons = newPage.locator(".boss-close > img")
        self.wait_and_click(new_year_buttons)

    @UIlogging
    def _handle_shop_uper(self, newPage: Page):
        """
        店长及以上关闭管理层弹框
        适用范围：店长
        :param newPage:
        :return:
        """
        manage_buttons = newPage.locator(".w-24")
        self.wait_and_click(manage_buttons)

    @UIlogging
    def _handle_manager_uper(self, newPage: Page):
        """
        店长及以上关闭管理层弹框
        适用范围：总监、副总、事业总
        :param newPage:
        :return:
        """
        manage_buttons = newPage.locator(".boss-close > .w-24")
        self.wait_and_click(manage_buttons)

    @UIlogging
    def _handle_all(self, newPage: Page):
        """
        循环关闭所有匹配的关闭按钮,目前只关闭name="Close"，后续可拓展，责任盘待分配、资源告警目前走的是这个类型
        适用范围：所有角色
        :param newPage:
        :return:
        """
        # 注意：不要前置 wait_for(visible) 硬等——若弹框尚未渲染会直接抛异常被吞掉而一个都不关。
        # 改为直接判断 count()，存在即点击，循环直到无 Close 按钮；点击后短暂等待动画消失。
        try:
            close_buttons = newPage.get_by_role("button", name="Close")
            # 最多轮询若干次，避免极端情况下死循环
            for _ in range(10):
                if close_buttons.count() == 0:
                    break
                close_buttons.first.click(timeout=1000)
                newPage.wait_for_timeout(400)  # 等待按钮点击生效/弹框关闭
        except:
            pass

    @UIlogging
    def _handle_good_property(self, newPage: Page):
        """
        S盘推荐弹框
        适用范围：经纪人、店长
        :param newPage:
        :return:
        """
        recommend_button = newPage.get_by_text("跳过")
        self.wait_and_click(recommend_button)

    @UIlogging
    def _handle_look_bottom(self, newPage: Page):
        """
        向下看底弹框 - 优先级最高
        适用范围：所有角色
        :param newPage:
        :return:
        """
        button1 = newPage.get_by_role("button", name="向下看底")
        self.wait_and_click(button1)
        # 等待 button2 从置灰变为可点击状态
        newPage.wait_for_timeout(1500)
        button2 = newPage.get_by_role("button", name="我已知晓全部责任条款")
        self.wait_and_click(button2)

    @UIlogging
    def _handle_new_feature(self, newPage: Page):
        """
        新功能推广弹框
        适用范围：业务体所有
        :param newPage:
        :return:
        """
        tuiguang_pop = newPage.locator(".moo-close")
        self.wait_and_click(tuiguang_pop)

    @UIlogging
    def _handle_zhouer(self, newPage: Page):
        """
        周一弹框
        适用范围：店长及以上管理岗，只在周一
        :param newPage:
        :return:
        """
        if datetime.datetime.now().weekday() != 0:
            return

        zhouer_button = newPage.locator(
            "xpath=//span[contains(text(), '值班安排')]/following-sibling::button[@type='button']")
        self.wait_and_click(zhouer_button)

    @UIlogging
    def _handle_vedio_personal(self, newPage: Page):
        """
        个人视频号未连接弹框 - 20260312
        :param newPage:
        :return:
        """
        vedio_button = newPage.locator(
            "xpath=//div[text()='视频号']/following-sibling::img")
        self.wait_and_click(vedio_button)

    @UIlogging
    def close_home_popup_by_role(self, newPage: Page, role: str):
        """
        首页根据角色关闭弹框
        :param newPage:
        :param role: 角色编号 {0:'ml', 1: 'agent', 2: 'shop', 3: 'zj', 4: 'fz', 5: 'syz'}
        :return:
        """
        ROLE_URLS = {
            'zj': MANAGER_HOME_URL,
            'fz': MANAGER_HOME_URL,
            'syz': MANAGER_HOME_URL,
            'agent': AGENT_HOME_URL,
            'shop': AGENT_HOME_URL
        }

        if role in ROLE_URLS:
            # 根据角色重新加载对应页面
            newPage.wait_for_load_state("load")
            newPage.wait_for_timeout(1000)
            target_url = ROLE_URLS[role]
            logger.info(f"角色 {role} 重新加载页面：{target_url}")
            newPage.goto(target_url)


        ROLE_HANDLERS = {
            'agent': [self._handle_look_bottom, self._handle_port_reminder, self._handle_all,
                      self._handle_good_property, self._handle_new_feature],
            'shop': [self._handle_look_bottom, self._handle_all, self._handle_good_property,
                     self._handle_new_feature, self._handle_zhouer],
            'zj': [self._handle_look_bottom, self._handle_all, self._handle_new_feature, self._handle_zhouer],
            'fz': [self._handle_look_bottom, self._handle_manager_uper, self._handle_all,
                   self._handle_new_feature, self._handle_zhouer],
            'syz': [self._handle_look_bottom, self._handle_manager_uper, self._handle_all,
                    self._handle_new_feature, self._handle_zhouer],
            'ml': [self._handle_look_bottom],
        }

        # 给弹窗一些出现的时间，但使用更短的固定等待
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(2000)

        handlers = ROLE_HANDLERS.get(role, [])

        def _no_close_popup() -> bool:
            """弹框已清空判据：页面已无 name="Close" 的弹框按钮（可靠信号）"""
            try:
                return newPage.get_by_role("button", name="Close").count() == 0
            except Exception:
                return False

        # 1) 顺序跑完一轮所有 handler（每种类型 1 次）
        for handler in handlers:
            try:
                handler(newPage)
            except Exception as e:
                logger.warning(f"关闭弹框时出错 (handler={handler.__name__}): {e}")

        # 2) 兜底：_handle_all 内部已实现循环关闭所有 Close 按钮，这里只需执行一次。
        max_poll = 3
        poll_interval = 300  # 每轮等待 500ms
        for i in range(max_poll):
            if _no_close_popup():
                logger.info("弹框已清空（无 Close 按钮），结束关闭流程")
                return
            # 还有 Close 按钮：先尝试兜底关闭一次
            try:
                self._handle_all(newPage)
            except Exception as e:
                logger.warning(f"兜底关闭弹框时出错 (handler=_handle_all): {e}")
            newPage.wait_for_timeout(poll_interval)  # 给异步弹框渲染时间

        # 轮询结束仍有关闭按钮，记 warning
        if _no_close_popup():
            logger.info("弹框已清空（无 Close 按钮），结束关闭流程")
        else:
            logger.warning(f"弹框未完全清空（仍存在 Close 按钮），已轮询 {max_poll} 次关闭流程结束")

    @UIlogging
    def close_logout_popup(self, newPage: Page):
        """
        登出弹框统一关闭控制
        :param newPage:
        :return:
        """
        self.wait_and_click(newPage.get_by_label("Close", exact=True))

    @UIlogging
    def close_login_popup(self, newPage: Page, name: str):
        """
        登录弹框统一关闭控制
        :param newPage:
        :return:
        """
        try:
            # 等待页面基本加载完成
            newPage.wait_for_load_state("load")

            # 给弹窗一些出现的时间，但使用更短的固定等待
            newPage.wait_for_timeout(2000)

            # 统一控制元素默认等待时间
            defult_time_wait = 1000

            # 经纪人新年激励 临时
            try:
                new_year_buttons = newPage.locator(".boss-close > img")
                new_year_buttons.wait_for(state="visible", timeout=defult_time_wait)
                if new_year_buttons.is_enabled(timeout=defult_time_wait) and new_year_buttons.count() > 0:
                    new_year_buttons.click()
            except:
                pass

            # 店长及以上关闭管理层弹框
            try:
                manage_buttons = newPage.locator(".w-24")
                manage_buttons.wait_for(state="visible", timeout=defult_time_wait)
                if manage_buttons.is_enabled(timeout=defult_time_wait) and manage_buttons.count() > 0:
                    manage_buttons.click()
            except:
                pass

            # 循环关闭所有匹配的关闭按钮
            try:
                close_buttons = newPage.get_by_role("button", name=name)
                close_buttons.wait_for(state="visible", timeout=defult_time_wait)
                while close_buttons.is_enabled(timeout=defult_time_wait) and close_buttons.count() > 0:
                    close_buttons.first.click()
                    newPage.wait_for_timeout(500)  # 等待按钮点击生效
            except:
                pass

            # S盘推荐弹框
            try:
                recommend_button = newPage.get_by_text("跳过")
                recommend_button.wait_for(state="visible", timeout=defult_time_wait)
                if recommend_button.is_enabled(timeout=defult_time_wait) and recommend_button.count() > 0:
                    recommend_button.click()
            except:
                pass

            # 推广弹框
            try:
                tuiguang_pop = newPage.locator(".moo-close")
                # 等待元素出现，最多等待1秒
                tuiguang_pop.wait_for(state="visible", timeout=defult_time_wait)
                if tuiguang_pop.is_enabled(timeout=defult_time_wait) and tuiguang_pop.count() > 0:
                    tuiguang_pop.click()
            except:
                pass

            # 周二弹框
            try:
                zhouer_button = newPage.locator(
                    "xpath=//span[contains(text(), '值班安排')]/following-sibling::button[@type='button']")
                # 检查按钮是否存在并点击
                zhouer_button.wait_for(state="visible", timeout=defult_time_wait)
                if zhouer_button.is_enabled(timeout=defult_time_wait) and zhouer_button.count() > 0:
                    zhouer_button.click()
                    logger.debug("成功关闭值班安排弹窗")
            except:
                pass
        except:
            pass

    @UIlogging
    def close_popup(self, newPage: Page, name: str):
        """
        通用：根据name关闭页面弹框。
        采用轮询方式反复尝试关闭，直到弹框确实消失或达到最大尝试次数，
        避免弹框因异步渲染/动画延迟导致一次点击关不掉、进而静默失败。
        :param newPage:
        :param name: 关闭按钮的 name（如 "Close"）
        :return:
        """
        try:
            # 等待页面基本加载完成
            newPage.wait_for_load_state("load")
            newPage.wait_for_timeout(1000)
        except:
            pass

        close_button = newPage.get_by_role("button", name=name)
        max_attempts = 5
        for attempt in range(max_attempts):
            try:
                # 等待关闭按钮出现（最多等 1.5s），不出现说明弹框已关/未弹
                if close_button.count() == 0:
                    if attempt == 0:
                        # 首次未出现，给弹框一次异步弹出的时间后再判断
                        newPage.wait_for_timeout(800)
                        if close_button.count() == 0:
                            break
                    else:
                        break

                # 点击关闭，强制等待弹框消失；若仍可见则继续下一轮
                close_button.first.click(timeout=2000)
                try:
                    close_button.first.wait_for(state="hidden", timeout=1000)
                except:
                    pass
                # 再确认一次是否还有该按钮，没有则真正关闭完成
                if close_button.count() == 0:
                    break
                newPage.wait_for_timeout(500)
            except:
                # 点击失败（如被遮挡/动画中），稍后重试
                newPage.wait_for_timeout(500)

    @UIlogging
    def check_page(self, newPage: Page = None):
        page_to_check = newPage if newPage else self.page
        # 使用load状态替代networkidle以提高稳定性
        page_to_check.wait_for_load_state("load")
        critical_errors = [
            "失败",
            "科技中心",
            "异常",
            "科技资讯中心",
            "传入参数与接口不匹配",
            "发生错误",
            "出错了"
        ]
        try:
            page_to_check.wait_for_selector("div.el-message--error", timeout=1000)
            error_elements = page_to_check.locator("div.el-message--error .el-message__content")
            if error_elements.count() > 0:
                for i in range(error_elements.count()):
                    error_text = error_elements.nth(i).text_content().strip()
                    for msg in critical_errors:
                        if msg in error_text:
                            error_msg = f"页面出现关键错误提示: {error_text}"
                            logger.error(error_msg)
                            self.capture_screenshot(page_to_check, "error_page")
                            raise AssertionError(error_msg)
        except AssertionError:
            raise
        except Exception as e:
            logger.warning(f"检查页面错误时发生非关键异常: {str(e)}")

    @UIlogging
    def check_page_errors_soft(self, newPage: Page = None):
        """
        软检查页面错误，记录日志但不中断测试
        :param newPage: 要检查的页面对象，如果为None则检查self.page
        :return: 错误信息或None
        """
        page_to_check = newPage if newPage else self.page
        critical_errors = [
            "参数校验失败",
            "联系科技中心",
            "传入参数与接口不匹配"
        ]

        try:
            # 查找页面上的错误提示元素
            error_elements = page_to_check.locator("div.el-message--error .el-message__content")

            if error_elements.count() > 0:
                for i in range(error_elements.count()):
                    error_text = error_elements.nth(i).text_content().strip()
                    for msg in critical_errors:
                        if msg in error_text:
                            # 记录警告日志
                            warning_msg = f"页面出现错误提示: {error_text}"
                            logger.warning(warning_msg)
                            print(f"警告：{warning_msg}")
                            return error_text
        except Exception as e:
            logger.warning(f"软检查页面错误时发生异常: {str(e)}")
            pass

        return None

    @UIlogging
    def check_for_error_alerts(self, page: Page = None):
        """
        等待并检查页面是否有包含'联系'关键字的错误提示，如果有则断言失败
        :param page: 要检查的页面对象，如果为None则检查self.page
        :return: None，如果有包含'联系'的错误会直接断言失败
        """
        check_page = page if page else self.page
        success = True
        try:
            # 等待错误提示元素出现，最多等待2秒
            check_page.wait_for_selector("div.el-message--error", timeout=2000)

            # 查找所有错误提示元素
            error_alerts = check_page.locator("div.el-message--error")

            # 遍历所有错误提示
            for i in range(error_alerts.count()):
                alert_element = error_alerts.nth(i)
                # 获取错误内容
                content_element = alert_element.locator(".el-message__content")

                if content_element.count() > 0:
                    error_text = content_element.text_content().strip()
                    # 检查是否包含"联系"关键字
                    if "联系" in error_text:
                        logger.error(f"页面出现包含'联系'关键字的错误提示: {error_text}")
                        success = False
            return success
        except Exception as e:
            # 没有捕捉到
            logger.warning(f"检查包含'联系'关键字的错误提示时发生异常: {str(e)}")
            return success

    @UIlogging
    def is_element_exists(self, locator_str: str, timeout: int = 2000) -> bool:
        """
        检查元素是否存在
        :param locator_str: 定位器字符串
        :param timeout: 超时时间（毫秒）
        :return: 元素存在返回True，否则返回False
        """
        try:
            if locator_str.startswith(('//', '(//')):
                locator = self.page.locator(f"xpath={locator_str}")
            else:
                locator = self.page.locator(locator_str)
                # 等待元素出现
            locator.first.wait_for(state="attached", timeout=timeout)
            return locator.count() > 0
        except Exception as e:
            logger.debug(f"检查元素存在性时发生异常: {e}")
            return False

    @UIlogging
    def is_element_visible(self, locator_str: str, timeout: int = 2000) -> bool:
        """
        检查元素是否可见
        :param locator_str: 定位器字符串
        :param timeout: 超时时间（毫秒）
        :return: 元素可见返回True，否则返回False
        """
        try:
            if locator_str.startswith(('//', '(//')):
                locator = self.page.locator(f"xpath={locator_str}")
            else:
                locator = self.page.locator(locator_str)

            # 等待元素可见
            locator.first.wait_for(state="visible", timeout=timeout)
            return locator.count() > 0 and locator.first.is_visible()
        except Exception as e:
            logger.debug(f"检查元素可见性时发生异常: {e}")
            return False

    @UIlogging
    def get_element_count(self, newPage: Page, locator_str: str, timeout: int = 5000) -> int:
        """
        获取元素数量
        :param locator_str: 定位器字符串
        :param timeout: 超时时间（毫秒）
        :return: 元素数量
        """
        try:
            # 判断是否为xpath定位
            if locator_str.startswith(('//', '(//')):
                locator = newPage.locator(f"xpath={locator_str}")
            else:
                locator = newPage.locator(locator_str)

            # 等待元素出现
            locator.first.wait_for(state="attached", timeout=timeout)
            return locator.count()
        except Exception as e:
            # 元素不存在或超时，返回0
            logger.debug(f"获取元素数量时发生异常: {e}")
            return 0

    @UIlogging
    def click_and_wait_for_element(self, button_locator, expected_element_locator, timeout: int = 20000):
        """
        点击按钮并等待期望的元素出现
        :param button_locator: 按钮定位器
        :param expected_element_locator: 期望出现的元素定位器
        :param timeout: 超时时间
        # 使用示例
        search_button = self.page.get_by_role("button", name="搜索")
        result_element = self.page.locator("//*[@id='customer-out-box']/ul/li")
        self.click_and_wait_for_element(search_button, result_element)
        """
        button_locator.click()
        expected_element_locator.wait_for(state="visible", timeout=timeout)

    @UIlogging
    def click_and_wait_for_url_change(self, page: Page, button_locator, url_pattern: str = None, timeout: int = 30000):
        """
        点击按钮并等待URL变化
        :param page: 页面对象
        :param button_locator: 按钮定位器
        :param url_pattern: 期望的URL模式（可选）
        :param timeout: 超时时间
         # 使用示例
            submit_button = self.page.get_by_role("button", name="提交")
            self.click_and_wait_for_url_change(self.page, submit_button, "**/success")
        """
        old_url = page.url
        button_locator.click()

        # 等待URL变化
        page.wait_for_function(
            f"() => window.location.href !== '{old_url}'",
            timeout=timeout
        )

        # 如果指定了URL模式，等待匹配
        if url_pattern:
            page.wait_for_url(url_pattern, timeout=timeout)

    @UIlogging
    def capture_screenshot(self, page: Page = None, screenshot_name: str = None) -> str:
        """
        截取页面截图并保存到报告目录
        :param page: 要截图的页面对象，如果为None则使用self.page
        :param screenshot_name: 截图名称，如果不提供则自动生成
        :return: 截图文件路径
        """
        page_to_capture = page if page else self.page

        try:
            from utils.TimeTool import now_str
            import os
            from setting import REPORT_PATH

            # 创建截图目录
            screenshot_dir = os.path.join(REPORT_PATH, "screenshot")
            if not os.path.exists(screenshot_dir):
                os.makedirs(screenshot_dir)

            # 生成截图文件名
            if screenshot_name is None:
                timestamp = now_str(fmt='%Y-%m-%d_%H-%M-%S')
                screenshot_name = f"screenshot_{timestamp}.png"

            # 确保文件名以.png结尾
            if not screenshot_name.endswith('.png'):
                screenshot_name += '.png'

            screenshot_path = os.path.join(screenshot_dir, screenshot_name)

            # 截图并保存
            page_to_capture.screenshot(path=screenshot_path, full_page=True)
            logger.info(f"页面截图已保存: {screenshot_path}")

            # 如果使用allure，附加截图到报告
            try:
                import allure
                with open(screenshot_path, "rb") as f:
                    allure.attach(
                        f.read(),
                        name=os.path.splitext(screenshot_name)[0],
                        attachment_type=allure.attachment_type.PNG
                    )
            except:
                pass  # 如果没有allure则跳过

            return screenshot_path
        except Exception as e:
            logger.error(f"截图保存失败: {str(e)}")
            return None

    @UIlogging
    def upload_file(self, newPage: Page, file_path: str, locator_str: str = "input[type='file']",
                    wait_before: int = 1000, wait_after: int = 1000) -> None:
        """
        通用文件上传方法
        :param newPage: 页面对象
        :param file_path: 文件路径
        :param locator_str: file input 定位器，默认 input[type='file']
        :param wait_before: 上传前等待时间（毫秒），避免点击太快
        :param wait_after: 上传后等待时间（毫秒），确保上传完成
        :return:
        """
        # 上传前等待，避免点击太快导致 input 未就绪
        if wait_before > 0:
            newPage.wait_for_timeout(wait_before)
        # 等待 file input 存在
        file_input = newPage.locator(locator_str)
        file_input.first.wait_for(state="attached", timeout=5000)
        # 上传文件
        file_input.set_input_files(file_path)
        # 上传后等待，确保上传完成
        if wait_after > 0:
            newPage.wait_for_timeout(wait_after)

    @UIlogging
    def select_by_role(self, newPage: Page, type: str, content: str, exact=False):
        """
        支持role筛选，例如点击页面左侧菜单
        :param newPage:
        :param Page:
        :param content:
        :return:
        """
        newPage.get_by_role(f"{type}", name=f"{content}", exact=exact).click()

    @UIlogging
    def select_by_text(self, newPage: Page, menu: str, model: bool = True) -> None:
        """
        支持文本搜索，例如点击页面顶部
        :return:
        """
        pageLoc = newPage.get_by_text(menu, exact=model).first
        pageLoc.wait_for(state="visible", timeout=2000)
        pageLoc.click()

    @UIlogging
    def navigate_to_property_management(self, newPage: Page = None, exact: bool = True) -> Page:
        """
        统一入口：点击"房源管理"菜单，并自动关闭弹出的提示弹框（如"您有X条新房源"）。
        所有需要进入房源管理的 page object 应统一调用此方法，避免分散处理弹框导致遗漏。
        :param newPage: 目标页面（不传则使用 self.page）
        :param exact: 是否精确匹配文本（默认 True）
        :return: 操作后的页面引用
        """
        page = newPage if newPage else self.page
        self.select_by_text(page, "房源管理", exact)
        # 点击房源管理后会异步弹出提示弹框，统一在此关闭
        self.close_popup(page, "Close")
        return page

    @UIlogging
    def open_newpage_by_text(self, newPage: Page, tab_name: str):
        """
         关键字打开新页面
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(tab_name, exact=True).click()
        openNewPage = page_info.value
        return openNewPage

    @UIlogging
    def open_newpage_by_role(self, newPage: Page, tab_name: str, button_name: str):
        """
         关键字打开新页面,例如预约实勘
        :param newPage:
        :param tab_name:
        :param button_name:
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_role(tab_name, name=button_name, exact=True).click()
        openNewPage = page_info.value
        return openNewPage

    @UIlogging
    def wait_for_page(self, newPage: Page, timeout: int = 30000) -> Page:
        """
        页面超时等待
        :param newPage:
        :param timeout:
        :return:
        """
        newPage.wait_for_timeout(timeout)

    @UIlogging
    def wait_for_page_load(self, newPage: Page, mode: str):
        """
        用于在case用例中直接使用
        :param self:
        :param newPage:
        :param mode: load、networkidle
        :return:
        """
        newPage.wait_for_load_state(mode)

    @UIlogging
    def fill_price_reason_if_exists(self, page: Page):
        """
        房客源：填充均价监测原因（如果存在）
        :param page:
        :return:
        """
        if page.get_by_text("填写原因>").is_visible(timeout=2000):
            page.get_by_text("填写原因>").click()
            page.get_by_role("radio", name="复式").click()
            page.get_by_role("button", name="保存").click()

    @UIlogging
    def get_content_by_int(self, newPage: Page, locatorStr: str) -> int:
        """
        提取文本返回中的数字，暂用于首页校验
        :param newPage:
        :param locatorStr:
        :return:
        """
        text = newPage.locator(locatorStr).text_content().strip()
        match = re.search(r'\d+', text)
        if not match:
            return 0
        return int(match.group())


def auto_check_errors(check_type="soft"):
    """
    装饰器：在方法执行后自动检查页面错误
    :param check_type: "strict" - 严格模式，发现错误立即中断测试
                      "soft" - 软模式，只记录错误不中断测试
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 执行原方法
            try:
                result = func(*args, **kwargs)
            except Exception as e:
                # 如果原方法抛出异常，先记录再重新抛出
                logger.error(f"方法 {func.__name__} 执行时发生异常: {str(e)}")
                raise e

            # 获取page对象
            page = None
            if args and hasattr(args[0], 'page'):
                page = args[0].page
            else:
                # 尝试从参数中找到Page对象
                for arg in args:
                    if hasattr(arg, 'page'):
                        page = arg.page
                        break
                    elif str(type(arg)).find('Page') != -1:
                        page = arg
                        break

            if page:
                base_page = BasePage(page)
                if check_type == "strict":
                    base_page.check_page(page)
                else:
                    base_page.check_page_errors_soft(page)

            return result

        return wrapper

    return decorator
