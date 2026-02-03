# -*- coding: utf-8 -*-
# @Time : 2025/11/3
# @Author : ruanyf1

import json
import os


def load_config(config_name="uat"):
    """
    加载外部配置文件
    :param config_name: prod / uat / debug
    """
    # 生产路径
    config_path = f"C:\\autoTesting\\config\\settings_{config_name}.json"

    # 测试路径
    # config_path = f"D:\code\AgentUI\config\settings_{config_name}.json"

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"配置文件未找到: {config_path}")

    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


# 使用示例
if __name__ == "__main__":
    config = load_config("prod")
    print(config["C_AGENT"]["ACCT"])
