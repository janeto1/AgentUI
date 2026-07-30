# -*- coding: utf-8 -*-
# @Time : 2026/7/24
# @Author : ruanyf1
from utils.ReadMysql import ReadMysql

"""
客源数据清理 - 仅 UAT 环境执行
清理自动化用例产生的重复客源数据，避免录入时重号校验失败
"""

# 需要清理的客源手机号列表（与配置中的号码一致）
CLEAN_PHONES = [
    '15821496151', '15821495686', '15821495014', '15821495476',
    '15821496231', '15821495276', '18501799721', '15821495716'
]

# 组织路径
FULL_PATH_ID = '/1759/3328/8736/3481/4990/5192/9891/'


class CleanCustomerData:
    def __init__(self):
        self.conn = ReadMysql(
            user="test_user",
            pwd="test@uat.123",
            host="10.98.0.100",
            database="tw_estate",
            port="3306"
        )

    def query_customer_numbers(self) -> list:
        """查询需要清理的客源编号列表"""
        phone_list = "','".join(CLEAN_PHONES)
        sql = f"""
            SELECT DISTINCT c.customer_number
            FROM tw_estate.customer c
            JOIN tw_estate.customer_info ci ON c.customer_id = ci.customer_id
            WHERE c.full_path_id = '{FULL_PATH_ID}'
            AND tw_estate.decrypt(ci.phone) IN ('{phone_list}')
        """
        result = self.conn.query(sql)
        if result is None:
            return []
        _, data = result
        numbers = [row['customer_number'] for row in data] if data else []
        return numbers

    def remove_customers(self, customer_numbers: list) -> None:
        """调用存储过程批量删除客源"""
        if len(customer_numbers) == 0:
            return
        # 拼接为逗号分隔字符串，第2个参数传 null
        param = ','.join(customer_numbers)
        sql = f"CALL `tw_estate`.`remove_customer`('{param}', null)"
        self.conn.execute(sql)

    def clean(self) -> int:
        """
        执行清理流程
        :return: 清理的客源数量
        """
        numbers = self.query_customer_numbers()
        if numbers:
            self.remove_customers(numbers)
        return len(numbers)

    def close(self):
        """关闭数据库连接"""
        self.conn.close_db()


if __name__ == '__main__':
    cleaner = CleanCustomerData()
    count = cleaner.clean()
    print(f"清理完成，共删除 {count} 条客源数据")
    cleaner.close()
