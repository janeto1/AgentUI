# -*- coding: utf-8 -*-
"""
全局会话管理器
管理不同角色的登录状态，实现一次登录多次使用
单例模式实现
"""
from typing import Dict, Optional, Any
from playwright.sync_api import Page, BrowserContext
from utils.LoggerDecorator import GlobalLoggingDriver

# 初始化日志对象
logger = GlobalLoggingDriver.get_instance().get_logger()


class SessionManager:
    """
    会话管理器 - 单例模式
    保存和恢复不同角色的登录状态
    """
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        
        # 存储结构：{role_name: {'context': context, 'page': page, 'logged_in': bool, 'user_info': dict, 'session_bundle': SessionBundle}}
        self._sessions: Dict[str, Dict[str, Any]] = {}
    
    def register_role(self, role_name: str, context: BrowserContext, page: Page):
        """
        注册一个新角色会话
        :param role_name: 角色名称 (agent/shop/zj/fz/syz/ml)
        :param context: 浏览器上下文
        :param page: 页面对象
        """
        self._sessions[role_name] = {
            'context': context,
            'page': page,
            'logged_in': False,
            'user_info': None,
            'session_bundle': None
        }
        logger.info(f"[SessionManager] 已注册角色：{role_name}")
    
    def mark_logged_in(self, role_name: str, user_info: dict = None, session_bundle=None):
        """
        标记指定角色已登录
        :param role_name: 角色名称
        :param user_info: 用户信息（账号、姓名等）
        :param session_bundle: 会话捆绑包
        """
        if role_name in self._sessions:
            self._sessions[role_name]['logged_in'] = True
            self._sessions[role_name]['user_info'] = user_info
            self._sessions[role_name]['session_bundle'] = session_bundle
            logger.info(f"[SessionManager] 角色 {role_name} 已标记为登录状态")
        else:
            raise ValueError(f"角色 {role_name} 未注册")
    
    def is_logged_in(self, role_name: str) -> bool:
        """
        检查角色是否已登录
        :param role_name: 角色名称
        :return: True/False
        """
        if role_name not in self._sessions:
            return False
        return self._sessions[role_name]['logged_in']
    
    def get_page(self, role_name: str) -> Optional[Page]:
        """
        获取指定角色的页面对象
        :param role_name: 角色名称
        :return: Page 对象或 None
        """
        if role_name in self._sessions:
            return self._sessions[role_name]['page']
        return None
    
    def get_context(self, role_name: str) -> Optional[BrowserContext]:
        """
        获取指定角色的浏览器上下文
        :param role_name: 角色名称
        :return: BrowserContext 对象或 None
        """
        if role_name in self._sessions:
            return self._sessions[role_name]['context']
        return None
    
    def get_user_info(self, role_name: str) -> Optional[dict]:
        """
        获取指定角色的用户信息
        :param role_name: 角色名称
        :return: 用户信息字典
        """
        if role_name in self._sessions:
            return self._sessions[role_name]['user_info']
        return None
    
    def get_session_bundle(self, role_name: str):
        """
        获取指定角色的会话捆绑包
        :param role_name: 角色名称
        :return: SessionBundle 对象或 None
        """
        if role_name in self._sessions:
            return self._sessions[role_name]['session_bundle']
        return None
    
    def logout_role(self, role_name: str):
        """
        登出指定角色
        :param role_name: 角色名称
        """
        if role_name in self._sessions:
            self._sessions[role_name]['logged_in'] = False
            self._sessions[role_name]['user_info'] = None
            logger.info(f"[SessionManager] 角色 {role_name} 已登出")
    
    def close_all(self):
        """
        关闭所有会话
        """
        logger.info("[SessionManager] 开始清理所有会话...")
        for role_name, session in self._sessions.items():
            try:
                if session['page']:
                    session['page'].close()
                    logger.info(f"[SessionManager] 已关闭角色 {role_name} 的页面")
                if session['context']:
                    session['context'].close()
                    logger.info(f"[SessionManager] 已关闭角色 {role_name} 的上下文")
            except Exception as e:
                logger.error(f"[SessionManager] 清理角色 {role_name} 时出错：{e}")
        
        self._sessions.clear()
        logger.info("[SessionManager] 所有会话已清理")


# 全局单例实例
GlobalSessionManager = SessionManager()
