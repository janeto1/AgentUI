# -*- coding: utf-8 -*-
import datetime
import logging
import os
import json
import glob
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

    # 当前工程根目录（pytest.ini 所在目录）
    ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

    # 生成时间戳
    if timestamp:
        date_time_str = timestamp
    else:
        date_time_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # 创建 Allure 结果与报告目录
    # 若 Jenkins 注入了 ALLURE_RESULTS（含时间戳的完整目录），优先使用，保证与 pipeline 复制/读取路径一致
    jenkins_results = os.environ.get("ALLURE_RESULTS")
    if jenkins_results:
        results_dir = Path(jenkins_results)
    else:
        results_dir = Path(f"{setting.REPORT_PATH}/{setting.APP_TITLE}-allure-results_{date_time_str}")
    report_dir = Path(f"{setting.REPORT_PATH}/{setting.APP_TITLE}-allure-report_{date_time_str}")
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

    # 统计用例状态并写出 summary.json（供 Jenkins 企微通知读取）
    summary = collect_summary(results_dir, level)
    logger.info(f"执行统计: {summary}")

    sys.exit(exit_code)


def collect_summary(results_dir: Path, level) -> dict:
    """
    读取 allure-results 下的用例 result 文件，统计各状态数量，写出 summary.json
    allure result 文件名形如 <uuid>-result.json（容器文件为 -container.json，需排除）
    :param results_dir: allure 结果目录
    :param level: 本次执行的测试等级（P0/P1/...），用于标识
    :return: summary 字典
    """
    status_counter = {"passed": 0, "failed": 0, "broken": 0, "skipped": 0, "unknown": 0}
    for f in glob.glob(str(results_dir / "*-result.json")):
        try:
            with open(f, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            st = data.get("status", "unknown")
            status_counter[st] = status_counter.get(st, 0) + 1
        except Exception:
            status_counter["unknown"] += 1

    total = sum(status_counter.values())
    # 模板口径：failed+broken 视为"失败"；passed 视为"成功"；warning 暂固定 0
    summary = {
        "level": level or "ALL",
        "total": total,
        "passed": status_counter["passed"],
        "failed": status_counter["failed"] + status_counter["broken"],
        "warned": 0,
        "skipped": status_counter["skipped"],
        "status_detail": status_counter,
    }
    try:
        with open(results_dir / "summary.json", "w", encoding="utf-8") as fh:
            json.dump(summary, fh, ensure_ascii=False, indent=2)
    except Exception as e:
        logger.warning(f"写出 summary.json 失败（不影响用例执行）: {e}")
    return summary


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
    try:
        run_env_arg = sys.argv[1]
    except (ValueError, IndexError):
        print("[Error] RUN_ENV must be (prod or uat or debug)")
        run_env_arg = "uat"

    # 解析 RUN_TYPE
    try:
        run_type_arg = int(sys.argv[2])
    except (ValueError, IndexError):
        print("[Error] RUN_TYPE must be an integer (0 or 1)")
        run_type_arg = 0

    # 解析 LEVEL
    level_arg = sys.argv[3] if len(sys.argv) > 3 else 'P0'

    # 解析 TIMESTAMP
    timestamp_arg = sys.argv[4] if len(sys.argv) > 4 else None

    # 设置到全局配置
    setting.init(config_name=run_env_arg, run_type=run_type_arg)

    # 调用主函数
    print(f"[Main] CONFIG_NAME={run_env_arg}, RUN_TYPE={run_type_arg}, LEVEL={level_arg}, TIMESTAMP={timestamp_arg}")
    main(level=level_arg, timestamp=timestamp_arg)
