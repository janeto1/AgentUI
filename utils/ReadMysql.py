# -*- coding: utf-8 -*-
# @Time : 2024/6/13 17:15
# @Author : ruanyf1
# -*- coding: utf-8 -*-
'''
# @Author  ：yanfei
# @Date    ：2023/5/25 13:46
'''

import datetime
import decimal
from typing import Text, List

import pymysql
from utils.TimeTool import time_to_str


class ReadMysql():
    def __init__(self, user, pwd, host, database, port):
        try:
            self.user = user
            self.pwd = pwd
            self.host = host
            self.database = database
            self.port = port
            # autocommit=True 自动提交事务，预防重复查询，丢失数据
            self.conn = pymysql.connect(host=self.host,
                                        user=self.user,
                                        password=self.pwd,
                                        database=self.database,
                                        port=int(self.port),
                                        charset="utf8",
                                        autocommit=True)
            # 使用 cursor 方法获取操作游标，得到一个可以执行sql语句，并且操作结果为字典返回的游标
            self.cursor = self.conn.cursor(cursor=pymysql.cursors.DictCursor)
        except Exception as e:
            print('Mysql connection fail', e)
            raise  # 连接失败直接向上抛，让调用方处理

    def __del__(self):
        try:
            if hasattr(self, 'cursor') and self.cursor:
                self.cursor.close()
        except Exception:
            pass
        try:
            if hasattr(self, 'conn') and self.conn:
                self.conn.close()
        except Exception:
            pass

    def query(self, sql: str, state="all"):
        """
        query data
        :param sql:
        :param state:
        :return:
        """
        try:
            self.cursor.execute(sql)
            colname = self.cursor.description
            if state == "all":
                data = self.cursor.fetchall()
            else:
                data = self.cursor.fetchone()
            return colname, data
        except Exception as e:
            print("sql query fail: ", e)

    def execute(self, sql: Text):
        """
        insert update delete
        :param sql:
        :return:
        """
        try:
            re = self.cursor.execute(sql)
            self.conn.commit()
            return re
        except Exception as e:
            self.conn.rollback()
            print("sql execute fail :", e)

    def field_describe(self, table_name):
        """
        获取表字段类型
        :param table_name:
        :return:
        """
        result = {}
        self.execute(f'DESCRIBE {table_name}')
        for row in self.cursor.fetchall():
            result[row['Field']] = row['Type']
        return result

    def data_handler(self, query_data) -> dict:
        """
        返回单笔数据
        formart query data
        :param query_data:
        :return:
        """
        data = {}
        for key, value in query_data.items():
            if isinstance(value, decimal.Decimal):
                data[key] = float(value)
            elif isinstance(value, datetime.datetime):
                data[key] = time_to_str(value)
            else:
                data[key] = value
        return data

    def query_data(self, sql) -> List:
        """
        返回多笔数据
        :param query_data:
        :return:
        """
        re = []
        names, query_data = self.query(sql)
        for item in query_data:
            re.append(self.data_handler(item))
        return re

    def close_db(self):
        try:
            if hasattr(self, 'cursor') and self.cursor:
                self.cursor.close()
                self.cursor = None
        except Exception:
            pass
        try:
            if hasattr(self, 'conn') and self.conn:
                self.conn.close()
                self.conn = None
        except Exception:
            pass

    def count(self, sql):
        data, col = self.excute_sql(sql)
        return data[0][0]

    def select_page_list_data(self, sql):
        # 根据查询条件返回查询列表
        result = []
        data, col = self.excute_sql(sql)
        col_name = [item[0] for item in col]
        for item in data:
            temp_cell = {}
            for name, value in zip(col_name, item):
                if isinstance(value, (datetime.datetime)):
                    temp_cell[name.lower()] = time_to_str(value)
                else:
                    temp_cell[name.lower()] = value
            result.append(temp_cell)
        return len(result), result


if __name__ == '__main__':
    test = ReadMysql(user="tw_user", pwd="test@taiwu.com", host="10.55.12.244", database="tw_system",
                     port="3306")
    sql = f"""
        select  regexp_substr(decrypt(msg_content),'[0-9]{{6}}') smscode
        from twoutnet.property_owner t
        join tw_system.message_send_log s on t.phoneNumber =s.receiver 
        where t.id= 1783662 and s.source_module='agent'
        order by s.id desc limit 1;
    """
    print(test.query_data(sql))
