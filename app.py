# -*- coding: utf-8 -*-
# @Time : 2024/4/23 18:04
# @Author : ruanyf1
from flask import Flask

"""
启动主进程（docker守护进程）
"""
app = Flask(__name__)


@app.route('/app')
def hello_world():
    return 'Run UI Testing!'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
