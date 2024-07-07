import pytest


def main():
    # 定义要执行的测试目录列表
    test_dirs = [
        'property/testcase/TestSaleCommonEntrust.py',
        'property/testcase/TestSaleVipEntrust.py'

    ]

    # 将测试目录作为命令行参数传递给 pytest.main
    pytest.main(args=['-v'] + test_dirs)


if __name__ == '__main__':
    main()
