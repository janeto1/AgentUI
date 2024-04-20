# -*- coding: utf-8 -*-
# @Time : 2024/4/20 17:59
# @Author : ruanyf1
"""
发送消息通知
"""
import requests

from utils.LoggerDecorator import UIlogging


@UIlogging
def send_wechat_msg(webhook_url, message, allure_report_url):
    """
    发送消息到企微
    :param webhook_url:
    :param message:
    :param allure_report_url:
    :return:
    """
    headers = {'Content-Type': 'application/json'}
    payload = {
        "msgtype": "markdown",
        "markdown": {
            "content": message + f"\n\n报告地址: {allure_report_url}"
        }
    }
    response = requests.post(url=webhook_url, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        print("Message sent successfully.")
    else:
        print("Failed to send message:", response.text)
