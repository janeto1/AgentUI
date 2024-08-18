import datetime
import os
from setting import APP_TITLE, REPORT_PATH
import pytest
from pathlib import Path


def main():
    # 获取当前日期和时间
    now = datetime.datetime.now()
    date_time_str = now.strftime("%Y-%m-%d_%H-%M-%S")

    # 创建一个新的目录用于存放 Allure 结果
    # results_dir = os.path.join("report", f"allure-results_{date_time_str}")
    results_dir = Path(f"{REPORT_PATH}/{APP_TITLE}-allure-results_{date_time_str}")
    os.makedirs(results_dir, exist_ok=True)

    # 定义要执行的测试目录列表
    test_dirs = [
        # 'property/testcase/TestSalePublish.py',
        # 'property/testcase/TestSaleCommonEntrust.py',
        # 'property/testcase/TestSaleVipEntrust.py',
        'login/testcase/test_login.py'
    ]

    # 将测试目录作为命令行参数传递给 pytest.main
    pytest.main(args=['-v', '--alluredir', results_dir] + test_dirs)


if __name__ == '__main__':
    main()
