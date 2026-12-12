import os
from datetime import datetime, timezone
from fastapi import FastAPI, Header, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="LogixPay-API", version="1.0.0")

DEMO_USER = os.getenv("LOGIX_DEMO_USER", "analista@finlogix.cl")
DEMO_PASS = os.getenv("LOGIX_DEMO_PASS", "FinLogix2026#Seguro")
API_TOKEN = os.getenv("LOGIX_API_TOKEN", "finlogix-token-demo-2026")


class LoginRequest(BaseModel):
    email: str
    password: str


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "LogixPay-API",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.post("/api/v1/auth/login")
def login(payload: LoginRequest):
    if payload.email != DEMO_USER or payload.password != DEMO_PASS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
        )
    return {
        "access_token": API_TOKEN,
        "token_type": "Bearer",
        "expires_in": 3600,
    }


@app.get("/api/v1/liquidaciones")
def get_liquidaciones(authorization: str | None = Header(default=None)):
    expected = f"Bearer {API_TOKEN}"
    if authorization != expected:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token faltante o inválido",
        )
    return {
        "empresa": "FinLogix Austral SpA",
        "moneda": "CLP",
        "liquidaciones": [
            {"id": "LIQ-2026-001", "ruta": "Punta Arenas - Coyhaique", "monto": 1850000, "estado": "PAGADA"},
            {"id": "LIQ-2026-002", "ruta": "Puerto Natales - Punta Arenas", "monto": 940000, "estado": "PENDIENTE"},
        ],
    }