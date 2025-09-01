# -*- coding: utf-8 -*-
# @Time : 2025/8/29
# @Author : ruanyf1
import allure
import pytest
from utils.YamlParse import YamlParse as yp
from login.page.model import AgentInfo
from setting import HOME_ENV_URL, C_AGENT_ACCT, C_AGENT_PWD, C_AGENT_NO
from utils.BaseTool import file_path
from property.testcase.PropertyUpshelf import PropertyUpShelf
from customer.testcase.AddCustomer import AddCustomer


@allure.feature("制作二手居间合同")
@pytest.mark.usefixtures("login",
                         "homePage",
                         "anyuan",
                         "customer",
                         "custSearch",
                         "td_property_no",
                         "td_customer_no")
@pytest.mark.parametrize("td_customer_no",
                         [{"phone": "13661495316"}], indirect=True)
@pytest.mark.parametrize("employees",
                         [{"empAcct": C_AGENT_ACCT, "empPwd": C_AGENT_PWD, "empNo": C_AGENT_NO}],
                         indirect=True)
class TestSaleTrade:

    @pytest.fixture(scope="class",
                    params=yp.read_yaml(file_path('trade', 'data', 'DataJuJian.yaml'), 'ershou'))
    def caseData(self, request):
        """
        加载yaml测试数据
        :param request:
        :return:
        """
        return request.param



    @allure.severity(allure.severity_level.BLOCKER)
    @allure.story("创建二手案源")
    @pytest.mark.run(order=1)
    def test_create_ershou_anyuan(self,
                                  login,
                                  homePage,
                                  anyuan,
                                  customer,
                                  custSearch,
                                  caseData,
                                  td_property_no,
                                  td_customer_no,
                                  employees: AgentInfo):
        with allure.step("1.创建房源"):
            agentLogin = login.agent_login(employees.agentAcct, employees.agentPwd, HOME_ENV_URL)
            custSearch.search_customer_byNo(td_customer_no)
            customerDetailPage = custSearch.choice_first_customer(agentLogin)
            anyuanPage = anyuan.create_anyuan(customerDetailPage)
            anyuan.edit_anyuan(anyuanPage, td_property_no)
