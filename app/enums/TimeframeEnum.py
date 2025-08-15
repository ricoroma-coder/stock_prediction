from enum import Enum

class TimeframeEnum(Enum):
    HOURLY = ("1h", "1h")
    DAILY = ("1d", "1d")
    MONTHLY = ("1M", "1M")

    @classmethod
    def to_array(cls):
        return [
            (cls.HOURLY.value[0], cls.HOURLY.value[1]),
            (cls.DAILY.value[0], cls.DAILY.value[1]),
            (cls.MONTHLY.value[0], cls.MONTHLY.value[1]),
        ]