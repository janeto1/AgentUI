# -*- coding: utf-8 -*-
import datetime
import logging
import os
from pathlib import Path
import sys
import pytest

import setting
from setting import APP_TITLE, REPORT_PATH

logger = logging.getLogger(__name__)


def main(level=None, timestamp=None, **kwargs):
    """
    入口函数：
      timestamp: 构建时间戳（Jenkins传入）
      level: 执行的测试等级（P0 / P1 / P2 / smoke / regression）
    """

    # 当前工程根目录（pytest.ini 所在目录）
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

    # 生成时间戳
    if timestamp:
        date_time_str = timestamp
    else:
        date_time_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # 创建 Allure 结果与报告目录
    results_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-results_{date_time_str}")
    report_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-report_{date_time_str}")
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)

    # 拼接 pytest 参数
    pytest_args = [
        ROOT_DIR,  # 项目根目录开始收集用例
        "-v",
        "--alluredir", str(results_dir),
        "--capture=no",
    ]

    # 指定执行等级
    if level:
        pytest_args += ["-m", level]
        logger.info(f"执行指定标记的用例：{level}")
    else:
        logger.info("未指定等级，将执行全部用例")

    # 执行 pytest
    logger.info(f"开始执行测试，报告输出目录: {results_dir}")
    exit_code = pytest.main(pytest_args)

    # 输出结果
    if exit_code == 0:
        logger.info("所有用例执行成功")
    else:
        logger.error(f"部分用例执行失败，退出码: {exit_code}")

    logger.info(f"测试执行完成，Allure 结果保存在: {results_dir}")
    sys.exit(exit_code)


if __name__ == '__main__':
    """
    支持命令行参数:
      python main.py [level] [timestamp]
    示例:
      python main.py P0 20251010_120000 1
      python main.py P1 20251010_120000 1
      python main.py
    """
    level_arg = sys.argv[1] if len(sys.argv) > 1 else None
    timestamp_arg = sys.argv[2] if len(sys.argv) > 2 else None
    run_type_arg = int(sys.argv[3]) if len(sys.argv) > 3 else setting.RUN_TYPE
    setting.RUN_TYPE = run_type_arg
    logger.info(f"[INFO] RUN_TYPE set to {setting.RUN_TYPE}")
    main(level_arg, timestamp_arg)
