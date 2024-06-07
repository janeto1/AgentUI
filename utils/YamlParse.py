# -*- coding: utf-8 -*-
# @Time : 2024/4/18 10:19
# @Author : ruanyf1
import yaml


class YamlParse:
    @staticmethod
    def read_yaml(filepath: str, fun_name: str) -> list:
        """
        解析yaml文件
        :param filepath:
        :return:
        """
        with open(filepath, 'rb') as stream:
            try:
                data_loaded = yaml.safe_load(stream)
                return data_loaded.get(fun_name)
            except yaml.YAMLError as ex:
                print(ex)


if __name__ == '__main__':
    test = YamlParse.read_yaml(r'D:\code\AgentUI\property\data\DataPropertyUpShelf.yaml', 'test_login_msg')
    print(test)
