# -*- coding: utf-8 -*-
# @Time : 2024/4/18 14:53
# @Author : ruanyf1
import os
from datetime import datetime
from setting import DATA_PATH


def ifnull(data, type):
    """
    将字段类型为str的None，返回空字符串
    :param data:
    :param type:
    :return:
    """
    if (data is None or len(data) <= 0) and type == 'str':
        return ''
    else:
        return data


class DataHandler:
    """
    数据处理类，用于记录房源、客源和流程编号
    """

    @staticmethod
    def write_data_to_file(data_type: str, data_id: str, extra_info: str = "") -> None:
        """
        将数据写入文件，按日期分文件，当日数据追加写入

        :param data_type: 数据类型 (property-房源, customer-客源, flow-流程)
        :param data_id: 数据编号
        :param extra_info: 额外信息
        :return: None
        """
        # 创建日志目录（如果不存在）
        if not os.path.exists(DATA_PATH):
            os.makedirs(DATA_PATH)

        # 生成文件名（按日期）
        current_date = datetime.now().strftime("%Y-%m-%d")
        file_name = f"冒烟数据_{current_date}.log"
        file_path = os.path.join(DATA_PATH, file_name)

        # 获取当前时间
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 准备写入的内容
        log_content = f"[{current_time}] {data_type.upper()}: {data_id}"
        if extra_info:
            log_content += f" | {extra_info}"
        log_content += "\n"

        # 追加写入文件
        try:
            with open(file_path, "a", encoding="utf-8") as f:
                f.write(log_content)
        except Exception as e:
            print(f"写入文件失败: {e}")

    @staticmethod
    def generate_cleanup_scripts(source_path: str = None, target_path: str = None) -> str:
        """
        生成当日的清理脚本
        :param source_path: 原始冒烟清理日志
        :param target_path: 清理脚本生成目录
        :return:
        """

        current_date = datetime.now().strftime("%Y-%m-%d")
        current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 生成清理脚本文件名
        script_file_name = f"cleanup_{current_date}.sql"
        script_file_path = os.path.join(target_path, script_file_name)

        # 收集各类数据
        property_ids = []
        customer_ids = []
        flow_ids = []
        trade_ids = []

        # 读取各类数据文件
        # file_name = f"{data_type}_{target_date}.log"
        file_path = source_path

        if os.path.exists(file_path):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    for line in f:
                        if line.strip():
                            # 解析日志行
                            # 格式: [2025-09-02 10:20:56] PROPERTY: TWS2025090200003 | 二手房上架
                            parts = line.strip().split()
                            if len(parts) >= 4:
                                data_type_in_log = parts[2].rstrip(':')  # PROPERTY/CUSTOMER/MAININFOID
                                data_id = parts[3]  # 实际的ID

                                if data_type_in_log == "PROPERTY":
                                    property_ids.append(data_id)
                                elif data_type_in_log == "CUSTOMER":
                                    customer_ids.append(data_id)
                                elif data_type_in_log == "MAININFOID":
                                    flow_ids.append(data_id)
                                elif data_type_in_log == "TRADENO":
                                    trade_ids.append(data_id)
            except Exception as e:
                print(f"读取文件 {file_path} 失败: {e}")

        # 生成清理脚本
        scripts = []

        # 生成房源清理脚本
        if property_ids:
            property_ids_str = ",".join(property_ids)
            scripts.append(
                f"call `tw_estate`.`remove_property_effective`('{property_ids_str}','{current_date} 22:00:00');")

        # 生成客源清理脚本
        if customer_ids:
            customer_ids_str = ",".join(customer_ids)
            scripts.append(f"call `tw_estate`.`remove_customer`('{customer_ids_str}');")

        # 生成流程清理脚本（每个流程单独一行）
        for flow_id in flow_ids:
            scripts.append(f"call `tw_estate`.`remove_work_flow`('{flow_id}');")

        # 生成交易清理脚本
        for trade_id in trade_ids:
            scripts.append(f"call `tw_trade`.`clear_test_data`('{trade_id}');")

        # 将脚本写入文件
        if scripts:
            try:
                with open(script_file_path, "w", encoding="utf-8") as f:
                    f.write("-- 数据清理脚本\n")
                    f.write(f"-- 生成日期: {current_datetime}\n")
                    f.write(f"-- 目标日期: {script_file_path}\n\n")
                    for script in scripts:
                        f.write(script + "\n")
                print(f"清理脚本已生成: {script_file_path}")
            except Exception as e:
                print(f"写入清理脚本文件失败: {e}")
        else:
            print(f"指定日期 {source_path} 没有找到相关数据")
        return "\n".join(scripts) if scripts else "没有找到相关数据"


if __name__ == '__main__':
    DataHandler.generate_cleanup_scripts(r'D:\code\AgentUI\report\冒烟数据_2025-11-28.log', r'D:\code\AgentUI\report')
