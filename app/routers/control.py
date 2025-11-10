'''
from fastapi import APIRouter, HTTPException
from app.services.controller import NetworkController
from app.models.network_state import state_model

router = APIRouter()
controller = NetworkController(state_model)

@router.get("/state")
async def get_state():
    return controller.get_state()

@router.post("/enable")
async def enable_network(request: dict):
    radio = request.get("radio")
    core = request.get("core")
    try:
        return await controller.enable(radio, core)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.post("/disable_all")
async def disable_all():
    return controller.disable_all()
'''
'''
from fastapi import APIRouter, Query
from fastapi.responses import HTMLResponse, RedirectResponse
from app.services.controller import enable_path, disable_all_path

router = APIRouter()

@router.get("/control/enable", response_class=HTMLResponse)
def enable(radio: str = Query(...), core: str = Query(...)):
    enable_path(radio, core)
    # 완료 후 대시보드로
    return RedirectResponse(url="/", status_code=303)

@router.get("/control/disable_all", response_class=HTMLResponse)
def disable_all():
    disable_all_path()
    return RedirectResponse(url="/", status_code=303)

'''
# app/routers/control.py
from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from app.services.controller import (
    enable_path,
    disable_all_path,
    set_radio,
    set_core,
)
from app.utils.logger import get_events

router = APIRouter()

# 기존: 콤보 Enable
@router.post("/control/enable", response_class=HTMLResponse)
def enable_combo(radio: str = Form(...), core: str = Form(...)):
    enable_path(radio, core)
    return RedirectResponse(url="/", status_code=303)

# 기존: Disable All
'''
@router.post("/control/disable_all", response_class=HTMLResponse)
def disable_all():
    disable_all_path()
    return RedirectResponse(url="/", status_code=303)
'''
# 개별 Radio 제어
@router.post("/control/radio/enable", response_class=HTMLResponse)
def enable_radio(name: str = Form(...)):
    set_radio(name, True)
    return RedirectResponse(url="/", status_code=303)

@router.post("/control/radio/disable", response_class=HTMLResponse)
def disable_radio(name: str = Form(...)):
    set_radio(name, False)
    return RedirectResponse(url="/", status_code=303)

# 개별 Core 제어
@router.post("/control/core/enable", response_class=HTMLResponse)
def enable_core(name: str = Form(...)):
    set_core(name, True)
    return RedirectResponse(url="/", status_code=303)

@router.post("/control/core/disable", response_class=HTMLResponse)
def disable_core(name: str = Form(...)):
    set_core(name, False)
    return RedirectResponse(url="/", status_code=303)

# (옵션) 이벤트 목록 JSON이 필요할 때 사용
@router.get("/events-json")
def events_json(limit: int = 100):
    return {"events": get_events(limit=limit)}
