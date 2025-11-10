'''
from datetime import datetime

class StateModel:
    def __init__(self):
        self.active = None
        self.updated_at = datetime.utcnow()

state_model = StateModel()
'''
# 데모용 인메모리 상태 (실서비스에선 DB/장비 API 연동)
'''
state = {
    "radios": {
        "Radio R1": {"enabled": True},
        "Radio R2": {"enabled": False},
    },
    "cores": {
        "Core C1": {"enabled": True},
        "Core C2": {"enabled": True},
    }
}
'''
# 데모용 인메모리 상태 (실서비스에선 DB/장비 API 연동)
state = {
    "radios": {
        "EUCAST 4.7G": {"enabled": True, "ems": "https://www.google.com"}, # https://192.168.10.2:8443
        "EUCAST 28G": {"enabled": False, "ems": "https://www.naver.com"},
        "HFR 4.7G": {"enabled": False, "ems": "https://www.dankook.ac.kr"},
    },
    "cores": {
        "EUCAST": {"enabled": True, "ems": "https://www.biteclover.com"},
        "UANGEL": {"enabled": True, "ems": "https://www.kca.kr"},
        "HFR": {"enabled": True, "ems": "https://gemini.google.com/app"},
    },
}
