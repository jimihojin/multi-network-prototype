'''
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
        return {"Hello": "FastAPI"}
'''

'''
from fastapi import FastAPI
from app.routers import control

app = FastAPI(title="Multi-Network Control Prototype")

app.include_router(control.router, prefix="/api/v1/control", tags=["Control"])
'''

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.routers.control import router as control_router
from app.models.network_state import state
from app.utils.logger import get_events
from app.services.controller import get_cell_state_eucast
from app.utils.logger import append_event 

app = FastAPI(title="다중네트워크 망관제 프로토타입")

# 정적파일 & 템플릿 설정
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# 라우터 등록 (API)
app.include_router(control_router, prefix="/api", tags=["control"])

# 대시보드 (이미지와 같은 화면)
'''
@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    radios = sorted(state["radios"].keys())     # 예: ["Radio R1", "Radio R2"]
    cores = sorted(state["cores"].keys())       # 예: ["Core C1", "Core C2"]
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "radios": radios, "cores": cores}
    )

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    radios = list(state["radios"].keys())
    cores  = list(state["cores"].keys())
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "radios": radios, "cores": cores, "state": state}
    )
'''
@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    # EUCAST 4.7G 상태를 실시간 반영
    append_event("Start : /ManagedElement/GNBDUFunction/NRCellDU/attributes/cellState")
    eucast_active = get_cell_state_eucast()
    append_event("End : /ManagedElement/GNBDUFunction/NRCellDU/attributes/cellState")
    state["radios"]["EUCAST 4.7G"]["enabled"] = eucast_active

    radios = list(state["radios"].keys())
    cores  = list(state["cores"].keys())
    events = get_events(limit=50)

    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "radios": radios, "cores": cores, "state": state, "events": events}
    )


# 이벤트 로그 화면
@app.get("/events", response_class=HTMLResponse)
def events(request: Request):
    events = get_events(limit=200)
    return templates.TemplateResponse(
        "events.html",
        {"request": request, "events": events}
    )

# 폼 제출(리다이렉트용): React 없이도 동작하게 간단히 지원
@app.post("/enable")
def enable_action(radio: str = Form(...), core: str = Form(...)):
    # 내부 API 호출 라우트로 리다이렉트
    return RedirectResponse(url=f"/api/control/enable?radio={radio}&core={core}", status_code=303)

'''
@app.post("/disable_all")
def disable_all_action():
    return RedirectResponse(url="/api/control/disable_all", status_code=303)
'''