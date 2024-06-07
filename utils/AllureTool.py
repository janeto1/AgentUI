# -*- coding: utf-8 -*-
# @Time : 2024/5/13 22:15
# @Author : ruanyf1
import json

import allure


class AllureTool:

    @staticmethod
    def step_desc(step):
        """
        用例步骤描述
        :param step:
        :return:
        """
        with allure.step(step):
            pass

    @staticmethod
    def allure_attch(step, value):
        """
        allure报告步骤增加数据展示
        :param step:步骤描述
        :param value:数据内容
        :return:
        """
        with allure.step(step):
            allure.attach(
                body=json.dumps(value, ensure_ascii=False, indent=4),
                name=step,
                attachment_type=allure.attachment_type.JSON
            )
