from enum import Enum


class TokenomicsDelegationAction(str, Enum):
    ADMIN_APPROVE = "admin_approve"
    ADMIN_ASSIGN = "admin_assign"
    ADMIN_REJECT = "admin_reject"
    ADMIN_REVOKE = "admin_revoke"
    APPROVE = "approve"
    ASSIGN = "assign"
    LIST_ALL = "list_all"
    READ = "read"
    REJECT = "reject"
    RELINQUISH = "relinquish"
    REQUEST = "request"
    REVOKE = "revoke"
    WITHDRAW = "withdraw"

    def __str__(self) -> str:
        return str(self.value)
