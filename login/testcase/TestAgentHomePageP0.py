# -*- coding: utf-8 -*-
# @Time : 2026/2/13
# @Author : ruanyf1
import allure
import pytest
from conftest import SessionBundle


@allure.feature("业务首页工作台")
class TestAgentHomePageP0:

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人 - 首页中间模块检查")
    def test_agent_home_middle_module(self, agent_session: SessionBundle) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、人员分、积分、业绩排名、考勤、行程、团队战报、聚焦好房、必看好房
        :param agent_session: 经纪人会话
        :return:
        """

        with allure.step("- 初始化页面对象"):
            login_page = agent_session.page  # 直接使用已登录的 page
            login = agent_session.login
            home_page = agent_session.home_page
            home_page.home_keyword_exact(login_page, "首页")

        with allure.step("- 登录检查首次加载页面"):
            login.check_page(login_page)

        with allure.step("- 检查自定义白板"):
            home_page.write_board_new(login_page, "自定义")
            login.check_page(login_page)

        with allure.step("- 检查月白板"):
            home_page.write_board_new(login_page, "月")
            login.check_page(login_page)

        with allure.step("- 检查周（贴灯）白板"):
            home_page.write_board_new(login_page, "周(贴灯)")
            login.check_page(login_page)

        with allure.step("- 检查周白板"):
            home_page.write_board_new(login_page, "周")
            login.check_page(login_page)

        with allure.step("- 检查日白板"):
            home_page.home_keyword_exact(login_page, "查看全组")
            login.check_page(login_page)
            login.close_popup(login_page, "Close")

        with allure.step("- 检查房源任务"):
            home_page.home_keyword_exact(login_page, "房源任务")
            login.check_page(login_page)

        with allure.step("- 检查人资数据"):
            home_page.home_keyword_exact(login_page, "人资数据")
            login.check_page(login_page)

        with allure.step("- 检查商机"):
            home_page.home_keyword_match(login_page, "商机")
            login.check_page(login_page)

        with allure.step("- 检查权益"):
            home_page.home_keyword_exact(login_page, "权益")
            login.check_page(login_page)

        with allure.step("- 检查团队战报-更多"):
            home_page.home_keyword_exact(login_page, "每日必做")
            zhan_bao_page = home_page.home_newpage(login_page, "更多")
            login.check_page(zhan_bao_page)
            login.close_page(zhan_bao_page)

        with allure.step("- 检查必看好房"):
            home_page.home_keyword_match(login_page, "必看好房入")
            login.check_page(login_page)

        with allure.step("- 检查首页个人档案"):
            person_page = home_page.home_newpage(login_page, "查看档案")
            login.check_page(person_page)
            login.close_page(person_page)

        with allure.step("- 检查人员分"):
            personpoints_page = home_page.home_newpage_match(login_page, "人员分 ", 1)
            login.check_page(personpoints_page)
            login.close_page(personpoints_page)

        with allure.step("- 检查积分"):
            point_page = home_page.home_newpage_match(login_page, "积分", 1)
            login.check_page(point_page)
            login.close_page(point_page)

        with allure.step("- 业绩排名检查"):
            home_page.home_keyword_match(login_page, "业绩排名")
            login.check_page(login_page)
            login.close_popup(login_page, "Close")

        with allure.step("- 检查考勤"):
            home_page.get_text_by_index(login_page, agent_session.login_name)
            attendance_page = home_page.home_newpage(login_page, "考勤")
            login.check_page(attendance_page)
            login.close_page(attendance_page)

        with allure.step("- 检查公告"):
            home_page.home_locator(login_page, "header .el-popover__reference-wrapper:has-text('消息')")
            gonggao_page = home_page.home_newpage(login_page, "查看全部")
            login.check_page(gonggao_page)
            login.close_page(gonggao_page)

        with allure.step("- 检查新闻"):
            home_page.home_keyword_exact(login_page, "新闻")
            xinwen_page = home_page.home_newpage(login_page, "查看全部")
            login.check_page(xinwen_page)
            login.close_page(xinwen_page)

        with allure.step("- 添加行程"):
            home_page.add_work_schedule(login_page)
            login.check_page(xinwen_page)
            login.close_popup(login_page, "Close")

        # with allure.step("- 经纪人登出系统"):
        #     login.logout_agent(pro_employee.agentName, login_page)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("经纪人-首页左侧模块检查")
    def test_agent_home_left_module(self,
                                    agent_session) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3d
        :param agent_session:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            login_page = agent_session.page  # 直接使用已登录的 page
            login = agent_session.login
            home_page = agent_session.home_page
            home_page.home_keyword_exact(login_page, "首页")

        with allure.step("- 我的责任盘-责任户数-责任户数大于0-触发检查"):
            responsibilityloc = "//div[text()='责任户数']/following-sibling::div"
            roomcnt = home_page.home_locator_count(login_page, responsibilityloc)
            if roomcnt > 0:
                home_page.home_locator(login_page, responsibilityloc)
                login.check_page(login_page)

        with allure.step("- 我的责任-责任户数-责任户数大于0-触发检查-责任室号"):
            if roomcnt > 0:
                home_page.home_locator(login_page, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(login_page)
                login.close_popup(login_page, "close drawer")

        with allure.step("- 责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiloc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeicnt = home_page.home_locator_count(login_page, wanbeiloc)
            if wanbeicnt > 0:
                home_page.home_locator(login_page, wanbeiloc)
                login.check_page(login_page)
                login.close_popup(login_page, "close drawer")

        with allure.step("- 小区挂牌-市场挂牌"):
            markerlisting_page = home_page.home_newpage(login_page, "市场挂牌")
            login.check_page(markerlisting_page)
            login.close_page(markerlisting_page)

        with allure.step("- 小区挂牌-未标记"):
            weibiaoji_page = home_page.home_newpage(login_page, "未标记")
            login.check_page(weibiaoji_page)
            login.close_page(weibiaoji_page)

        with allure.step("- 小区挂牌-新上"):
            xinshang_page = home_page.home_newpage_match(login_page, "新上")
            login.check_page(xinshang_page)
            login.close_page(xinshang_page)

        with allure.step("- 成交分析-成交分析-买卖"):
            marketdealloc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketdealcnt = home_page.home_locator_count(login_page, marketdealloc)
            if marketdealcnt > 0:
                home_page.home_locator(login_page, marketdealloc)
                login.check_page(login_page)
                login.close_popup(login_page, "Close")

        with allure.step("- 3d2d交互检查-3d或2d"):
            # 这里不确定当前登录人是否有责任信息、3d信息，根据具体情况而定，存在数据则检查
            map3d2dloc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3d2dlocflag = home_page.is_element_visible(map3d2dloc)
            if map3d2dlocflag:
                home_page.home_locator(login_page, map3d2dloc)
                login.check_page(login_page)

        with allure.step("- 3d2d交互检查-热力地图"):
            if map3d2dlocflag:
                home_page.home_keyword_exact(login_page, "热力地图")
                login.wait_for_page_load(login_page, "load")
                login.check_page(login_page)

        with allure.step("- 3d2d交互检查-销控表"):
            if map3d2dlocflag:
                home_page.home_keyword_exact(login_page, "销控表")
                login.wait_for_page_load(login_page, "load")
                login.check_page(login_page)
                home_page.home_keyword_exact(login_page, "返回")

        with allure.step("- 3d2d交互检查-2d地图"):
            # 路径若存在，那么上面一定是3d，此块定位的是2d
            map2dloc = "//div[@class='card-border display-if']/div[1]/div[2]"
            map2dlocflag = home_page.is_element_visible(map2dloc)
            if map2dlocflag:
                home_page.home_locator(login_page, map2dloc)
                login.check_page(login_page)
                home_page.home_keyword_exact(login_page, "返回")

        # with allure.step("- 经纪人登出系统"):
        #     login.logout_agent(pro_employee.agentName, login_page)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-首页中间模块检查")
    def test_shop_home_middle_module(self,
                                     shop_session) -> None:
        """
        包含：白板、人资数据、商机、权益、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param shop_session:
        :return:
        """

        with allure.step("- 初始化页面对象"):
            login_page = shop_session.page  # 直接使用已登录的 page
            login = shop_session.login
            home_page = shop_session.home_page

        with allure.step("- 登录检查首次加载页面"):
            login.check_page(login_page)

        with allure.step("- 每日必管"):
            home_page.home_keyword_exact(login_page, "每日必管")
            login.check_page(login_page)

        with allure.step("- 组内行程"):
            home_page.shop_group_schedule(login_page)
            login.check_page(login_page)
            login.close_popup(login_page, "close drawer")

        with allure.step("- 白板-日"):
            home_page.home_keyword_exact(login_page, "白板")
            login.check_page(login_page)

        with allure.step("- 白板-自定义"):
            home_page.write_board_new(login_page, "自定义")
            login.check_page(login_page)

        with allure.step("- 白板-月"):
            home_page.write_board_new(login_page, "月")
            login.check_page(login_page)

        with allure.step("- 白板-周（贴灯）"):
            home_page.write_board_new(login_page, "周(贴灯)")
            login.check_page(login_page)

        with allure.step("- 白板-周"):
            home_page.write_board_new(login_page, "周")
            login.check_page(login_page)

        with allure.step("- 检查人资数据"):
            home_page.home_keyword_exact(login_page, "人资数据")
            login.check_page(login_page)

        with allure.step("- 检查商机"):
            home_page.home_keyword_match(login_page, "商机")
            login.check_page(login_page)

        with allure.step("- 检查权益"):
            home_page.home_keyword_exact(login_page, "权益")
            login.check_page(login_page)

        with allure.step("- 新媒体"):
            home_page.shop_new_video(login_page)
            login.check_page(login_page)

        with allure.step("- 团队数据"):
            home_page.home_keyword_exact(login_page, "团队数据")
            login.check_page(login_page)

        with allure.step("- 团队数据-人员盘点"):
            has_emploc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
            has_empflag = home_page.is_element_visible(has_emploc)
            if has_empflag:
                pandian_page = home_page.home_newpage_locator(login_page, has_emploc)
                login.check_page(pandian_page)
                login.close_page(pandian_page)

        with allure.step("- 检查团队战报-更多"):
            home_page.home_keyword_exact(login_page, "每日必做")
            zhanbao_page = home_page.home_newpage(login_page, "更多")
            login.check_page(zhanbao_page)
            login.close_page(zhanbao_page)

        with allure.step("- 检查必看好房"):
            home_page.home_keyword_match(login_page, "必看好房入")
            login.check_page(login_page)

        with allure.step("- 检查首页个人档案"):
            person_page = home_page.home_newpage(login_page, "查看档案")
            login.check_page(person_page)
            login.close_page(person_page)

        with allure.step("- 业绩排名检查"):
            home_page.home_keyword_match(login_page, "业绩排名")
            login.check_page(login_page)
            login.close_popup(login_page, "Close")

        with allure.step("- 检查考勤"):
            home_page.get_text_by_index(login_page, shop_session.login_name)
            attendance_page = home_page.home_newpage(login_page, "考勤")
            login.check_page(attendance_page)
            login.close_page(attendance_page)

        with allure.step("- 检查公告"):
            home_page.home_locator(login_page, "header .el-popover__reference-wrapper:has-text('消息')")
            gonggao_page = home_page.home_newpage(login_page, "查看全部")
            login.check_page(gonggao_page)
            login.close_page(gonggao_page)

        with allure.step("- 检查新闻"):
            home_page.home_keyword_exact(login_page, "新闻")
            xinwen_page = home_page.home_newpage(login_page, "查看全部")
            login.check_page(xinwen_page)
            login.close_page(xinwen_page)

        # with allure.step("- 店长退出登录"):
        #     login.logout_agent(pro_employee.shopName, login_page)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("店长-首页左侧模块检查")
    def test_shop_home_left_module(self,
                                   shop_session) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3d
        :param shop_session:
        :return:
        """

        with allure.step("- 初始化页面对象"):
            login_page = shop_session.page  # 直接使用已登录的 page
            login = shop_session.login
            home_page = shop_session.home_page

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查"):
            responsibilityloc = "//div[text()='总户数']/following-sibling::div"
            roomcnt = home_page.home_locator_count(login_page, responsibilityloc)
            if roomcnt > 0:
                home_page.home_locator(login_page, responsibilityloc)
                login.check_page(login_page)

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查-责任室号"):
            if roomcnt > 0:
                home_page.home_locator(login_page, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(login_page)
                login.close_popup(login_page, "close drawer")

        with allure.step("- 责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiloc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeicnt = home_page.home_locator_count(login_page, wanbeiloc)
            if wanbeicnt > 0:
                home_page.home_locator(login_page, wanbeiloc)
                login.check_page(login_page)
                login.close_popup(login_page, "close drawer")

        with allure.step("- 小区挂牌-市场挂牌"):
            markerlisting_page = home_page.home_newpage(login_page, "市场挂牌")
            login.check_page(markerlisting_page)
            login.close_page(markerlisting_page)

        with allure.step("- 小区挂牌-未标记"):
            weibiaoji_page = home_page.home_newpage(login_page, "未标记")
            login.check_page(weibiaoji_page)
            login.close_page(weibiaoji_page)

        with allure.step("- 小区挂牌-新上"):
            xinshang_page = home_page.home_newpage_match(login_page, "新上")
            login.check_page(xinshang_page)
            login.close_page(xinshang_page)

        with allure.step("- 成交分析-成交分析-买卖"):
            marketdealloc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketdealcnt = home_page.home_locator_count(login_page, marketdealloc)
            if marketdealcnt > 0:
                home_page.home_locator(login_page, marketdealloc)
                login.check_page(login_page)
                login.close_popup(login_page, "Close")

        with allure.step("- 3d2d交互检查-3d或2d"):
            # 这里不确定当前登录人是否有责任信息、3d信息，根据具体情况而定，存在数据则检查
            map3d2dloc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3d2dlocflag = home_page.is_element_visible(map3d2dloc)
            if map3d2dlocflag:
                home_page.home_locator(login_page, map3d2dloc)
                login.check_page(login_page)

        with allure.step("- 3d2d交互检查-责任人分配"):
            if map3d2dlocflag:
                responsibility_page = home_page.home_newpage(login_page, "责任人分配")
                login.check_page(responsibility_page)
                login.close_page(responsibility_page)

        with allure.step("- 3d2d交互检查-2d"):
            # 存在2d则检查
            map2dloc = "text=2D"
            map2dlocflag = home_page.is_element_visible(map2dloc)
            if map2dlocflag:
                home_page.home_keyword_exact(login_page, "2d")
                login.check_page(login_page)

        with allure.step("- 3d2d交互检查-热力地图"):
            if map3d2dlocflag:
                home_page.home_keyword_exact(login_page, "热力地图")
                login.wait_for_page_load(login_page, "load")
                login.check_page(login_page)

        with allure.step("- 3d2d交互检查-销控表"):
            if map3d2dlocflag:
                home_page.home_keyword_exact(login_page, "销控表")
                login.wait_for_page_load(login_page, "load")
                login.check_page(login_page)
                home_page.home_keyword_exact(login_page, "返回")

        # with allure.step("- 店长退出登录"):
        #     login.logout_agent(pro_employee.shopName, login_page)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页中间模块检查")
    def test_zj_home_middle_module(self,
                                   zj_session) -> None:
        """
        包含：白板、人资数据、消息、业绩排名、考勤、行程、团队数据、盘点、团队战报、聚焦好房、必看好房
        :param zj_session:
        :return:
        """

        with allure.step("- 初始化页面对象"):
            login_page = zj_session.page  # 直接使用已登录的 page
            login = zj_session.login
            home_page = zj_session.home_page

        with allure.step("- 登录检查首次加载页面"):
            login.check_page(login_page)

        with allure.step("- 每日必管"):
            home_page.home_keyword_exact(login_page, "每日必管")
            login.check_page(login_page)

        with allure.step("- 检查行程"):
            home_page.home_keyword_exact(login_page, "检查行程")
            login.check_page(login_page)

        with allure.step("- 检查行程-选择行程中的第一个店组"):
            existDept = home_page.mannager_select_dept(login_page)
            if existDept:
                login.check_page(login_page)
            login.close_popup(login_page, "close drawer")

        with allure.step("- 白板-日"):
            home_page.home_keyword_exact(login_page, "白板")
            login.check_page(login_page)

        with allure.step("- 白板-自定义"):
            home_page.write_board_manager_new(login_page, "自定义")
            login.check_page(login_page)

        with allure.step("- 白板-月"):
            home_page.write_board_manager_new(login_page, "月")
            login.check_page(login_page)

        with allure.step("- 白板-周"):
            home_page.write_board_manager_match_new(login_page, "周")
            login.check_page(login_page)

        # with allure.step("- 总监-店组下钻"):
        #     home_page.home_group_board(login_page)
        #     login.check_page(login_page)

        with allure.step("- 检查人资数据"):
            home_page.home_keyword_exact(login_page, "人资数据")
            login.check_page(login_page)

        with allure.step("- 新媒体"):
            home_page.get_text_by_index(login_page, '新媒体')
            login.check_page(login_page)

        with allure.step("- 团队数据"):
            home_page.home_keyword_exact(login_page, "团队数据")
            login.check_page(login_page)

        with allure.step("- 团队数据-人员盘点"):
            existDept = home_page.mannager_select_dept(login_page)
            if existDept:
                has_emploc = "(//tbody/tr[1]/td[last()]/div/span[text()='盘点'])[last()]"
                has_empflag = home_page.is_element_visible(has_emploc)
                if has_empflag:
                    pandian_page = home_page.home_newpage_locator(login_page, has_emploc)
                    login.check_page(pandian_page)
                    login.close_page(pandian_page)

        with allure.step("- 检查团队战报-更多"):
            home_page.home_keyword_exact(login_page, "每日必做")
            zhanBao_page = home_page.home_newpage(login_page, "更多")
            login.check_page(zhanBao_page)
            login.close_page(zhanBao_page)

        with allure.step("- 检查必看好房"):
            home_page.home_keyword_match(login_page, "必看好房入")
            login.check_page(login_page)

        with allure.step("- 检查首页个人档案"):
            person_page = home_page.home_newpage(login_page, "查看档案")
            login.check_page(person_page)
            login.close_page(person_page)

        with allure.step("- 业绩排名检查"):
            home_page.home_keyword_match(login_page, "业绩排名")
            login.check_page(login_page)
            login.close_popup(login_page, "Close")

        with allure.step("- 检查考勤"):
            home_page.get_personal_information(login_page, zj_session.login_name)
            attendance_page = home_page.home_newpage(login_page, "考勤")
            login.check_page(attendance_page)
            login.close_page(attendance_page)

        with allure.step("- 检查公告"):
            home_page.select_by_role(login_page, "button", "消息")
            gonggao_page = home_page.home_newpage(login_page, "查看全部")
            login.check_page(gonggao_page)
            login.close_page(gonggao_page)

        with allure.step("- 检查新闻"):
            home_page.home_keyword_exact(login_page, "新闻")
            xinwen_page = home_page.home_newpage(login_page, "查看全部")
            login.check_page(xinwen_page)
            login.close_page(xinwen_page)
        #
        # with allure.step("- 总监登出系统"):
        #     login.logout_manager(pro_employee.zjName, login_page)

    @pytest.mark.P0
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("总监-首页左侧模块检查")
    def test_zj_home_left_module(self,
                                 zj_session) -> None:
        """
        包含：我的责任盘、资源漏斗、小区挂牌、成交分析、3d
        :param zj_session:
        :return:
        """
        with allure.step("- 初始化页面对象"):
            login_page = zj_session.page  # 直接使用已登录的 page
            login = zj_session.login
            home_page = zj_session.home_page

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查"):
            responsibilityloc = "//div[text()='总户数']/following-sibling::div"
            roomcnt = home_page.home_locator_count(login_page, responsibilityloc)
            if roomcnt > 0:
                home_page.home_locator(login_page, responsibilityloc)
                login.check_page(login_page)

        with allure.step("- 我的责任盘-总户数-总户数大于0-触发检查-责任室号"):
            if roomcnt > 0:
                login.debug_pause()
                home_page.home_locator(login_page, "//tbody/tr[1]/td[3]/div/span")
                login.check_page(login_page)

        with allure.step("- 我的责任盘-总户数-总户数大于0-筛选架构"):
            existDept = home_page.mannager_select_dept(login_page)
            if existDept:
                login.check_page(login_page)
                login.close_popup(login_page, "close drawer")

        with allure.step("- 责任盘资源漏斗-完备-完备数大于0-触发检查"):
            wanbeiloc = "//div/span[text()='完备']/parent::div/following-sibling::div"
            wanbeicnt = home_page.home_locator_count(login_page, wanbeiloc)
            if wanbeicnt > 0:
                home_page.home_locator(login_page, wanbeiloc)
                login.check_page(login_page)

        with allure.step("- 责任盘资源漏斗-未标记-未标记数大于0-筛选架构"):
            existDept = home_page.mannager_select_dept(login_page)
            if existDept:
                login.check_page(login_page)
                login.close_popup(login_page, "close drawer")

        with allure.step("- 小区挂牌-市场挂牌"):
            markerlisting_page = home_page.home_newpage(login_page, "市场挂牌")
            login.check_page(markerlisting_page)
            login.close_page(markerlisting_page)

        with allure.step("- 小区挂牌-未标记"):
            weibiaoji_page = home_page.home_newpage(login_page, "未标记")
            login.check_page(weibiaoji_page)
            login.close_page(weibiaoji_page)

        with allure.step("- 小区挂牌-新上"):
            xinShang_page = home_page.home_newpage_match(login_page, "新上")
            login.check_page(xinShang_page)
            login.close_page(xinShang_page)

        with allure.step("- 成交分析-成交分析-买卖"):
            marketdealloc = "//div/span[text()='市场成交']/parent::div/following-sibling::div"
            marketdealcnt = home_page.home_locator_count(login_page, marketdealloc)
            if marketdealcnt > 0:
                home_page.home_locator(login_page, marketdealloc)
                login.check_page(login_page)
                login.close_popup(login_page, "Close")

        with allure.step("- 3d2d交互检查-3d或2d"):
            # 这里不确定当前登录人是否有责任信息、3d信息，根据具体情况而定，存在数据则检查
            map3d2dloc = "//div[@class='card-border display-if']/div[1]/div[1]"
            map3d2dlocflag = home_page.is_element_visible(map3d2dloc)
            if map3d2dlocflag:
                home_page.home_locator(login_page, map3d2dloc)
                login.check_page(login_page)

        with allure.step("- 3d2d 交互检查 -2d"):
            # 存在 2d 则检查
            map2dloc = "text=2D"
            map3dloc = "text=3D"
            # 只在 map3d2dlocflag 为 True 时检查 2D 和 3D 按钮，避免在没有 3D/2D 模块时超时
            if map3d2dlocflag:
                map2dlocflag = home_page.is_element_visible(map2dloc)
                map3dlocflag = home_page.is_element_visible(map3dloc)
                
                if map2dlocflag and not map3dlocflag:
                    home_page.home_keyword_exact(login_page, "2D")
                    login.check_page(login_page)

        with allure.step("- 3d2d交互检查-热力地图"):
            if map3d2dlocflag:
                home_page.home_keyword_exact(login_page, "热力地图")
                login.wait_for_page_load(login_page, "load")
                login.check_page(login_page)

        with allure.step("- 3d2d交互检查-销控表"):
            if map3d2dlocflag:
                home_page.home_keyword_exact(login_page, "销控表")
                login.wait_for_page_load(login_page, "load")
                login.check_page(login_page)
                home_page.home_keyword_exact(login_page, "返回")

        # with allure.step("- 总监退出登录"):
        #     login.logout_manager(pro_employee.zjName, login_page)
