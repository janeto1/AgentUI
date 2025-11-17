# -*- coding: utf-8 -*-
# @Time : 2024/6/23 14:18
# @Author : ruanyf1
from dataclasses import dataclass, field
from typing import List, Optional, Any

from dataclasses import dataclass, field
from typing import List, Optional


# 登录model

@dataclass
class AgentInfo:
    """
    经纪人信息模型
    """
    agentAcct: str = ""
    agentEmpNo: str = ""
    agentName: str = ""
    agentPwd: str = ""
    shopAcct: str = ""
    shopEmpNo: str = ""
    shopName: str = ""
    shopPwd: str = ""
    zjAcct: str = ""
    zjEmpNo: str = ""
    zjName: str = ""
    zjPwd: str = ""
    fzAcct: str = ""
    fzEmpNo: str = ""
    fzName: str = ""
    fzPwd: str = ""
    syzAcct: str = ""
    syzEmpNo: str = ""
    syzName: str = ""
    syzPwd: str = ""
    mlAcct: str = ""
    mlEmpNo: str = ""
    mlName: str = ""
    mlPwd: str = ""
