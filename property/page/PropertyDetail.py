# -*- coding: utf-8 -*-
# @Time : 2024/4/16 22:04
# @Author : ruanyf1
import logging
import re
import time
from asyncio import timeout

from playwright.async_api import Page, Locator
from base.BasePage import BasePage
from property.page.ServerApi import ServerApi
from utils.LoggerDecorator import UIlogging

"""
房源详情
"""


class PropertyDetail(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.api = ServerApi()

    @UIlogging
    def select_entrust_type(self, newPage: Page, entrustType: str) -> None:
        """
        房源维护选择申请挂牌委托 (不区分挂牌和VIP)
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text(entrustType).click()

    @UIlogging
    def property_phone_manage(self, newPage: Page, phone: str) -> None:
        """
        房源电话管理
        :return:
        """
        newPage.get_by_text("房源维护").first.click()
        newPage.get_by_text("房源电话管理").click()
        newPage.wait_for_timeout(timeout=2000)
        newPage.get_by_role("button", name="增加新联系人").click()
        newPage.get_by_role("cell", name="", exact=True).get_by_placeholder("请选择").click()
        newPage.get_by_text("业主", exact=True).click()
        newPage.wait_for_timeout(timeout=500)
        newPage.get_by_placeholder("请输入").nth(1).click()
        newPage.get_by_placeholder("请输入").nth(1).fill("测试")
        newPage.wait_for_timeout(timeout=300)
        newPage.get_by_placeholder("位手机号码").click()
        newPage.get_by_placeholder("位手机号码").fill(phone)
        self.close_popup(newPage, "Close")
        newPage.get_by_role("button", name="保存").click()
        newPage.get_by_role("button", name="关闭").click()

    @UIlogging
    def property_options(self, option: str, newPage: Page) -> Page:
        """
        房源上下架
        :param newPage:
        :return:
        """
        newPage.get_by_text("房源维护").click()
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(option, exact=True).click()
        return page_info.value

    @UIlogging
    def api_scan_detail(self, headers: dict, roomNo: str) -> dict:
        """
        返回扫盘详情接口
        """
        scanDetail = self.api.property_scan_detail(headers=headers, roomNo=roomNo)
        return scanDetail.get('data')

    @UIlogging
    def choice_property_upshelf(self, menu: str, newPage: Page) -> Page:
        """
         选择房源上架类型
        :param menu: 选择菜单
        :param newPage:
        :return:
        """
        with newPage.expect_popup() as upShelfPage:
            newPage.get_by_text(menu).click()
        return upShelfPage.value

    @UIlogging
    def submit_property_upshelf(self,
                                newPage: Page,
                                type: str = "上架",
                                image_path: str = "",
                                listPrice: str = 500,
                                bottomPrice: str = 500
                                ) -> None:
        """
        提交买卖房源上架表单
        :param newPage:
        :param type: 上架/重新上架
        :param listPrice:
        :param bottomPrice:
        :param image_path:
        :return:
        """
        # 房源上架
        if type == "上架":
            newPage.wait_for_timeout(timeout=1000)
            newPage.get_by_placeholder("请选择来源").click()
            newPage.locator("li").filter(has_text="驻守").click()
            newPage.get_by_placeholder("请选择售房动机").click()
            newPage.get_by_text("急售-旅居国外").click()
            newPage.wait_for_timeout(timeout=500)
            price_loc = newPage.get_by_placeholder("挂牌价格(6位以内正整数)")
            price_loc.click()
            price_loc.fill(listPrice)
            bottomPrice_loc = newPage.get_by_placeholder("售底价(6位以内正整数)")
            bottomPrice_loc.click()
            bottomPrice_loc.fill(bottomPrice)
            # 均价监测，没有不影响上架
            newPage.wait_for_timeout(timeout=1000)
            self.fill_price_reason_if_exists(newPage)
            newPage.wait_for_timeout(timeout=1000)
        else:
            # 重新上架页面需要加载
            newPage.wait_for_load_state("load")
            newPage.wait_for_timeout(timeout=2000)

        # 上架 + 重新上架 公用逻辑
        # 买卖去除附件上传 20260716
        # newPage.locator("//input[@type='file']").first.set_input_files(image_path)
        # newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_role("button", name="提交").click()
        # newPage.get_by_role("button", name="我已知晓，继续").click()

    def audit_property(self, newPage: Page, type: str) -> None:
        """
        房源审核
        :param newPage:
        :param headers:
        :param propertyEffectiveNo:
        :return:
        """
        newPage.get_by_text("房源百分百").click()
        newPage.get_by_role("button", name="%回访").click()
        newPage.locator(".property-percent > div:nth-child(4)").click()
        newPage.get_by_placeholder("请填写跟进记录，最少输入10个字符").fill(f"自动化-{type}-店长百分百审核房源信息")
        newPage.get_by_role("radio", name="有效上架").click()
        newPage.get_by_role("button", name="确认").click()

    @UIlogging
    def submit_rent_upshelf(self, newPage: Page, listPrice: str, type: str, image_path: str) -> None:
        """
        提交租赁房源上架表单
        :param newPage:
        :param rentPrice:
        :param type: rent 整租 single 合租
        :return:
        """
        newPage.wait_for_timeout(timeout=1000)
        if type == '整租':
            # 租赁三价合一去除底价
            newPage.get_by_placeholder("请选择来源").click()
            newPage.locator("li").filter(has_text="驻守").click()
            newPage.get_by_placeholder("挂牌价格(6位以内正整数)").click()
            newPage.get_by_placeholder("挂牌价格(6位以内正整数)").fill(listPrice)
            # newPage.get_by_placeholder("底价(不能大于挂牌价)").click()
            # newPage.get_by_placeholder("底价(不能大于挂牌价)").fill(bottomPrice)
            newPage.locator("//input[@type='file']").first.set_input_files(image_path)
        else:
            newPage.get_by_role("radio", name="出租-合租 可上架").click()
            newPage.get_by_placeholder("请选择来源").click()
            newPage.locator("li").filter(has_text="驻守").click()
            newPage.locator("div").filter(has_text=re.compile(r"^上架类型.*共0间$")).locator("i").nth(3).click()
            newPage.get_by_placeholder("单间类型").click()
            newPage.get_by_text("单间").click()
            newPage.get_by_placeholder("请选择", exact=True).click()
            newPage.get_by_text("主卧").click()
            newPage.get_by_text("朝东", exact=True).click()
            newPage.get_by_placeholder("租金(6位以内正整数)").click()
            newPage.get_by_placeholder("租金(6位以内正整数)").fill(listPrice)
            newPage.locator("//input[@type='file']").first.set_input_files(image_path)
        newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_role("button", name="提交").click()
        # newPage.get_by_role("button", name="我已知晓，继续").click()
        newPage.wait_for_timeout(1000)

    @UIlogging
    def check_sucess_submit(self, newPage: Page) -> Locator:
        """
        校验流程是否提交成功
        :return:
        """
        newPage.get_by_text("出售上架").click()
        return newPage.locator(".el-message__content")

    @UIlogging
    def property_verify(self, newPage: Page, headers: dict, propertyEffectiveNo: str) -> None:
        """
        房源验真
        :param newPage:
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("申请验真").click()
        newPage.get_by_role("button", name="发送").first.click()
        newPage.get_by_placeholder("请输入").click()
        time.sleep(3)  # 等待验证码落库
        smsCode = self.api.sms_code(headers, propertyEffectiveNo)
        newPage.get_by_placeholder("请输入").fill(smsCode)
        newPage.get_by_role("button", name="提交").click()
        newPage.get_by_role("button", name="我知道了").click()
        # return newPage.get_by_role("dialog")

    @UIlogging
    def edit_publish_message(self, newPage: Page) -> None:
        """
        编辑房源发布信息
        :param newPage:
        :return:
        """
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_role("tab", name="发布信息").click()
        newPage.get_by_text("编辑发布").click()
        # priceLoc = newPage.locator("div").filter(has_text=re.compile(r"^内网挂牌价：.*万元$")).get_by_role("textbox")
        # priceLoc.click()
        # priceLoc.fill("500")
        newPage.get_by_text("使用范文").click()
        # 页面改造去掉了，2025-12-11
        # newPage.locator("div").filter(has_text=re.compile(r"^发布标题：.* 使用范文$")).locator("span").nth(
        #     3).click()
        # newPage.locator("div").filter(has_text=re.compile(r"^小区介绍：使用范文$")).locator("span").click()
        # newPage.locator("div").filter(has_text=re.compile(r"^税费解析：使用范文$")).locator("span").click()
        # newPage.locator("div").filter(has_text=re.compile(r"^周边配套：使用范文$")).locator("span").click()
        # newPage.locator("div").filter(has_text=re.compile(r"^交通出行：使用范文$")).locator("span").click()
        # newPage.locator("div").filter(has_text=re.compile(r"^业主心态：使用范文$")).locator("span").click()
        newPage.get_by_role("button", name="保存提交").click()

    @UIlogging
    def edit_publish_rent_message(self, newPage: Page) -> None:
        """
        编辑租赁房源发布信息
        :param newPage:
        :return:
        """
        newPage.wait_for_load_state("load")
        newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_role("tab", name="发布信息").click()
        newPage.get_by_text("编辑发布").click()
        # priceLoc = newPage.locator("div").filter(has_text=re.compile(r"^内网挂牌价：.*元$")).get_by_role("textbox")
        # priceLoc.click()
        # priceLoc.fill("5000")
        newPage.get_by_text("使用范文").click()
        newPage.get_by_role("button", name="保存提交").click()

    @UIlogging
    def start_picture_flow(self, newPage: Page) -> None:
        """
        实勘管理-发起实勘流程
        :param newPage:
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("实勘管理").click()
        picLoc = newPage.get_by_role("button", name="预约实勘")
        picPage = self.open_new_page(locator=picLoc, newPage=newPage)
        picPage.get_by_role("button", name="选择时间及摄影师").click()
        picPage.locator("xpath=//span[text()='可选']").first.click()
        picPage.get_by_label("预约拍摄").get_by_role("button", name="提交").click()
        picPage.get_by_role("radio", name="是").first.click()
        picPage.get_by_role("radio", name="已租").click()
        picPage.get_by_role("radio", name="有").click()
        picPage.get_by_role("radio", name="是").nth(1).click()
        picPage.get_by_role("textbox").click()
        picPage.get_by_role("textbox").press("CapsLock")
        picPage.get_by_role("textbox").fill("自动化测试发起实勘申请")
        picPage.locator(".el-checkbox__inner").click()
        picPage.get_by_role("button", name="提交").click()

    @UIlogging
    def check_picture_flow(self, newPage: Page) -> int:
        """
        实勘管理-检查实勘是否发起成功
        :param newPage:
        :return:
        """
        newPage.get_by_text("房源维护").click()
        newPage.get_by_text("实勘管理").click()
        return newPage.get_by_role("button", name="申请变更").count()

    @UIlogging
    def publish_by_sale(self, newPage: Page) -> None:
        """
        发布二手房源
        :param newPage:
        :return:
        """
        newPage.wait_for_load_state("load")
        newPage.get_by_role("tab", name="发布信息").click()
        newPage.wait_for_timeout(timeout=1000)
        newPage.get_by_text("发布", exact=True).first.click()
        self.wait_for_alert(newPage, '操作成功')

    @UIlogging
    def property_top_title(self, newPage: Page, entrustName: str) -> Locator:
        """
        返回房源顶部title信息
        :param newPage:
        :return:
        """
        newPage.wait_for_timeout(1500)
        return newPage.get_by_text(entrustName).first

    @UIlogging
    def property_profit_tab(self, newPage: Page, profit_name: str) -> str:
        """
        权益人Tab,返回权益人
        :param newPage:
        :return:
        """
        newPage.get_by_role("tab", name="权益人").click()
        newPage.wait_for_timeout(1000)
        delegate_label = newPage.locator(f'label:has-text("{profit_name}")')
        delegate_value = delegate_label.locator('xpath=following-sibling::span[1]')
        delegate_text = delegate_value.text_content().strip()
        return delegate_text

    @UIlogging
    def property_entrust_tab(self, newPage: Page, entrustName: str) -> Locator:
        """
        委托人Tab
        :param newPage:
        :return:
        """
        newPage.get_by_role("tab", name="维护记录").click()
        newPage.get_by_role("radio", name="委托").click()
        newPage.wait_for_timeout(1000)
        return newPage.get_by_role("cell", name=entrustName).locator("div").first

    @UIlogging
    def properyty_detail_follow(self, newPage: Page):
        """
        房源详情跟进
        :param newPage:
        :return: (电话号码, 是否真实号码次数用尽脱敏) 元组
        """
        newPage.get_by_text("添加跟进").click()
        newPage.get_by_text("号码管理").click()
        newPage.get_by_role("button", name="关闭").click()
        # 真实号码 span 被内部 details-dialog 遮罩拦截 hit-target，使用 dispatch_event 绕过
        newPage.get_by_text("真实号码").first.dispatch_event("click")
        newPage.wait_for_timeout(300)

        # 检测是否真实号码次数用尽（el-message--error 提示，会自动消失）
        # 次数用尽时无法查看全号，页面仅展示脱敏号码（如 177****3663）
        times_exhausted = newPage.get_by_text(
            "您今天的查看次数已经用尽，请明天再试。"
        ).first.is_visible()

        # 等待文本内容更新
        phoneLoc = newPage.locator("xpath=//dd/span[1]")
        newPage.wait_for_timeout(500)
        current_text = phoneLoc.first.text_content(timeout=1000)
        phoneNum = current_text.strip() if current_text else ""

        if times_exhausted:
            logging.info(f"[properyty_detail_follow] 真实号码次数用尽，返回脱敏号码: {phoneNum}")

        newPage.locator("label").filter(has_text="理盘").click()
        # 跟进模块改动，不再需要点击号码按钮拨打
        # newPage.locator(".tw-phone-icon").first.click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="取消").click()
        return phoneNum, times_exhausted

    @UIlogging
    def manager_properyty_detail_follow(self, newPage: Page) -> str:
        """
        房源详情跟进
        :param newPage:
        :return: (电话号码, 是否真实号码次数用尽脱敏) 元组
        """
        newPage.locator("li").filter(has_text="添加跟进").locator("span").click()
        newPage.get_by_text("号码管理").click()
        newPage.get_by_role("button", name="关闭").click()
        newPage.get_by_text("真实号码", exact=True).first.click()
        newPage.wait_for_timeout(300)

        # 检测是否真实号码次数用尽（el-message--error 提示，会自动消失）
        # 次数用尽时无法查看全号，页面仅展示脱敏号码（如 177****3663）
        times_exhausted = newPage.get_by_text(
            "您今天的查看次数已经用尽，请明天再试。"
        ).first.is_visible()

        # 等待文本内容更新
        phoneLoc = newPage.locator("xpath=//dd/span[1]")
        newPage.wait_for_timeout(500)
        current_text = phoneLoc.first.text_content(timeout=1000)
        phoneNum = current_text.strip() if current_text else ""

        if times_exhausted:
            logging.info(f"[manager_properyty_detail_follow] 真实号码次数用尽，返回脱敏号码: {phoneNum}")

        newPage.locator("label").filter(has_text="理盘").click()
        # 跟进模块改动，不再需要点击号码按钮拨打
        # newPage.locator(".tw-phone-icon").first.click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="取消").click()
        return phoneNum, times_exhausted

    @UIlogging
    def property_weihu_menu(self, newPage: Page, menuName: str) -> None:
        """
         房源维护-打开钥匙
        :param newPage:
        :return:
        """
        newPage.locator("dd").filter(has_text=menuName).click()
        newPage.wait_for_timeout(timeout=500)

    @UIlogging
    def property_survey_menu(self, newPage: Page) -> bool:
        """
         房源维护-实勘处理
        :param newPage:
        :return:
        """
        picLocFlag = False
        try:
            if newPage.get_by_role("button", name='预约实勘', exact=True).first.is_enabled(timeout=1000):
                picLocFlag = True
        except Exception as e:
            pass
        finally:
            return picLocFlag

    @UIlogging
    def close_survey_change_dialog(self, newPage: Page) -> None:
        """
        关闭实勘变更窗口
        :param newPage:
        :return:
        """
        newPage.get_by_role("dialog", name="请选择").get_by_label("Close").click()
        newPage.get_by_label("实勘申请记录").get_by_label("Close").click()

    @UIlogging
    def open_follow_record_tab(self, newPage: Page) -> None:
        """
        房源详情-切换到维护记录tab
        :param newPage:
        :return:
        """
        newPage.get_by_role("tab", name="维护记录").click()
        newPage.wait_for_timeout(timeout=500)

    @UIlogging
    def open_follow_attachment_preview(self, newPage: Page) -> None:
        """
        房源详情-维护记录-点击附件打开图片预览
        :param newPage:
        :return:
        """
        newPage.get_by_text("个").first.click()
        newPage.wait_for_timeout(timeout=1000)

    @UIlogging
    def is_attachment_preview_open(self, newPage: Page, timeout: int = 5000) -> bool:
        """
        房源详情-维护记录-判断附件预览窗口是否打开
        :param newPage:
        :param timeout:
        :return: 预览窗口打开返回 True，否则 False
        """
        return newPage.locator(".el-image-viewer__btn > .el-icon-close").is_visible(timeout=timeout)

    @UIlogging
    def close_follow_attachment_preview(self, newPage: Page) -> None:
        """
        房源详情-维护记录-关闭图片预览
        :param newPage:
        :return:
        """
        newPage.locator(".el-image-viewer__btn > .el-icon-close").click()

    @UIlogging
    def start_visit(self, newPage: Page) -> Page:
        """
        房源详情-发起拜访
        关闭初始弹框 → 发起行程 → 拜访 → 判断是否需要创建新拜访
        :param newPage: 房源详情页
        :return: 拜访表单页面
        """
        # 发起行程 → 拜访
        newPage.get_by_text("发起行程").click()

        # 点击拜访，判断是直接打开新页面还是弹出确认框
        try:
            with newPage.expect_popup(timeout=3000) as page_info:
                newPage.get_by_text("拜访").click()
            # 无历史拜访记录，点击拜访直接打开新页面
            return page_info.value
        except Exception:
            # 有历史拜访记录，弹出确认框，点击"否，要创建新拜访"打开新页面
            with newPage.expect_popup(timeout=3000) as page_info:
                newPage.get_by_role("button", name="否，要创建新拜访").click()
            return page_info.value

    @UIlogging
    def fill_visit_form(self, visitPage: Page, address: str = "经纪人发起拜访地点") -> None:
        """
        填写拜访表单并提交
        :param visitPage: 拜访表单页面
        :param address: 拜访地址
        :return:
        """
        visitPage.get_by_placeholder("请选择").click()
        try:
            visitPage.get_by_role("listitem").click(timeout=2000)
        except Exception:
            # 兜底：下拉列表项未命中，通过模糊匹配选择(测试号码)
            visitPage.get_by_text("测*").click()
        visitPage.get_by_placeholder("请输入", exact=True).click()
        visitPage.get_by_placeholder("请输入", exact=True).fill(address)
        visitPage.locator("label").filter(
            has_text="确认知晓以上注意事项，且所有信息填写无误"
        ).locator("span").nth(1).click()
        visitPage.get_by_role("button", name="确认").click()
        # 等待拜访记录回写（后端异步写入，避免立即进详情查不到状态）
        visitPage.wait_for_timeout(2000)

    @UIlogging
    def start_visit_verify(self, visitPage: Page) -> None:
        """
        发起拜访验证
        :param visitPage:
        :return:
        """
        visitPage.get_by_role("button", name="发起验证").click()

    @UIlogging
    def close_visit_verify_dialog(self, visitPage: Page) -> None:
        """
        关闭拜访验证弹框
        :param visitPage:
        :return:
        """
        visitPage.get_by_role("button", name="Close").click()

    @UIlogging
    def modify_visit_appointment(self, visitPage: Page) -> None:
        """
        修改拜访预约
        :param visitPage:
        :return:
        """
        visitPage.get_by_role("button", name="修改预约").click()
        visitPage.locator("label").filter(
            has_text="确认知晓以上注意事项，且所有信息填写无误"
        ).locator("span").nth(1).click()
        visitPage.get_by_role("button", name="确认").click()
        # 等待拜访记录回写（后端异步写入，避免立即进详情查不到状态）
        visitPage.wait_for_timeout(2000)
        # 等待拜访记录回写（后端异步写入，避免立即进详情查不到状态）
        visitPage.wait_for_timeout(2000)

    @UIlogging
    def open_visit_record_tab(self, detailPage: Page) -> None:
        """
        房源详情-维护记录-切换到拜访记录
        :param detailPage: 房源详情页
        :return:
        """
        detailPage.get_by_role("tab", name="维护记录").click()
        detailPage.get_by_role("radio", name="拜访").click()
        detailPage.wait_for_timeout(timeout=500)

    @UIlogging
    def open_visit_detail(self, detailPage: Page) -> Page:
        """
        房源详情-维护记录-点击查看打开拜访详情页
        :param detailPage: 房源详情页
        :return: 拜访详情页
        """
        with detailPage.expect_popup() as page_info:
            detailPage.get_by_text("查看", exact=True).nth(1).click()
        return page_info.value
