"""业务异常与退出码。"""

from __future__ import annotations


class AppError(Exception):
    """所有可预期错误的基类。"""

    exit_code = 1

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class InputError(AppError):
    """用户输入或文件路径有误。"""

    exit_code = 2


class ConfigError(AppError):
    """配置加载或校验失败。"""

    exit_code = 3
