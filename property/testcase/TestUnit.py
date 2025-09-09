import allure
import pytest

from setting import *
from utils.BaseTool import file_path

"""
上架二手房源+挂牌委托
"""
image_path = file_path('property', 'data', 'upload.png')


@allure.feature("测试")
class TestUnit:

    @pytest.mark.run(order=1)
    def test_check_common_entrust(self, login) -> None:
        """
        检查列表、详情、权益人、委托记录标签展示是否正确
        :param login: 登录对象
        :param proSearch: 房源查询对象
        :param proDetail: 房源详情对象
        :param property_efftive_no: 房源编号
        :return:
        """
        testPage = login.agent_login('ruanyf1', P_AGENT_PWD, HOME_ENV_URL)
        with testPage.expect_popup() as page_info:
            testPage.get_by_text("经纪人空间").click()
        page1 = page_info.value
        print(page1.url)
        login.check_page(page1)

        page1.get_by_text("跳过").click()
        login.logout_agent("阮燕飞", page1)
