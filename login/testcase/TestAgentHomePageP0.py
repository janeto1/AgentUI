# -*- coding: utf-8 -*-
# @Time : 2026/2/13
# @Author : ruanyf1
import allure
import pytest

from base.BaseTestCase import BaseTestCase
from login.page.model import AgentInfo


@allure.feature("业务首页工作台")
class TestAgentHomePageP0(BaseTestCase):

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人 - 首页中间模块检查")
    def test_agent_home_middle_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、人员分、积分、业绩排名、考勤、行程、团队战报、聚焦好房、必看好房
        :param pro_agent: 经纪人会话
        :return:
        """

        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.agentRole
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)
            homePage.agent_locator_home_page(loginPage, role)
            login.check_page(loginPage)

        with allure.step("- 检查自定义白板"):
            homePage.write_board_new(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("- 检查月白板"):
            homePage.write_board_new(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("- 检查周（贴灯）白板"):
            homePage.write_board_new(loginPage, "周(贴灯)")
            login.check_page(loginPage)

        with allure.step("- 检查周白板"):
            homePage.write_board_new(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("- 检查日白板"):
            homePage.home_keyword_exact(loginPage, "查看全组")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("- 检查房源任务"):
            homePage.home_keyword_exact(loginPage, "房源任务")
            login.check_page(loginPage)

        with allure.step("- 检查人资数据"):
            homePage.home_keyword_exact(loginPage, "人资数据")
            login.check_page(loginPage)

        with allure.step("- 检查商机"):
            homePage.home_keyword_match(loginPage, "商机")
            login.check_page(loginPage)

        with allure.step("- 检查权益"):
            homePage.home_keyword_exact(loginPage, "权益")
            login.check_page(loginPage)

        with allure.step("- 检查团队战报-更多"):
            homePage.home_keyword_exact(loginPage, "每日必做")
            zhan_bao_page = homePage.home_newpage(loginPage, "更多")
            login.check_page(zhan_bao_page)
            login.close_page(zhan_bao_page)

        with allure.step("- 检查必看好房"):
            homePage.home_keyword_match(loginPage, "必看好房入")
            login.check_page(loginPage)

        with allure.step("- 检查首页个人档案"):
            person_page = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(person_page)
            login.close_page(person_page)

        with allure.step("- 检查人员分"):
            personpoints_page = homePage.home_newpage_match(loginPage, "人员分 ", 1)
            login.check_page(personpoints_page)
            login.close_page(personpoints_page)

        with allure.step("- 检查积分"):
            point_page = homePage.home_newpage_match(loginPage, "积分", 1)
            login.check_page(point_page)
            login.close_page(point_page)

        with allure.step("- 业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("- 检查考勤"):
            homePage.get_text_by_index(loginPage, proEmployee.agentName)
            attendance_page = homePage.home_newpage(loginPage, "考勤")
            login.check_page(attendance_page)
            login.close_page(attendance_page)

        with allure.step("- 检查公告"):
            homePage.home_locator(loginPage, "header .el-popover__reference-wrapper:has-text('消息')")
            gonggao_page = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggao_page)
            login.close_page(gonggao_page)

        with allure.step("- 检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwen_page = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwen_page)
            login.close_page(xinwen_page)

        with allure.step("- 添加行程"):
            homePage.add_work_schedule(loginPage)
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("- 经纪人登出"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-首页左侧模块检查")
    def test_agent_home_left_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3D
        :param pro_agent:
        :return:
        """
        with allure.step("- 经纪人登录"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.agentRole
            self.register_logout_cleanup(login, loginPage, proEmployee.agentName, proEmployee.agentRole)
            homePage.agent_locator_home_page(loginPage, role)
            responsibilityloc = "//div[text()='责任户数']/following-sibling::div"
            roomcnt = homePage.home_locator_count(loginPage, responsibilityloc)
            if roomcnt > 0:
                homePage.home_locator(loginPage, responsibilityloc)
                login.check_page(loginPage)

        with allure.step("- 我的责任-责任户数-责任户数大于0-触发检查-责任室号"):
            if roomcnt > 0:
                homePage.home_locator(loginPage, "//tbody/tr[1]/td[2]/div/span")
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("- 责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiloc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeicnt = homePage.home_locator_count(loginPage, wanbeiloc)
            if wanbeicnt > 0:
                homePage.home_locator(loginPage, wanbeiloc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("- 小区挂牌-市场挂牌"):
            markerlisting_page = homePage.home_newpage(loginPage, "市场挂牌")
            login.check_page(markerlisting_page)
            login.close_page(markerlisting_page)

        with allure.step("- 小区挂牌-未标记"):
            weibiaoji_page = homePage.home_newpage(loginPage, "未标记")
            login.check_page(weibiaoji_page)
            login.close_page(weibiaoji_page)

        with allure.step("- 小区挂牌-新上"):
            xinshang_page = homePage.home_newpage_match(loginPage, "新上")
            login.check_page(xinshang_page)
            login.close_page(xinshang_page)

        with allure.step("- 成交分析-成交分析-买卖"):
            marketdealloc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketdealcnt = homePage.home_locator_count(loginPage, marketdealloc)
            if marketdealcnt > 0:
                homePage.home_locator(loginPage, marketdealloc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "Close")

        with allure.step("- 3D2D交互检查-3D或2D"):
            # 这里不确定当前登录人是否有责任信息、3D信息，根据具体情况而定，存在数据则检查
            map3D2Dloc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3D2Dlocflag = homePage.is_element_visible(map3D2Dloc)
            if map3D2Dlocflag:
                homePage.close_flow_popup(loginPage)
                homePage.home_locator(loginPage, map3D2Dloc)
                login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-热力地图"):
            if map3D2Dlocflag:
                homePage.home_keyword_exact(loginPage, "热力地图")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-销控表"):
            if map3D2Dlocflag:
                homePage.home_keyword_exact(loginPage, "销控表")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("- 3D2D交互检查-2D地图"):
            # 路径若存在，那么上面一定是3D，此块定位的是2D
            map2Dloc = "//div[@class='card-border display-if']/div[1]/div[2]"
            map2Dlocflag = homePage.is_element_visible(map2Dloc)
            if map2Dlocflag:
                homePage.home_locator(loginPage, map2Dloc)
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("- 经纪人登出"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-首页中间模块检查")
    def test_shop_home_middle_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param pro_shop:
        :return:
        """

        with allure.step("- 店长登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.shopRole
            self.register_logout_cleanup(login, loginPage, proEmployee.shopName, proEmployee.shopRole)
            homePage.agent_locator_home_page(loginPage, role)
            login.check_page(loginPage)

        with allure.step("- 每日必管"):
            homePage.home_keyword_exact(loginPage, "每日必管")
            login.check_page(loginPage)

        with allure.step("- 组内行程"):
            homePage.shop_group_schedule(loginPage)
            login.check_page(loginPage)
            login.close_popup(loginPage, "close drawer")

        with allure.step("- 白板-日"):
            homePage.home_keyword_exact(loginPage, "白板")
            login.check_page(loginPage)

        with allure.step("- 白板-自定义"):
            homePage.write_board_new(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("- 白板-月"):
            homePage.write_board_new(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("- 白板-周（贴灯）"):
            homePage.write_board_new(loginPage, "周(贴灯)")
            login.check_page(loginPage)

        with allure.step("- 白板-周"):
            homePage.write_board_new(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("- 检查人资数据"):
            homePage.home_keyword_exact(loginPage, "人资数据")
            login.check_page(loginPage)

        with allure.step("- 检查商机"):
            homePage.home_keyword_match(loginPage, "商机")
            login.check_page(loginPage)

        with allure.step("- 检查权益"):
            homePage.home_keyword_exact(loginPage, "权益")
            login.check_page(loginPage)

        with allure.step("- 新媒体"):
            homePage.shop_new_video(loginPage)
            login.check_page(loginPage)

        with allure.step("- 团队数据"):
            homePage.home_keyword_exact(loginPage, "团队数据")
            login.check_page(loginPage)

        with allure.step("- 团队数据-人员盘点"):
            has_emploc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
            has_empflag = homePage.is_element_visible(has_emploc)
            if has_empflag:
                pandian_page = homePage.home_newpage_locator(loginPage, has_emploc)
                login.check_page(pandian_page)
                login.close_page(pandian_page)

        with allure.step("- 检查团队战报-更多"):
            homePage.home_keyword_exact(loginPage, "每日必做")
            zhanbao_page = homePage.home_newpage(loginPage, "更多")
            login.check_page(zhanbao_page)
            login.close_page(zhanbao_page)

        with allure.step("- 检查必看好房"):
            homePage.home_keyword_match(loginPage, "必看好房入")
            login.check_page(loginPage)

        with allure.step("- 检查首页个人档案"):
            person_page = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(person_page)
            login.close_page(person_page)

        with allure.step("- 业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("- 检查考勤"):
            homePage.get_text_by_index(loginPage, proEmployee.shopName)
            attendance_page = homePage.home_newpage(loginPage, "考勤")
            login.check_page(attendance_page)
            login.close_page(attendance_page)

        with allure.step("- 检查公告"):
            homePage.home_locator(loginPage, "header .el-popover__reference-wrapper:has-text('消息')")
            gonggao_page = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggao_page)
            login.close_page(gonggao_page)

        with allure.step("- 检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwen_page = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwen_page)
            login.close_page(xinwen_page)

        with allure.step("- 店长登出"):
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-首页左侧模块检查")
    def test_shop_home_left_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3D
        :param pro_shop:
        :return:
        """

        with allure.step("- 店长登录"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.shopRole
            self.register_logout_cleanup(login, loginPage, proEmployee.shopName, proEmployee.shopRole)
            homePage.agent_locator_home_page(loginPage, role)
            responsibilityloc = "//div[text()='总户数']/following-sibling::div"
            roomcnt = homePage.home_locator_count(loginPage, responsibilityloc)
            if roomcnt > 0:
                homePage.home_locator(loginPage, responsibilityloc)
                login.check_page(loginPage)

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查-责任室号"):
            if roomcnt > 0:
                homePage.home_locator(loginPage, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("- 责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiloc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeicnt = homePage.home_locator_count(loginPage, wanbeiloc)
            if wanbeicnt > 0:
                homePage.home_locator(loginPage, wanbeiloc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("- 小区挂牌-市场挂牌"):
            markerlisting_page = homePage.home_newpage(loginPage, "市场挂牌")
            login.check_page(markerlisting_page)
            login.close_page(markerlisting_page)

        with allure.step("- 小区挂牌-未标记"):
            weibiaoji_page = homePage.home_newpage(loginPage, "未标记")
            login.check_page(weibiaoji_page)
            login.close_page(weibiaoji_page)

        with allure.step("- 小区挂牌-新上"):
            xinshang_page = homePage.home_newpage_match(loginPage, "新上")
            login.check_page(xinshang_page)
            login.close_page(xinshang_page)

        with allure.step("- 成交分析-成交分析-买卖"):
            marketdealloc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketdealcnt = homePage.home_locator_count(loginPage, marketdealloc)
            if marketdealcnt > 0:
                homePage.home_locator(loginPage, marketdealloc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "Close")

        with allure.step("- 3D2D交互检查-3D或2D"):
            # 这里不确定当前登录人是否有责任信息、3D信息，根据具体情况而定，存在数据则检查
            map3D2Dloc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3D2Dlocflag = homePage.is_element_visible(map3D2Dloc)
            if map3D2Dlocflag:
                homePage.close_flow_popup(loginPage)
                homePage.home_locator(loginPage, map3D2Dloc)
                login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-责任人分配"):
            if map3D2Dlocflag:
                responsibility_page = homePage.home_newpage(loginPage, "责任人分配")
                login.check_page(responsibility_page)
                login.close_page(responsibility_page)

        with allure.step("- 3D2D交互检查-2D"):
            # 存在2D则检查
            map2Dloc = "text=2D"
            map2Dlocflag = homePage.is_element_visible(map2Dloc)
            if map2Dlocflag:
                homePage.home_keyword_exact(loginPage, "2D")
                login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-热力地图"):
            if map3D2Dlocflag:
                homePage.home_keyword_exact(loginPage, "热力地图")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-销控表"):
            if map3D2Dlocflag:
                homePage.home_keyword_exact(loginPage, "销控表")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("- 店长登出"):
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页中间模块检查")
    def test_zj_home_middle_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param pro_zj:
        :return:
        """

        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)
            homePage.manager_locator_home_page(loginPage, role)

        with allure.step("- 登录检查首次加载页面"):
            login.check_page(loginPage)

        with allure.step("- 每日必管"):
            homePage.home_keyword_exact(loginPage, "每日必管")
            login.check_page(loginPage)

        with allure.step("- 检查行程"):
            homePage.home_keyword_exact(loginPage, "检查行程")
            login.check_page(loginPage)

        with allure.step("- 检查行程-选择行程中的第一个店组"):
            existDept = homePage.mannager_select_dept(loginPage, "middle")
            if existDept:
                login.check_page(loginPage)
            login.close_popup(loginPage, "close drawer")

        with allure.step("- 白板-日"):
            homePage.home_keyword_exact(loginPage, "白板")
            login.check_page(loginPage)

        with allure.step("- 白板-自定义"):
            homePage.write_board_manager_new(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("- 白板-月"):
            homePage.write_board_manager_new(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("- 白板-周"):
            homePage.write_board_manager_match_new(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("- 总监-店组下钻"):
            groupcnt = 0

            # 判断白板是否有数据，无数据则跳过下钻
            parent_loc = loginPage.locator("#anchor-whiteboard")
            parent_loc.wait_for(state="visible", timeout=8000)
            no_data_loc = parent_loc.get_by_text("暂无数据", exact=True)
            visible_num = sum(1 for item in no_data_loc.all() if item.is_visible())
            if visible_num > 0:
                allure.step("白板暂无数据，跳过店组下钻")
            else:
                groupcnt = homePage.home_group_board(loginPage)
                login.check_page(loginPage)

        with allure.step("- 检查人资数据"):
            homePage.home_keyword_exact(loginPage, "人资数据")
            login.check_page(loginPage)

        with allure.step("- 新媒体"):
            homePage.get_text_by_index(loginPage, '新媒体')
            login.check_page(loginPage)

        with allure.step("- 团队数据"):
            homePage.home_keyword_exact(loginPage, "团队数据")
            login.check_page(loginPage)

        with allure.step("- 团队数据-人员盘点"):
            existDept = homePage.mannager_select_dept(loginPage, "middle")
            if existDept:
                has_emploc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
                has_empflag = homePage.is_element_visible(has_emploc)
                if has_empflag:
                    pandian_page = homePage.home_newpage_locator(loginPage, has_emploc)
                    login.check_page(pandian_page)
                    login.close_page(pandian_page)

        with allure.step("- 检查团队战报-更多"):
            homePage.home_keyword_exact(loginPage, "每日必做")
            zhanBao_page = homePage.home_newpage(loginPage, "更多")
            login.check_page(zhanBao_page)
            login.close_page(zhanBao_page)

        with allure.step("- 检查必看好房"):
            homePage.home_keyword_match(loginPage, "必看好房入")
            login.check_page(loginPage)

        with allure.step("- 检查首页个人档案"):
            person_page = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(person_page)
            login.close_page(person_page)

        with allure.step("- 业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("- 检查考勤"):
            homePage.get_personal_information(loginPage, proEmployee.zjName)
            attendance_page = homePage.home_newpage(loginPage, "考勤")
            login.check_page(attendance_page)
            login.close_page(attendance_page)

        with allure.step("- 检查公告"):
            homePage.select_by_role(loginPage, "button", "消息")
            gonggao_page = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggao_page)
            login.close_page(gonggao_page)

        with allure.step("- 检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwen_page = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwen_page)
            login.close_page(xinwen_page)

        with allure.step("- 检查核心数统计"):
            assert groupcnt > 2, f"总监白板店组当前只有{groupcnt},不足2个!"

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页左侧模块检查")
    def test_zj_home_left_module(self, login, homePage, proEmployee: AgentInfo) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3D
        :param pro_zj:
        :return:
        """
        with allure.step("- 总监登录"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            self.register_popup_cleanup(loginPage)
            role = proEmployee.zjRole
            self.register_logout_cleanup(login, loginPage, proEmployee.zjName, proEmployee.zjRole)
            homePage.manager_locator_home_page(loginPage, role)

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查"):
            responsibilityloc = "//div[text()='总户数']/following-sibling::div"
            roomcnt = homePage.home_locator_count(loginPage, responsibilityloc)
            if roomcnt > 0:
                homePage.home_locator(loginPage, responsibilityloc)
                login.check_page(loginPage)

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查-责任室号"):
            if roomcnt > 0:
                homePage.home_locator(loginPage, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(loginPage)

        with allure.step("- 我的责任盘-总户数-总户数大于0-筛选架构"):
            existDept = homePage.mannager_select_dept(loginPage, "left")
            if existDept:
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("- 责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiloc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeicnt = homePage.home_locator_count(loginPage, wanbeiloc)
            if wanbeicnt > 0:
                homePage.home_locator(loginPage, wanbeiloc)
                login.check_page(loginPage)

        with allure.step("- 责任盘资源漏斗-未标记-未标记数大于0-筛选架构"):
            existDept = homePage.mannager_select_dept(loginPage, "left")
            if existDept:
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("- 小区挂牌-市场挂牌"):
            markerlisting_page = homePage.home_newpage(loginPage, "市场挂牌")
            login.check_page(markerlisting_page)
            login.close_page(markerlisting_page)

        with allure.step("- 小区挂牌-未标记"):
            weibiaoji_page = homePage.home_newpage(loginPage, "未标记")
            login.check_page(weibiaoji_page)
            login.close_page(weibiaoji_page)

        with allure.step("- 小区挂牌-新上"):
            xinShang_page = homePage.home_newpage_match(loginPage, "新上")
            login.check_page(xinShang_page)
            login.close_page(xinShang_page)

        with allure.step("- 成交分析-成交分析-买卖"):
            marketdealloc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketdealcnt = homePage.home_locator_count(loginPage, marketdealloc)
            if marketdealcnt > 0:
                homePage.home_locator(loginPage, marketdealloc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "Close")

        with allure.step("- 3D2D交互检查-3D或2D"):
            # 这里不确定当前登录人是否有责任信息、3D信息，根据具体情况而定，存在数据则检查
            map3D2Dloc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3D2Dlocflag = homePage.is_element_visible(map3D2Dloc)
            if map3D2Dlocflag:
                homePage.close_flow_popup(loginPage)
                homePage.home_locator(loginPage, map3D2Dloc)
                login.check_page(loginPage)

        with allure.step("- 3D2D 交互检查 -2D"):
            # 存在 2D 则检查
            map2Dloc = "text=2D"
            map3Dloc = "text=3D"
            # 只在 map3D2Dlocflag 为 True 时检查 2D 和 3D 按钮，避免在没有 3D/2D 模块时超时
            if map3D2Dlocflag:
                map2Dlocflag = homePage.is_element_visible(map2Dloc)
                map3Dlocflag = homePage.is_element_visible(map3Dloc)

                if map2Dlocflag and not map3Dlocflag:
                    homePage.home_keyword_exact(loginPage, "2D")
                    login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-热力地图"):
            if map3D2Dlocflag:
                homePage.home_keyword_exact(loginPage, "热力地图")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)

        with allure.step("- 3D2D交互检查-销控表"):
            if map3D2Dlocflag:
                homePage.home_keyword_exact(loginPage, "销控表")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("- 总监登出"):
            login.logout_manager(proEmployee.zjName, loginPage)
