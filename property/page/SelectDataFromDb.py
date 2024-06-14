# -*- coding: utf-8 -*-
# @Time : 2024/6/13 17:19
# @Author : ruanyf1
from utils.ReadMysql import ReadMysql
from utils.LoggerDecorator import UIlogging

"""
数据库查询
"""


class MysqlDB:
    def __init__(self):
        self.conn = ReadMysql(user="tw_user", pwd="test@taiwu.com", host="10.55.12.244", database="tw_system",
                              port="3306")

    @UIlogging
    def select_sms_code(self, ownerId: int):
        sql = f"""
        select regexp_substr(decrypt(msg_content),'[0-9]{{6}}') smscode
        from twoutnet.property_owner t
        join tw_system.message_send_log s on t.phoneNumber =s.receiver 
        where t.id= {ownerId} and s.source_module='agent'
        order by s.id desc limit 1;
       """
        data = self.conn.query_data(sql)
        if len(data) == 1:
            return data[0]['smscode']
        else:
            raise ValueError(f'ownerId: {ownerId} 验证码查询失败！！！')


if __name__ == '__main__':
    test = MysqlDB()
    print(test.select_sms_code('1783662'))
