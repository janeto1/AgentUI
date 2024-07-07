# -*- coding: utf-8 -*-
# @Time : 2024/6/23 14:32
# @Author : ruanyf1
from property.page.model import Property, TodoTask, PropertyProfit, Label, LabelDetail, WarningVo


def parse_property_search(record: dict) -> Property:
    """
    初始化房源列表数据
    :param record:
    :return:
    """
    # 解析todoTaskList
    todo_task_list = [TodoTask(**task) for task in record.get('todoTaskList', [])]

    # 解析propertyProfit
    property_profit_list = [PropertyProfit(**profit) for profit in record.get('propertyProfit', [])]

    # 解析labelList
    label_list = [Label(
        name=label['name'],
        label=label['label'],
        done=label['done'],
        list=[LabelDetail(**detail) for detail in label.get('list', [])]
    ) for label in record.get('labelList', [])]

    # 解析warningVo
    warning_vo = WarningVo(**record.get('warningVo', {}))

    # 初始化Property对象
    return Property(
        todoTaskList=todo_task_list,
        propertyProfit=property_profit_list,
        labelList=label_list,
        warningVo=warning_vo,
        **{k: v for k, v in record.items() if k not in {'todoTaskList', 'propertyProfit', 'labelList', 'warningVo'}}
    )
