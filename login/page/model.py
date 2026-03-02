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
    agentRole: str = ""
    shopAcct: str = ""
    shopEmpNo: str = ""
    shopName: str = ""
    shopPwd: str = ""
    shopRole: str = ""
    zjAcct: str = ""
    zjEmpNo: str = ""
    zjName: str = ""
    zjPwd: str = ""
    zjRole: str = ""
    fzAcct: str = ""
    fzEmpNo: str = ""
    fzName: str = ""
    fzPwd: str = ""
    fzRole: str = ""
    syzAcct: str = ""
    syzEmpNo: str = ""
    syzName: str = ""
    syzPwd: str = ""
    syzRole: str = ""
    mlAcct: str = ""
    mlEmpNo: str = ""
    mlName: str = ""
    mlPwd: str = ""
    mlRole: str = ""
