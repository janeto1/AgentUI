# -*- coding: utf-8 -*-
# @Time : 2024/4/18 9:57
# @Author : ruanyf1
import os
from typing import Text, Dict, Any, Union, Optional, List
from enum import Enum, unique

current_dir = os.path.dirname(os.path.abspath(__file__))
sibling_dir = os.path.join(current_dir, "..")
case_path = os.path.join(sibling_dir, "data", "DataLogin.yaml")

print(sibling_dir)
print(case_path)
