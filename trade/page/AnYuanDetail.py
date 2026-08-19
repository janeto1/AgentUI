# -*- coding: utf-8 -*-
# @Time : 2025/9/26
# @Author : ruanyf1
import logging
import re

from playwright.async_api import Page
from base.BasePage import BasePage
from utils.BaseTool import match_url_value
from utils.DataHanding import DataHandler
from utils.LoggerDecorator import UIlogging
from utils.TimeTool import now_str, time_after
logger = logging.getLogger(__name__)


class AnYuanDetail(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

    def create_anyuan(self, newPage: Page, contract_type: str) -> Page:
        """
        创建案源
        :param newPage:
        :param contract_type:  创建二手案源、创建租赁案源
        :return:
        """
        with newPage.expect_popup() as page_info:
            newPage.get_by_text(contract_type).click()
        anyuanPage = page_info.value
        self.check_page(anyuanPage)
        return anyuanPage

    def edit_anyuan(self, newPage: Page, propertyNo: str) -> str:
        """
        编辑二手案源
        :param newPage:
        :return:
        """
        # logger = logging.getLogger(__name__)
        newPage.get_by_placeholder("请输入房源编号获取房源信息").click()
        newPage.get_by_placeholder("请输入房源编号获取房源信息").fill(propertyNo)
        newPage.get_by_role("button", name="获取房源").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_label("是否第三方：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_label("是否有内购：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_role("button", name="确定").click()
        # 获取弹框的交易编号
        # target_frame = None
        # for frame in newPage.frames:
        #     if "tradeLoad" in frame.url:
        #         target_frame = frame
        #         break
        # if target_frame:
        #     trade_no_cn = target_frame.locator("text=交易编号").text_content().strip()
        #     trade_no = trade_no_cn.split("：")[-1].strip()
        #     print("交易编号:", trade_no)
        #     logger.info(f"交易编号:{trade_no}", )
        # newPage.get_by_role("button", name="完成").click()
        with newPage.expect_popup() as page_info:
            newPage.get_by_role("button", name="制作居间草签合并合同").click()
        jujianPage = page_info.value
        return jujianPage

    def edit_anyuan_rent(self, newPage: Page, propertyNo: str) -> str:
        """
        编辑租赁案源
        :param newPage:
        :return:
        """
        newPage.get_by_placeholder("请输入房源编号获取房源信息").click()
        newPage.get_by_placeholder("请输入房源编号获取房源信息").fill(propertyNo)
        newPage.get_by_role("button", name="获取房源").click()
        newPage.wait_for_timeout(1000)
        newPage.get_by_label("是否二房东/代理人：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_placeholder("请选择").click()
        newPage.get_by_role("option", name="无产权证明").click()
        newPage.get_by_label("是否有内租：").locator("label").filter(has_text="否").locator("span").nth(1).click()
        newPage.get_by_role("button", name="确定").click()
        with newPage.expect_popup() as page_info:
            newPage.get_by_role("button", name="制作签约合同").click()
        qianyuePage = page_info.value
        return qianyuePage

    @UIlogging
    def make_contact_step1(self, newPage: Page):
        """
        制作合同-房源与签约方信息
        :param newPage:
        :return:
        """
        # 房屋情况
        newPage.wait_for_load_state(state="load")
        newPage.wait_for_timeout(1000)
        currUrl = self.get_curr_url(newPage)
        pattern = r'tradeNo=([^&]*)'
        tradeNo = match_url_value(pattern, currUrl)
        DataHandler.write_data_to_file('tradeNo', tradeNo, '二手交易')

        newPage.get_by_placeholder("请输入产权证号").click()
        newPage.get_by_placeholder("请输入产权证号").fill("FCBH0001")

        newPage.wait_for_timeout(500)
        newPage.locator("label").filter(has_text=re.compile(r"^住宅$")).locator("span").nth(1).click()

        newPage.wait_for_timeout(500)
        newPage.get_by_placeholder("请输入地下附属面积").click()
        newPage.get_by_placeholder("请输入地下附属面积").fill("100")
        newPage.get_by_placeholder("请输入车位建筑面积").click()
        newPage.get_by_placeholder("请输入车位建筑面积").fill("50")
        newPage.get_by_placeholder("请输入车位号").click()
        newPage.get_by_placeholder("请输入车位号").fill("CWH0001")
        newPage.wait_for_timeout(500)
        newPage.get_by_label("权利限制：").locator("label").filter(has_text="无").locator("span").nth(1).click()
        newPage.get_by_label("违章搭建：").locator("label").filter(has_text="无").locator("span").nth(1).click()

        # 甲方（卖售人）信息
        newPage.wait_for_timeout(500)
        newPage.get_by_placeholder("请选择证件类型").first.click()
        newPage.get_by_role("option", name="护照").locator("span").click()
        inputIdLoc1 = newPage.get_by_placeholder("请输入证件号码").first
        inputIdLoc1.click()
        inputIdLoc1.fill("HZ0001")

        # 无界 iframe 内定位"不满五"、"不唯一"并删除多余人员信息
        trade_frame = self.find_frame_contains_text(newPage, "不满五")
        trade_frame.locator("label").filter(has_text="不满五").locator("span").nth(1).click()
        trade_frame.locator("label").filter(has_text="不唯一").locator("span").nth(1).click()
        self.remove_extra_persons_in_frame(trade_frame)

        # 乙方（买售人）信息
        newPage.wait_for_timeout(500)
        newPage.get_by_placeholder("请选择证件类型").nth(1).click()
        newPage.get_by_role("option", name="护照").locator("span").click()
        inputIdLoc2 = newPage.get_by_placeholder("请输入证件号码").nth(1)
        inputIdLoc2.click()
        inputIdLoc2.fill("HZ0002")
        inputAddressLoc3 = newPage.get_by_placeholder("请输入联系地址").nth(1)
        inputAddressLoc3.click()
        inputAddressLoc3.fill("乙方地址信息")
        newPage.get_by_role("button", name="下一步").click()

    @UIlogging
    def make_contact_rent_step1(self, newPage: Page, filePath: str):
        """
        制作合同-房源与签约方信息-租赁信息
        :param newPage:
        :return:
        """
        # 房屋基本情况
        newPage.wait_for_load_state(state="load")
        newPage.wait_for_timeout(1000)

        currUrl = self.get_curr_url(newPage)
        pattern = r'tradeNo=([^&]*)'
        tradeNo = match_url_value(pattern, currUrl)
        DataHandler.write_data_to_file('tradeNo', tradeNo, '租赁交易')

        newPage.get_by_placeholder("请输入产权人姓名").click()
        newPage.get_by_placeholder("请输入产权人姓名").fill("产权人姓名")
        newPage.get_by_label("产权证明编号：").click()
        newPage.get_by_text("无产权证明").click()

        newPage.wait_for_timeout(500)
        newPage.locator("label").filter(has_text=re.compile(r"^住宅$")).locator("span").nth(1).click()

        newPage.get_by_placeholder("请输入建筑面积").click()
        newPage.get_by_placeholder("请输入建筑面积").fill("100")

        newPage.wait_for_timeout(500)
        newPage.get_by_placeholder("请选择抵押情况").click()
        newPage.get_by_role("option", name="无抵押").click()
        newPage.locator("label").filter(has_text="整租").locator("span").nth(1).click()

        # 甲方（出租人）信息
        newPage.wait_for_timeout(500)
        newPage.locator("label").filter(has_text="个人").locator("span").nth(1).click()

        newPage.get_by_placeholder("请选择证件类型").first.click()
        newPage.get_by_role("option", name="护照").locator("span").click()
        inputIdLoc1 = newPage.get_by_placeholder("请输入证件号码").first
        inputIdLoc1.click()
        inputIdLoc1.fill("HZ0001")

        inputAddrLoc1 = newPage.get_by_placeholder("请输入联系地址").first
        inputAddrLoc1.click()
        inputAddrLoc1.fill("甲方联系地址")

        newPage.get_by_placeholder("请输入户名").click()
        newPage.get_by_placeholder("请输入户名").fill("甲方户名")
        newPage.get_by_placeholder("请输入帐号").click()
        newPage.get_by_placeholder("请输入帐号").fill("123456")
        newPage.get_by_placeholder("请选择开户银行").click()
        newPage.get_by_text("中国农业银行").click()

        # 删除过多的人员信息（在无界 iframe 中操作）
        rent_frame = self.find_frame_contains_text(newPage, "删除", raise_on_missing=False)
        if rent_frame is not None:
            self.remove_extra_persons_in_frame(rent_frame)

        # 乙方（承租人）信息
        newPage.wait_for_timeout(500)
        newPage.get_by_placeholder("请选择证件类型").nth(1).click()
        newPage.get_by_role("option", name="护照").locator("span").click()
        inputIdLoc2 = newPage.get_by_placeholder("请输入证件号码").nth(1)
        inputIdLoc2.click()
        inputIdLoc2.fill("HZ0002")
        inputAddressLoc3 = newPage.get_by_placeholder("请输入联系地址").nth(1)
        inputAddressLoc3.click()
        inputAddressLoc3.fill("乙方地址信息")
        # 定金情况

        newPage.get_by_placeholder("请输入付定日期").click()
        newPage.get_by_placeholder("请输入付定日期").fill("1")
        newPage.get_by_placeholder("请输入定金金额").click()
        newPage.get_by_placeholder("请输入定金金额").fill("5000")
        newPage.get_by_placeholder("请输入押金金额").click()
        newPage.get_by_placeholder("请输入押金金额").fill("5000")
        # 合同约定
        start, end = time_after(360)  # 租期1年
        now = now_str("%Y-%m-%d")
        newPage.get_by_placeholder("开始日期").click()
        newPage.get_by_placeholder("开始日期").fill(start)
        newPage.get_by_placeholder("结束日期").click()
        newPage.get_by_placeholder("结束日期").fill(end)
        newPage.keyboard.press("Enter")

        newPage.get_by_placeholder("请输入房屋租金").click()
        newPage.get_by_placeholder("请输入房屋租金").fill("5000")

        newPage.get_by_label("交付日期：").click()
        newPage.get_by_label("交付日期：").fill(now)

        newPage.get_by_placeholder("请选择付款方式").click()
        newPage.get_by_role("option", name="3个月").click()
        newPage.get_by_label("首次租金支付日期：").click()
        newPage.get_by_label("首次租金支付日期：").fill(now)

        newPage.get_by_placeholder("请输入每期租金提前").click()
        newPage.get_by_placeholder("请输入每期租金提前").fill("1")
        newPage.get_by_placeholder("请选择物管承担").click()
        newPage.get_by_role("option", name="甲方承担").click()
        newPage.locator("label").filter(has_text=re.compile(r"^否$")).locator("span").nth(1).click()
        newPage.get_by_placeholder("请选择税费承担").click()
        newPage.get_by_role("option", name="甲方承担").click()
        newPage.get_by_placeholder("请输入其他生活缴费").click()
        newPage.get_by_placeholder("请输入其他生活缴费").fill("其他生活缴费")
        newPage.locator("label").filter(has_text="1个月").locator("span").nth(1).click()
        newPage.get_by_placeholder("请输入其他条款").click()
        newPage.get_by_placeholder("请输入其他条款").fill("其他条款")

        # 其他规定
        newPage.get_by_placeholder("百分比，例如100%为全佣").click()
        newPage.get_by_placeholder("百分比，例如100%为全佣").fill("10")
        newPage.locator("label").filter(has_text=re.compile(r"^甲方$")).locator("span").nth(1).click()

        # 打印
        newPage.get_by_role("button", name="完成").click()
        newPage.get_by_role("button", name="确认").click()
        newPage.get_by_role("button", name="我知道了").click()
        newPage.wait_for_timeout(1000)

        # 打印签约合同后页面可能未及时响应，"上传签字合同"tab 未渲染出来。
        # 最多尝试 3 次（首次 + 重试 2 次），每次重新走打印流程+reload+等load，再检查 tab 是否可见。
        upload_tab = newPage.get_by_role("tab", name="上传签字合同")
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            try:
                newPage.get_by_role("button", name="打印签约合同").click()
                newPage.get_by_text("我已了解以下内容").click()
                newPage.get_by_role("button", name="下一步").click()
                newPage.get_by_text("当前本机可以连接打印机、正常打印").click()
                newPage.get_by_text("打印机纸张充足").click()
                newPage.get_by_role("button", name="确认打印").click()
                newPage.wait_for_timeout(1500)
                # 签字页上传
                newPage.reload()
                newPage.wait_for_load_state(state="load")
                upload_tab.wait_for(state="visible", timeout=3000)
                break  # tab 已可见，跳出重试
            except Exception as e:
                if attempt < max_attempts:
                    logger.warning(f"第 {attempt} 次打印签约合同后未出现'上传签字合同'tab，将重试: {e}")
                else:
                    logger.error(f"已重试 {max_attempts} 次仍未出现'上传签字合同'tab: {e}")
                    raise
        upload_tab.click()

        # 上传签字合同
        newPage.get_by_placeholder("请选择日期").click()
        newPage.get_by_placeholder("请选择日期").fill(now)
        newPage.keyboard.press("Enter")
        newPage.get_by_text("需要审核的合同编号：").click()
        newPage.locator("input[type='file']").set_input_files(filePath)
        newPage.wait_for_timeout(1000)

        material_text = newPage.locator("div.upload-item-name").text_content()
        material_number = material_text.split("：")[-1].strip()

        newPage.get_by_text("输入材料编号上传").click()
        newPage.get_by_placeholder("请输入材料编号").click()
        newPage.get_by_placeholder("请输入材料编号").fill(material_number)
        newPage.get_by_role("dialog", name="输入材料编号上传").locator("input[type='file']").set_input_files(filePath)

        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="确认上传").click()

        newPage.get_by_role("button", name="发起签字审批").click()
        newPage.wait_for_timeout(1200)
        newPage.get_by_role("button", name="确认").click()
        newPage.wait_for_timeout(1200)

    @UIlogging
    def make_contact_step2(self, newPage: Page):
        """
        制作合同-交易与贷款信息
        :param newPage:
        :return:
        """
        newPage.wait_for_load_state(state="load")
        newPage.get_by_placeholder("实际成交价").click()
        newPage.get_by_placeholder("实际成交价").fill("5000000")
        newPage.get_by_label("是否存在装修补偿款:").locator("label").filter(has_text="否").locator("span").nth(
            1).click()
        newPage.get_by_placeholder("请输入交易总价").click()
        newPage.get_by_placeholder("请输入交易总价").fill("5000000")
        newPage.get_by_placeholder("请输入定金总额").click()
        newPage.get_by_placeholder("请输入定金总额").fill("1")
        newPage.get_by_placeholder("请输入签订协议日支付金额").click()
        newPage.get_by_placeholder("请输入签订协议日支付金额").fill("1")
        newPage.get_by_placeholder("请输入剩余定金支付约定").click()
        newPage.get_by_placeholder("请输入剩余定金支付约定").fill("1")

        newPage.wait_for_timeout(500)
        # 网签签约后输入框在无界 iframe 内，el-id 动态生成，且为普通 el-input（无 placeholder、非 spinbutton）
        # DOM 结构：label[网签签约后:] -> 父 .el-form-item -> .el-form-item__content -> input.el-input__inner
        step2_frame = self.find_frame_contains_text(newPage, "网签签约后")
        wq_form_item = step2_frame.get_by_text("网签签约后:", exact=False).locator("xpath=..")
        wq_input = wq_form_item.locator(".el-form-item__content input.el-input__inner").first
        wq_input.wait_for(state="visible", timeout=3000)
        wq_input.scroll_into_view_if_needed()
        wq_input.click(timeout=1000)
        wq_input.fill("1")

        newPage.wait_for_timeout(500)
        # 内支付金额也在同一 iframe 中，用 placeholder 定位
        pay_input = step2_frame.get_by_placeholder("请输入支付房款").first
        pay_input.wait_for(state="visible", timeout=3000)
        pay_input.scroll_into_view_if_needed()
        pay_input.click(timeout=1000)
        pay_input.fill("5000000")
        newPage.locator("label").filter(has_text="一次性付款").locator("span").nth(1).click()
        # 逻辑变更 2025-12-11
        # newPage.get_by_label("过户手续：于").click()
        # newPage.get_by_label("过户手续：于").fill(now_str("%Y-%m-%d"))

        newPage.get_by_label("过户手续：于").get_by_placeholder("选择日期").click()
        newPage.get_by_label("过户手续：于").get_by_placeholder("选择日期").fill(now_str("%Y-%m-%d"))
        newPage.get_by_label("前甲乙双方共同申请办理过户，产权转移日期以").click()
        newPage.get_by_role("option", name="浦东").click()

        newPage.locator("div").filter(has_text=re.compile(r"^过户当日支付金额:$")).first.click()
        newPage.wait_for_timeout(500)
        newPage.get_by_label("过户当日支付金额:").click()
        newPage.get_by_label("过户当日支付金额:").fill("0")
        newPage.get_by_label("交房当日支付金额:").click()
        newPage.get_by_label("交房当日支付金额:").fill("0")
        newPage.get_by_label("迁出户口当日支付金额").click()
        newPage.get_by_label("迁出户口当日支付金额").fill("0")

        newPage.wait_for_timeout(500)
        newPage.locator("label").filter(has_text="全部乙方承担").locator("span").nth(1).click()
        newPage.get_by_role("button", name="下一步").click()

    @UIlogging
    def make_contact_step3(self, newPage: Page, filePath: str):
        """
        制作合同-补充、违约及其他条款
        :param newPage:
        :return:
        """
        newPage.wait_for_load_state(state="load")
        newPage.get_by_placeholder("请选择", exact=True).click()
        newPage.get_by_text("上无下无（上家无抵押下家无贷款）").click()
        newPage.get_by_label("甲、乙双方验收交接日期:").click()
        newPage.get_by_label("甲、乙双方验收交接日期:").fill(now_str("%Y-%m-%d"))
        newPage.get_by_text("甲乙双方于").click()
        newPage.get_by_placeholder("请选择日期").click()
        newPage.get_by_placeholder("请选择日期").fill(now_str("%Y-%m-%d"))
        newPage.get_by_label("甲方承诺自上述房地产权利转移之日起的").click()
        newPage.get_by_label("甲方承诺自上述房地产权利转移之日起的").fill("5")
        newPage.get_by_text("无", exact=True).click()
        newPage.get_by_role("button", name="完成").click()
        newPage.get_by_role("button", name="确认").click()

        newPage.wait_for_load_state(state="load")
        # 点击"打印居间合同"后页面可能未及时响应，"上传签字合同"tab 未渲染出来。
        # 最多尝试 3 次（首次 + 重试 2 次），每次重新点打印+打印居间+reload+等load，再检查 tab 是否可见。
        upload_tab = newPage.get_by_role("tab", name="上传签字合同")
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            try:
                newPage.get_by_role("button", name="打印").click()
                newPage.wait_for_timeout(1000)
                newPage.get_by_role("menuitem", name="打印居间合同").click()
                newPage.wait_for_timeout(2000)
                newPage.reload()
                newPage.wait_for_load_state(state="load")
                upload_tab.wait_for(state="visible", timeout=3000)
                break  # tab 已可见，跳出重试
            except Exception as e:
                if attempt < max_attempts:
                    logger.warning(f"第 {attempt} 次打印居间合同后未出现'上传签字合同'tab，将重试: {e}")
                else:
                    logger.error(f"已重试 {max_attempts} 次仍未出现'上传签字合同'tab: {e}")
                    raise
        upload_tab.click()

        newPage.get_by_placeholder("请选择日期").click()
        newPage.get_by_placeholder("请选择日期").fill(now_str("%Y-%m-%d"))
        newPage.get_by_text("材料编号：").click()
        newPage.locator("input[type='file']").set_input_files(filePath)
        newPage.wait_for_timeout(1000)

        material_text = newPage.locator("div.upload-item-name").text_content()
        material_number = material_text.split("：")[-1].strip()

        newPage.get_by_text("输入材料编号上传").click()
        newPage.get_by_placeholder("请输入材料编号").click()
        newPage.get_by_placeholder("请输入材料编号").fill(material_number)
        newPage.get_by_role("dialog", name="输入材料编号上传").locator("input[type='file']").set_input_files(filePath)

        newPage.wait_for_timeout(1000)
        newPage.get_by_role("button", name="确认上传").click()

        newPage.get_by_role("button", name="发起签字审批").click()
        newPage.wait_for_timeout(1200)
        newPage.get_by_role("button", name="确认").click()
        newPage.wait_for_timeout(1200)
