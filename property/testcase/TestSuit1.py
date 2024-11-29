# -*- coding: utf-8 -*-
# @Time : 2024/8/11 17:20
# @Author : ruanyf1
# 其他测试模块中的测试用例
def test_some_feature(property_efftive_no):
    # 直接使用 house_id fixture
    print(property_efftive_no)
    assert property_efftive_no != "1"
    # 执行依赖房源编号的测试逻辑
    # ...
