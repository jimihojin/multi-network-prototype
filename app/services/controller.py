'''
import asyncio
from app.utils.logger import log_event

class NetworkController:
    def __init__(self, state_model):
        self.state = state_model
        self._lock = asyncio.Lock()

    async def enable(self, radio, core):
        async with self._lock:
            if self.state.active == (radio, core):
                raise ValueError("이미 동일한 조합이 활성화되어 있습니다.")
            prev = self.state.active
            self.state.active = (radio, core)
            log_event(f"Enable: Radio={radio}, Core={core}, Prev={prev}")
            return {"status": "enabled", "radio": radio, "core": core}

    def disable_all(self):
        prev = self.state.active
        self.state.active = None
        log_event(f"Disable all, Prev={prev}")
        return {"status": "disabled_all"}

    def get_state(self):
        return {"active": self.state.active}
        return {
        "active": self.state.active,
        "updated_at": self.state.updated_at.isoformat() + "Z"
    }
'''

'''
from datetime import datetime
from app.models.network_state import state
from app.utils.logger import append_event

def enable_path(radio: str, core: str):
    # 실제 환경에선 여기서 장비 제어 API/NetConf/SNMP 호출 등을 수행
    # 데모로 상태만 true로 맞추고 이벤트 기록
    if radio in state["radios"]:
        state["radios"][radio]["enabled"] = True
    if core in state["cores"]:
        state["cores"][core]["enabled"] = True
    append_event(f"[ENABLE] {radio} + {core}")

def disable_all_path():
    for r in state["radios"].values():
        r["enabled"] = False
    for c in state["cores"].values():
        c["enabled"] = False
    append_event("[DISABLE ALL] Radios & Cores set to disabled")
'''

# app/services/controller.py
from app.models.network_state import state
from app.utils.logger import append_event
import subprocess
import xml.etree.ElementTree as ET
from app.utils.logger import append_event 

def get_cell_state_eucast():
    """
    EUCAST 4.7G의 NETCONF cellState 조회
    - ACTIVE → True (Enabled)
    - 그 외 → False (Disabled)
    """
    try:
        cmd = [
            "netconf-console2",
            "--timeout", "1",
            "--host", "192.168.1.214",
            "--port", "830",
            "-u", "root",
            "-p", "root",
            "--get",
            "-x",
            "/ManagedElement/GNBDUFunction/NRCellDU/attributes/cellState"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        output = result.stdout
        append_event(output)

        # XML 파싱
        # (출력 안에 중첩 XML이 있을 경우 마지막 cellState 만 추출)
        if "<cellState>" in output:
            start = output.rfind("<cellState>") + len("<cellState>")
            end = output.rfind("</cellState>")
            state_value = output[start:end].strip().upper()
            return state_value == "ACTIVE"
        else:
            return False
    except Exception as e:
        append_event(f"[ERROR] EUCAST 4.7G 상태 조회 실패: {e}")
        return False


def enable_path(radio: str, core: str):
    """(기존) One-Click: 선택 조합만 활성화, 나머지 전부 비활성화"""
    for r in state["radios"].values():
        r["enabled"] = False
    for c in state["cores"].values():
        c["enabled"] = False
    if radio in state["radios"]:
        state["radios"][radio]["enabled"] = True
    if core in state["cores"]:
        state["cores"][core]["enabled"] = True
    append_event(f"[ENABLE COMBO] Radio='{radio}' + Core='{core}'")


def disable_all_path():
    """전체 비활성화"""
    for r in state["radios"].values():
        r["enabled"] = False
    for c in state["cores"].values():
        c["enabled"] = False
    append_event("[DISABLE ALL] All radios & cores disabled")


# === 신규: 개별 제어 ===
def set_radio(name: str, enabled: bool):
    if name not in state["radios"]:
        append_event(f"[WARN] Unknown radio '{name}'")
        return
    state["radios"][name]["enabled"] = enabled
    append_event(f"[RADIO {'ENABLE' if enabled else 'DISABLE'}] {name}")


def set_core(name: str, enabled: bool):
    if name not in state["cores"]:
        append_event(f"[WARN] Unknown core '{name}'")
        return
    state["cores"][name]["enabled"] = enabled
    append_event(f"[CORE {'ENABLE' if enabled else 'DISABLE'}] {name}")
