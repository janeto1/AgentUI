# -*- coding: utf-8 -*-
# @Time : 2024/4/18 15:38
# @Author : ruanyf1
import logging.handlers
import os
from datetime import datetime
from pathlib import Path
import logging
import logging.handlers
import zipfile
from setting import LOG_PATH, APP_TITLE
from pathlib import Path
"""
日志配置
"""


class LoggingDriver:
    def __init__(self, log_level=logging.INFO, max_bytes=5 * 1024 * 1024):  # 5MB
        self.log_level = log_level
        self.max_bytes = max_bytes
        self.logger = None

        # 确定项目的根目录
        # self.project_root = Path(__file__).resolve().parents[1]
        # self.log_dir = self.project_root / "log"
        self.log_dir = Path(LOG_PATH)

    def setup_logging(self):
        # 确保日志目录存在
        self.log_dir.mkdir(parents=True, exist_ok=True)

        # 创建日志文件名，包含时间戳
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        log_file = self.log_dir / f"{APP_TITLE}-{timestamp}.log"
        # log_file = self.log_dir / f"AgentUI.log"

        # 配置RotatingFileHandler
        file_handler = logging.handlers.RotatingFileHandler(
            str(log_file), maxBytes=self.max_bytes, backupCount=1
        )
        file_handler.setLevel(self.log_level)
        file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

        # 添加文件处理器的滚动事件处理
        def on_rotate(source, dest):
            # 压缩旧文件
            zip_filename = f"{os.path.splitext(dest)[0]}.zip"
            with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
                zipf.write(str(source), os.path.basename(str(source)))
                # 删除原始旧文件
            source.unlink()

        file_handler.doRollover = lambda: file_handler.doRollover(on_rotate)

        # 配置root logger
        logging.basicConfig(level=self.log_level, handlers=[file_handler])
        self.logger = logging.getLogger(__name__)

    def get_logger(self):
        if self.logger is None:
            self.setup_logging()
        return self.logger


if __name__ == "__main__":
    log_driver = LoggingDriver(log_level=logging.DEBUG)
    logger = log_driver.get_logger()
    logger.debug("This is a debug message.")
