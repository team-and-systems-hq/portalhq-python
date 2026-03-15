from __future__ import annotations

from enum import Enum, IntEnum


class BlankEnum(str, Enum):
    BLANK = ""


class NullEnum(str, Enum):
    NULL = "null"


class MethodTypeEnum(str, Enum):
    FILTER = "filter"
    EXCLUDE = "exclude"


class StudentAbsenceStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    DECLINED = "declined"


class EventStatus(str, Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    CANCELLED = "cancelled"


class CampaignStatus(IntEnum):
    DRAFT = 0
    SENT = 4
