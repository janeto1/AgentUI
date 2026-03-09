# -*- coding: utf-8 -*-
import datetime
import logging
import os
from pathlib import Path
import sys
import pytest
import setting

logger = logging.getLogger(__name__)


def main(level=None, timestamp=None, **kwargs):
    """
    入口函数：
      timestamp: 构建时间戳（Jenkins传入）
      level: 执行的测试等级（P0 / P1 / P2 / smoke / regression）
    """

    # 指定要运行的文件（可手动维护）
    target_files = [
        # 只运行这两个文件中的用例（路径相对于项目根目录）
        "login\\testcase\\TestAgentHomePageP0.py",
        "customer\\testcase\\TestCustomerCheckP0.py",
        "property\\testcase\\TestPropertyCheckP0.py",
        "property\\testcase\\TestEstateManagerP0.py",
        "login\\testcase\\TestHomePageP0.py",
        "trade\\testcase\\TestTradeCheckP0.py"
        # "flow\\testcase\\TestFlowCenterCheckP0.py"
    ]

    # 当前工程根目录（pytest.ini 所在目录）
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

    # 生成时间戳
    if timestamp:
        date_time_str = timestamp
    else:
        date_time_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # 创建 Allure 结果与报告目录
    results_dir = Path(f"{setting.REPORT_PATH}/{setting.APP_TITLE}-allure-results_{date_time_str}")
    report_dir = Path(f"{setting.REPORT_PATH}/{setting.APP_TITLE}-allure-report_{date_time_str}")
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)

    # === 1. 确定测试收集路径 ===
    if target_files:
        test_paths = [os.path.join(ROOT_DIR, f) for f in target_files]
        scope_desc = f"指定文件：{target_files}"
    else:
        test_paths = [ROOT_DIR]
        scope_desc = "全项目"
    logger.info(f"将要执行的文件路径:{test_paths}")

    # === 2. 构建 pytest 参数 ===
    pytest_args = [
        *test_paths,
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

    # === 3. 统一日志输出 ===
    if level:
        logger.info(f"执行 {scope_desc} 中标记为 '{level}' 的用例")
    else:
        logger.info(f"执行 {scope_desc} 中的所有用例")

    # === 4. 执行 ===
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
    # 新顺序：RUN_ENV -> RUN_TYPE -> LEVEL -> TIMESTAMP
    # sys.argv[1] = RUN_ENV
    # sys.argv[2] = RUN_TYPE
    # sys.argv[2] = LEVEL
    # sys.argv[3] = TIMESTAMP (可为空 "")
    # 事例：python main.py prod 0 P4

    if len(sys.argv) < 3:
        print("Usage: python main.py <run_env> <run_type> <level> <timestamp>")
        sys.exit(1)

    # 解析 RUN_ENV
    # run_env_arg = "prod"
    try:
        run_env_arg = sys.argv[1]
    except (ValueError, IndexError):
        print("[Error] RUN_ENV must be (prod or uat or debug)")
        run_env_arg = "uat"

    # 解析 RUN_TYPE
    # run_type_arg = 1
    try:
        run_type_arg = int(sys.argv[2])
    except (ValueError, IndexError):
        print("[Error] RUN_TYPE must be an integer (0 or 1)")
        run_type_arg = 0

    # 解析 LEVEL
    # level_arg = 'P4'
    level_arg = sys.argv[3] if len(sys.argv) > 3 else 'P0'

    # 解析 TIMESTAMP
    timestamp_arg = sys.argv[4] if len(sys.argv) > 4 else None

    # 设置到全局配置
    setting.init(config_name=run_env_arg, run_type=run_type_arg)

    # 调用主函数
    print(f"[Main] CONFIG_NAME={run_env_arg}, RUN_TYPE={run_type_arg}, LEVEL={level_arg}, TIMESTAMP={timestamp_arg}")
    main(level=level_arg, timestamp=timestamp_arg)
