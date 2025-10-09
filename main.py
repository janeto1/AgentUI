import datetime
import logging
import os
import subprocess
import webbrowser

from setting import APP_TITLE, REPORT_PATH
import pytest
from pathlib import Path
import sys

logger = logging.getLogger(__name__)


def main(timestamp=None):
    # 获取当前日期和时间
    if timestamp:
        date_time_str = timestamp
    else:
        now = datetime.datetime.now()
        date_time_str = now.strftime("%Y-%m-%d_%H-%M-%S")

    # 创建一个新的目录用于存放 Allure 结果
    results_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-results_{date_time_str}")
    report_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-report_{date_time_str}")
    os.makedirs(results_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)

    # 定义要执行的测试目录列表
    test_dirs = [
        # P0用例
        # 'login/testcase/TestHomePageP0.py',
        # 'property/testcase/TestEstateManagerP0.py',
        # 'property/testcase/TestPropertyCheckP0.py',
        # 'customer/testcase/TestCustomerCheckP0.py',
        # 'flow/testcase/TestFlowCenterCheckP0.py',
        # 'trade/testcase/TestTradeCheckP0.py'

        'login/testcase/TestHomePageP0.py'
        # P1用例
        # 'property/testcase/TestSalePublish.py',
        # 'property/testcase/TestSaleCommonEntrust.py',
        # 'property/testcase/TestSaleVipEntrust.py',
        # 'property/testcase/TestRentCommonEntrust.py',
        # 'property/testcase/TestRentVipEntrust.py',
        # 'trade/testcase/TestSaleTrade.py'

        # 调试用例
        # 'property/testcase/TestUnit.py'
        # 'trade/testcase/TestUnit.py'
        # 'customer/testcase/TestUnit.py'
        # 'trade/testcase/TestSaleTrade.py'

    ]

    # 将测试目录作为命令行参数传递给 pytest.main
    # pytest.main(args=['-v', '--alluredir', results_dir] + test_dirs)
    all_passed = True
    for i, test_file in enumerate(test_dirs):
        logger.info(f"执行测试文件 {i + 1}/{len(test_dirs)}: {test_file}")
        args = ['-v', '--alluredir', results_dir, test_file]
        exit_code = pytest.main(args)

        if exit_code != 0:
            logger.info(f"测试文件 {test_file} 执行失败，退出码: {exit_code}")
            all_passed = False
            # break  # 如果需要在失败时停止执行

    logger.info(f"所有测试执行完成，结果保存在: {results_dir}")
    # if not all_passed:
    #     exit(1)  # 如果有任何测试失败，返回非零退出码


if __name__ == '__main__':
    timestamp_arg = sys.argv[1] if len(sys.argv) > 1 else None
    main(timestamp_arg)
