"""业务错误与统一错误响应。"""

from __future__ import annotations

from typing import Any


class ApiError(Exception):
    """带 HTTP 状态码、机器可读错误码和明细的业务异常。"""

    def __init__(
        self,
        status_code: int,
        code: str,
        message: str,
        details: list[dict[str, Any]] | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.message = message
        self.details = details or []


class NotFoundError(ApiError):
    def __init__(self, code: str, message: str, details: list[dict[str, Any]] | None = None) -> None:
        super().__init__(404, code, message, details)


class ConflictError(ApiError):
    def __init__(self, code: str, message: str, details: list[dict[str, Any]] | None = None) -> None:
        super().__init__(409, code, message, details)


class WindowCloseFailedError(ApiError):
    """停办失败：事务已整体回退，details 明确窗口当前是否还能办证。

    HTTP 500：这是数据库写入等运行期故障，不是业务规则冲突；请求本身没有
    “半成功”状态，客户端可依据 details.can_issue_certificates 判断窗口状态后重试。
    """

    def __init__(
        self, message: str, details: list[dict[str, Any]] | None = None
    ) -> None:
        super().__init__(500, "WINDOW_CLOSE_FAILED", message, details)
