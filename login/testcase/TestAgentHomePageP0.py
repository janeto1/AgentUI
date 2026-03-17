# -*- coding: utf-8 -*-
# @Time : 2026/2/13
# @Author : ruanyf1
import allure
import pytest

from login.page.model import AgentInfo


@allure.feature("业务首页工作台")
class TestAgentHomePageP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-首页中间模块检查")
    def test_agent_home_middle_module(self,
                                      login,
                                      homePage,
                                      proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、人员分、积分、业绩排名、考勤、行程、团队战报、聚焦好房、必看好房
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            login.check_page(loginPage)

        with allure.step("2.检查自定义白板"):
            homePage.write_board_new(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("3.检查月白板"):
            homePage.write_board_new(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("4.检查周（贴灯）白板"):
            homePage.write_board_new(loginPage, "周(贴灯)")
            login.check_page(loginPage)

        with allure.step("5.检查周白板"):
            homePage.write_board_new(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("6.检查日白板"):
            homePage.home_keyword_exact(loginPage, "查看全组")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("7.检查房源任务"):
            homePage.home_keyword_exact(loginPage, "房源任务")
            login.check_page(loginPage)

        with allure.step("8.检查人资数据"):
            homePage.home_keyword_exact(loginPage, "人资数据")
            login.check_page(loginPage)

        with allure.step("9.检查商机"):
            homePage.home_keyword_match(loginPage, "商机")
            login.check_page(loginPage)

        with allure.step("10.检查权益"):
            homePage.home_keyword_exact(loginPage, "权益")
            login.check_page(loginPage)

        with allure.step("11.检查团队战报-更多"):
            homePage.home_keyword_exact(loginPage, "每日必做")
            zhanBaoPage = homePage.home_newpage(loginPage, "更多")
            login.check_page(zhanBaoPage)
            login.close_page(zhanBaoPage)

        with allure.step("12.检查必看好房"):
            homePage.home_keyword_match(loginPage, "必看好房入")
            login.check_page(loginPage)

        with allure.step("13.检查首页个人档案"):
            personPage = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(personPage)
            login.close_page(personPage)

        with allure.step("14.检查人员分"):
            personPointsPage = homePage.home_newpage_match(loginPage, "人员分 ", 1)
            login.check_page(personPointsPage)
            login.close_page(personPointsPage)

        with allure.step("15.检查积分"):
            pointPage = homePage.home_newpage_match(loginPage, "积分", 1)
            login.check_page(pointPage)
            login.close_page(pointPage)

        with allure.step("16.业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("17.检查考勤"):
            homePage.get_text_by_index(loginPage, proEmployee.agentName)
            attendancePage = homePage.home_newpage(loginPage, "考勤")
            login.check_page(attendancePage)
            login.close_page(attendancePage)

        with allure.step("18.检查公告"):
            homePage.home_locator(loginPage, "header .el-popover__reference-wrapper:has-text('消息')")
            gonggaoPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggaoPage)
            login.close_page(gonggaoPage)

        with allure.step("19.检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwenPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwenPage)
            login.close_page(xinwenPage)

        with allure.step("20.添加行程"):
            homePage.add_work_schedule(loginPage)
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("21.经纪人登出系统"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-首页左侧模块检查")
    def test_agent_home_left_module(self,
                                    login,
                                    homePage,
                                    proEmployee: AgentInfo) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3D
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.我的责任盘-责任户数-责任户数大于0-触发检查"):
            loginPage = login.agent_login(proEmployee.agentAcct, proEmployee.agentPwd, proEmployee.agentRole)
            responsibilityLoc = "//div[text()='责任户数']/following-sibling::div"
            roomCnt = homePage.home_locator_count(loginPage, responsibilityLoc)
            if roomCnt > 0:
                homePage.home_locator(loginPage, responsibilityLoc)
                login.check_page(loginPage)

        with allure.step("2.我的责任-责任户数-责任户数大于0-触发检查-责任室号"):
            if roomCnt > 0:
                homePage.home_locator(loginPage, "//tbody/tr[1]/td[2]/div/span")
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("3.责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiLoc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeiCnt = homePage.home_locator_count(loginPage, wanbeiLoc)
            if wanbeiCnt > 0:
                homePage.home_locator(loginPage, wanbeiLoc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("4.小区挂牌-市场挂牌"):
            markerListingPage = homePage.home_newpage(loginPage, "市场挂牌")
            login.check_page(markerListingPage)
            login.close_page(markerListingPage)

        with allure.step("5.小区挂牌-未标记"):
            weiBiaoJiPage = homePage.home_newpage(loginPage, "未标记")
            login.check_page(weiBiaoJiPage)
            login.close_page(weiBiaoJiPage)

        with allure.step("6.小区挂牌-新上"):
            xinShangPage = homePage.home_newpage_match(loginPage, "新上")
            login.check_page(xinShangPage)
            login.close_page(xinShangPage)

        with allure.step("7.成交分析-成交分析-买卖"):
            marketDealLoc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketDealCnt = homePage.home_locator_count(loginPage, marketDealLoc)
            if marketDealCnt > 0:
                homePage.home_locator(loginPage, marketDealLoc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "Close")

        with allure.step("8.3D2D交互检查-3D或2D"):
            # 这里不确定当前登录人是否有责任信息、3D信息，根据具体情况而定，存在数据则检查
            map3D2DLoc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3D2DLocFlag = homePage.is_element_visible(map3D2DLoc)
            if map3D2DLocFlag:
                homePage.home_locator(loginPage, map3D2DLoc)
                login.check_page(loginPage)

        with allure.step("9.3D2D交互检查-热力地图"):
            if map3D2DLocFlag:
                homePage.home_keyword_exact(loginPage, "热力地图")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)

        with allure.step("10.3D2D交互检查-销控表"):
            if map3D2DLocFlag:
                homePage.home_keyword_exact(loginPage, "销控表")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("11.3D2D交互检查-2D地图"):
            # 路径若存在，那么上面一定是3D，此块定位的是2D
            map2DLoc = "//div[@class='card-border display-if']/div[1]/div[2]"
            map2DLocFlag = homePage.is_element_visible(map2DLoc)
            if map2DLocFlag:
                homePage.home_locator(loginPage, map2DLoc)
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("12.经纪人登出系统"):
            login.logout_agent(proEmployee.agentName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-首页中间模块检查")
    def test_shop_home_middle_module(self,
                                     login,
                                     homePage,
                                     proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            login.check_page(loginPage)

        with allure.step("2.每日必管"):
            homePage.home_keyword_exact(loginPage, "每日必管")
            login.check_page(loginPage)

        with allure.step("3.组内行程"):
            homePage.shop_group_schedule(loginPage)
            login.check_page(loginPage)
            login.close_popup(loginPage, "close drawer")

        with allure.step("4.白板-日"):
            homePage.home_keyword_exact(loginPage, "白板")
            login.check_page(loginPage)

        with allure.step("5.白板-自定义"):
            homePage.write_board_new(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("6.白板-月"):
            homePage.write_board_new(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("7.白板-周（贴灯）"):
            homePage.write_board_new(loginPage, "周(贴灯)")
            login.check_page(loginPage)

        with allure.step("8.白板-周"):
            homePage.write_board_new(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("9.检查人资数据"):
            homePage.home_keyword_exact(loginPage, "人资数据")
            login.check_page(loginPage)

        with allure.step("10.检查商机"):
            homePage.home_keyword_match(loginPage, "商机")
            login.check_page(loginPage)

        with allure.step("11.检查权益"):
            homePage.home_keyword_exact(loginPage, "权益")
            login.check_page(loginPage)

        with allure.step("12.新媒体"):
            homePage.shop_new_video(loginPage)
            login.check_page(loginPage)

        with allure.step("13.团队数据"):
            homePage.home_keyword_exact(loginPage, "团队数据")
            login.check_page(loginPage)

        with allure.step("14.团队数据-人员盘点"):
            hasEmpLoc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
            hasEmpFlag = homePage.is_element_visible(hasEmpLoc)
            if hasEmpFlag:
                pandianPage = homePage.home_newpage_locator(loginPage, hasEmpLoc)
                login.check_page(pandianPage)
                login.close_page(pandianPage)

        with allure.step("15.检查团队战报-更多"):
            homePage.home_keyword_exact(loginPage, "每日必做")
            zhanBaoPage = homePage.home_newpage(loginPage, "更多")
            login.check_page(zhanBaoPage)
            login.close_page(zhanBaoPage)

        with allure.step("16.检查必看好房"):
            homePage.home_keyword_match(loginPage, "必看好房入")
            login.check_page(loginPage)

        with allure.step("17.检查首页个人档案"):
            personPage = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(personPage)
            login.close_page(personPage)

        with allure.step("18.业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("19.检查考勤"):
            homePage.get_text_by_index(loginPage, proEmployee.shopName)
            attendancePage = homePage.home_newpage(loginPage, "考勤")
            login.check_page(attendancePage)
            login.close_page(attendancePage)

        with allure.step("20.检查公告"):
            homePage.home_locator(loginPage, "header .el-popover__reference-wrapper:has-text('消息')")
            gonggaoPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggaoPage)
            login.close_page(gonggaoPage)

        with allure.step("21.检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwenPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwenPage)
            login.close_page(xinwenPage)

        with allure.step("22.店长退出登录"):
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-首页左侧模块检查")
    def test_shop_home_left_module(self,
                                   login,
                                   homePage,
                                   proEmployee: AgentInfo) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3D
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """

        with allure.step("1.我的责任盘-总户数-总户数大于0-触发检查"):
            loginPage = login.agent_login(proEmployee.shopAcct, proEmployee.shopPwd, proEmployee.shopRole)
            responsibilityLoc = "//div[text()='总户数']/following-sibling::div"
            roomCnt = homePage.home_locator_count(loginPage, responsibilityLoc)
            if roomCnt > 0:
                homePage.home_locator(loginPage, responsibilityLoc)
                login.check_page(loginPage)

        with allure.step("2.我的责任盘-总户数-总户数大于0-触发检查-责任室号"):
            if roomCnt > 0:
                homePage.home_locator(loginPage, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("3.责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiLoc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeiCnt = homePage.home_locator_count(loginPage, wanbeiLoc)
            if wanbeiCnt > 0:
                homePage.home_locator(loginPage, wanbeiLoc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("4.小区挂牌-市场挂牌"):
            markerListingPage = homePage.home_newpage(loginPage, "市场挂牌")
            login.check_page(markerListingPage)
            login.close_page(markerListingPage)

        with allure.step("5.小区挂牌-未标记"):
            weiBiaoJiPage = homePage.home_newpage(loginPage, "未标记")
            login.check_page(weiBiaoJiPage)
            login.close_page(weiBiaoJiPage)

        with allure.step("6.小区挂牌-新上"):
            xinShangPage = homePage.home_newpage_match(loginPage, "新上")
            login.check_page(xinShangPage)
            login.close_page(xinShangPage)

        with allure.step("7.成交分析-成交分析-买卖"):
            marketDealLoc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketDealCnt = homePage.home_locator_count(loginPage, marketDealLoc)
            if marketDealCnt > 0:
                homePage.home_locator(loginPage, marketDealLoc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "Close")

        with allure.step("8.3D2D交互检查-3D或2D"):
            # 这里不确定当前登录人是否有责任信息、3D信息，根据具体情况而定，存在数据则检查
            map3D2DLoc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3D2DLocFlag = homePage.is_element_visible(map3D2DLoc)
            if map3D2DLocFlag:
                homePage.home_locator(loginPage, map3D2DLoc)
                login.check_page(loginPage)

        with allure.step("9.3D2D交互检查-责任人分配"):
            if map3D2DLocFlag:
                responsibilityPage = homePage.home_newpage(loginPage, "责任人分配")
                login.check_page(responsibilityPage)
                login.close_page(responsibilityPage)

        with allure.step("10.3D2D交互检查-2D"):
            # 存在2D则检查
            map2DLoc = "text=2D"
            map2DLocFlag = homePage.is_element_visible(map2DLoc)
            if map2DLocFlag:
                homePage.home_keyword_exact(loginPage, "2D")
                login.check_page(loginPage)

        with allure.step("11.3D2D交互检查-热力地图"):
            if map3D2DLocFlag:
                homePage.home_keyword_exact(loginPage, "热力地图")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)

        with allure.step("12.3D2D交互检查-销控表"):
            if map3D2DLocFlag:
                homePage.home_keyword_exact(loginPage, "销控表")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("13.店长退出登录"):
            login.logout_agent(proEmployee.shopName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页中间模块检查")
    def test_zj_home_middle_module(self,
                                   login,
                                   homePage,
                                   proEmployee: AgentInfo) -> None:
        """
        包含：白板、人资数据、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            login.check_page(loginPage)

        with allure.step("2.每日必管"):
            homePage.home_keyword_exact(loginPage, "每日必管")
            login.check_page(loginPage)

        with allure.step("3.检查行程"):
            homePage.home_keyword_exact(loginPage, "检查行程")
            login.check_page(loginPage)

        with allure.step("4.检查行程-选择行程中的第一个店组"):
            existDept = homePage.mannager_select_dept(loginPage, "middle")
            if existDept:
                login.check_page(loginPage)
            login.close_popup(loginPage, "close drawer")

        with allure.step("5.白板-日"):
            homePage.home_keyword_exact(loginPage, "白板")
            login.check_page(loginPage)

        with allure.step("6.白板-自定义"):
            homePage.write_board_manager_new(loginPage, "自定义")
            login.check_page(loginPage)

        with allure.step("7.白板-月"):
            homePage.write_board_manager_new(loginPage, "月")
            login.check_page(loginPage)

        with allure.step("8.白板-周"):
            homePage.write_board_manager_match_new(loginPage, "周")
            login.check_page(loginPage)

        with allure.step("9.总监-店组下钻"):
            homePage.home_group_board(loginPage)
            login.check_page(loginPage)

        with allure.step("10.检查人资数据"):
            homePage.home_keyword_exact(loginPage, "人资数据")
            login.check_page(loginPage)

        with allure.step("11.新媒体"):
            homePage.get_text_by_index(loginPage, '新媒体')
            login.check_page(loginPage)

        with allure.step("12.团队数据"):
            homePage.home_keyword_exact(loginPage, "团队数据")
            login.check_page(loginPage)

        with allure.step("13.团队数据-人员盘点"):
            existDept = homePage.mannager_select_dept(loginPage, "middle")
            if existDept:
                hasEmpLoc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
                hasEmpFlag = homePage.is_element_visible(hasEmpLoc)
                if hasEmpFlag:
                    pandianPage = homePage.home_newpage_locator(loginPage, hasEmpLoc)
                    login.check_page(pandianPage)
                    login.close_page(pandianPage)

        with allure.step("14.检查团队战报-更多"):
            homePage.home_keyword_exact(loginPage, "每日必做")
            zhanBaoPage = homePage.home_newpage(loginPage, "更多")
            login.check_page(zhanBaoPage)
            login.close_page(zhanBaoPage)

        with allure.step("15.检查必看好房"):
            homePage.home_keyword_match(loginPage, "必看好房入")
            login.check_page(loginPage)

        with allure.step("16.检查首页个人档案"):
            personPage = homePage.home_newpage(loginPage, "查看档案")
            login.check_page(personPage)
            login.close_page(personPage)

        with allure.step("17.业绩排名检查"):
            homePage.home_keyword_match(loginPage, "业绩排名")
            login.check_page(loginPage)
            login.close_popup(loginPage, "Close")

        with allure.step("18.检查考勤"):
            homePage.get_personal_information(loginPage, proEmployee.zjName)
            attendancePage = homePage.home_newpage(loginPage, "考勤")
            login.check_page(attendancePage)
            login.close_page(attendancePage)

        with allure.step("19.检查公告"):
            homePage.select_by_role(loginPage, "button", "消息")
            gonggaoPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(gonggaoPage)
            login.close_page(gonggaoPage)

        with allure.step("20.检查新闻"):
            homePage.home_keyword_exact(loginPage, "新闻")
            xinwenPage = homePage.home_newpage(loginPage, "查看全部")
            login.check_page(xinwenPage)
            login.close_page(xinwenPage)

        with allure.step("21.总监登出系统"):
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页左侧模块检查")
    def test_zj_home_left_module(self,
                                 login,
                                 homePage,
                                 proEmployee: AgentInfo) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3D
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """

        with allure.step("1.我的责任盘-总户数-总户数大于0-触发检查"):
            loginPage = login.agent_login(proEmployee.zjAcct, proEmployee.zjPwd, proEmployee.zjRole)
            responsibilityLoc = "//div[text()='总户数']/following-sibling::div"
            roomCnt = homePage.home_locator_count(loginPage, responsibilityLoc)
            if roomCnt > 0:
                homePage.home_locator(loginPage, responsibilityLoc)
                login.check_page(loginPage)

        with allure.step("2.我的责任盘-总户数-总户数大于0-触发检查-责任室号"):
            if roomCnt > 0:
                homePage.home_locator(loginPage, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(loginPage)

        with allure.step("3.我的责任盘-总户数-总户数大于0-筛选架构"):
            existDept = homePage.mannager_select_dept(loginPage, "left")
            if existDept:
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("4.责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiLoc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeiCnt = homePage.home_locator_count(loginPage, wanbeiLoc)
            if wanbeiCnt > 0:
                homePage.home_locator(loginPage, wanbeiLoc)
                login.check_page(loginPage)

        with allure.step("5.责任盘资源漏斗-未标记-未标记数大于0-筛选架构"):
            existDept = homePage.mannager_select_dept(loginPage, "left")
            if existDept:
                login.check_page(loginPage)
                login.close_popup(loginPage, "close drawer")

        with allure.step("6.小区挂牌-市场挂牌"):
            markerListingPage = homePage.home_newpage(loginPage, "市场挂牌")
            login.check_page(markerListingPage)
            login.close_page(markerListingPage)

        with allure.step("7.小区挂牌-未标记"):
            weiBiaoJiPage = homePage.home_newpage(loginPage, "未标记")
            login.check_page(weiBiaoJiPage)
            login.close_page(weiBiaoJiPage)

        with allure.step("8.小区挂牌-新上"):
            xinShangPage = homePage.home_newpage_match(loginPage, "新上")
            login.check_page(xinShangPage)
            login.close_page(xinShangPage)

        with allure.step("9.成交分析-成交分析-买卖"):
            marketDealLoc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketDealCnt = homePage.home_locator_count(loginPage, marketDealLoc)
            if marketDealCnt > 0:
                homePage.home_locator(loginPage, marketDealLoc)
                login.check_page(loginPage)
                login.close_popup(loginPage, "Close")

        with allure.step("10.3D2D交互检查-3D或2D"):
            # 这里不确定当前登录人是否有责任信息、3D信息，根据具体情况而定，存在数据则检查
            map3D2DLoc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3D2DLocFlag = homePage.is_element_visible(map3D2DLoc)
            if map3D2DLocFlag:
                homePage.home_locator(loginPage, map3D2DLoc)
                login.check_page(loginPage)

        with allure.step("10.3D2D交互检查-2D"):
            # 存在2D则检查
            map2DLoc = "text=2D"
            map3DLoc = "text=3D"
            map2DLocFlag = homePage.is_element_visible(map2DLoc)
            map3DLocFlag = homePage.is_element_visible(map3DLoc)

            if map2DLocFlag and not map3DLocFlag:
                homePage.home_keyword_exact(loginPage, "2D")
                login.check_page(loginPage)

        with allure.step("11.3D2D交互检查-热力地图"):
            if map3D2DLocFlag:
                homePage.home_keyword_exact(loginPage, "热力地图")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)

        with allure.step("12.3D2D交互检查-销控表"):
            if map3D2DLocFlag:
                homePage.home_keyword_exact(loginPage, "销控表")
                login.wait_for_page_load(loginPage, "load")
                login.check_page(loginPage)
                homePage.home_keyword_exact(loginPage, "返回")

        with allure.step("13.总监退出登录"):
            login.logout_manager(proEmployee.zjName, loginPage)

    @pytest.mark.skip(reason="暂无副总测试账号")
    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("副总首页检查")
    def test_fz_home_page(self,
                          login,
                          homePage,
                          proEmployee: AgentInfo) -> None:
        """
        副总首页检查
        :param login:
        :param homePage:
        :param proEmployee:
        :return:
        """
        with allure.step("1.登录检查首次加载页面"):
            loginPage = login.agent_login(proEmployee.fzAcct, proEmployee.fzPwd, proEmployee.fzRole)
            login.check_page(loginPage)
        login.logout_manager(proEmployee.fzName, loginPage)
