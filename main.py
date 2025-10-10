import datetime
import logging
import os
from pathlib import Path
import sys
import pytest
from setting import APP_TITLE, REPORT_PATH

logger = logging.getLogger(__name__)


def main(timestamp=None, level=None):
    """
    入口函数：
      timestamp: 构建时间戳（Jenkins传入）
      level: 执行的测试等级（P0 / P1 / P2 / smoke / regression）
    """

    # 1️⃣ 生成时间戳
    if timestamp:
        date_time_str = timestamp
    else:
        date_time_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # 2️⃣ 创建 Allure 结果与报告目录
    results_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-results_{date_time_str}")
    report_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-report_{date_time_str}")
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)

    # 3️⃣ 拼接 pytest 参数
    pytest_args = ['-v', '--alluredir', str(results_dir)]

    # 如果指定执行等级（P0 / P1 / smoke 等）
    if level:
        pytest_args += ['-m', level]
        logger.info(f"执行指定标记的用例：{level}")
    else:
        logger.info("未指定等级，将执行全部用例")

    # 4️⃣ 执行 pytest
    logger.info(f"开始执行测试，报告输出目录: {results_dir}")
    exit_code = pytest.main(pytest_args)

    # 5️⃣ 输出结果
    if exit_code == 0:
        logger.info("✅ 所有用例执行成功")
    else:
        logger.error(f"❌ 部分用例执行失败，退出码: {exit_code}")

    logger.info(f"测试执行完成，Allure 结果保存在: {results_dir}")
    sys.exit(exit_code)


if __name__ == '__main__':
    """
    支持命令行参数:
      python main.py [timestamp] [level]
    示例:
      python main.py 20251010_120000 P0
      python main.py 20251010_120000 P1
      python main.py
    """
    timestamp_arg = sys.argv[1] if len(sys.argv) > 1 else None
    level_arg = sys.argv[2] if len(sys.argv) > 2 else None
    main(timestamp_arg, level_arg)
