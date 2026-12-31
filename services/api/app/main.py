"""API HTTP do Neto (Python / FastAPI).

A camada de domínio (lembretes, guardrails clínicos e diálogo) vive em
`app.domain` sem dependências externas, facilitando testes e auditoria.
"""

from __future__ import annotations

import os
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from app.domain.dialogue import handle_user_message
from app.domain.store import InMemoryReminderStore, ReminderCategory

app = FastAPI(
    title="Neto API",
    description="Backend aberto do assistente conversacional proativo para pessoas idosas.",
    version="0.2.0",
)

# Em desenvolvimento/PoC usamos armazenamento em memória com seed 100% fictício.
reminder_store = InMemoryReminderStore(load_demo_seed=True)


class CreateReminderRequest(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    category: ReminderCategory = ReminderCategory.PESSOAL
    scheduled_time: str = Field(default="09:00", pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    notes: str | None = Field(default=None, max_length=300)


class SnoozeReminderRequest(BaseModel):
    minutes: int = Field(default=15, ge=1, le=180)


class SimulateChatRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)


@app.get("/health", tags=["Sistema"])
def health_check() -> dict[str, str]:
    """Verifica se a API está ativa."""
    return {
        "status": "ok",
        "service": "neto-api",
        "version": app.version,
        "environment": os.getenv("NETO_ENV", "development"),
    }


@app.get("/reminders", tags=["Lembretes"])
def list_reminders(only_active: bool = Query(default=True)) -> list[dict[str, object]]:
    """Lista lembretes (dados fictícios na PoC)."""
    return [item.to_dict() for item in reminder_store.list_all(only_active=only_active)]


@app.post("/reminders", status_code=201, tags=["Lembretes"])
def create_reminder(body: CreateReminderRequest) -> dict[str, object]:
    """Cria um novo lembrete na agenda em memória."""
    try:
        created = reminder_store.create(
            title=body.title,
            category=body.category,
            scheduled_time=body.scheduled_time,
            notes=body.notes,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return created.to_dict()


@app.post("/reminders/{reminder_id}/confirm", tags=["Lembretes"])
def confirm_reminder(reminder_id: int) -> dict[str, object]:
    """Marca um lembrete como concluído."""
    confirmed = reminder_store.confirm(reminder_id)
    if confirmed is None:
        raise HTTPException(status_code=404, detail="Lembrete não encontrado.")
    return confirmed.to_dict()


@app.post("/reminders/{reminder_id}/snooze", tags=["Lembretes"])
def snooze_reminder(reminder_id: int, body: SnoozeReminderRequest) -> dict[str, object]:
    """Adia um lembrete pelo número de minutos informado."""
    try:
        snoozed = reminder_store.snooze(reminder_id, minutes=body.minutes)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if snoozed is None:
        raise HTTPException(status_code=404, detail="Lembrete não encontrado.")
    return snoozed.to_dict()


@app.delete("/reminders/{reminder_id}", tags=["Lembretes"])
def cancel_reminder(reminder_id: int) -> dict[str, object]:
    """Cancela logicamente um lembrete."""
    canceled = reminder_store.cancel(reminder_id)
    if canceled is None:
        raise HTTPException(status_code=404, detail="Lembrete não encontrado.")
    return canceled.to_dict()


@app.post("/chat/simulate", tags=["Simulador"])
def simulate_chat(body: SimulateChatRequest) -> dict[str, object]:
    """Simula uma conversa estilo WhatsApp com guardrails clínicos ativos."""
    result = handle_user_message(body.text, reminder_store)
    return {
        "reply": result.reply,
        "intent": result.intent,
        "escalate_emergency": result.escalate_emergency,
        "reminder_id": result.reminder_id,
    }


@app.get("/webhooks/whatsapp", response_class=PlainTextResponse, tags=["WhatsApp"])
def verify_whatsapp_webhook(
    hub_mode: str | None = Query(default=None, alias="hub.mode"),
    hub_verify_token: str | None = Query(default=None, alias="hub.verify_token"),
    hub_challenge: str | None = Query(default=None, alias="hub.challenge"),
) -> str:
    """Endpoint de verificação exigido pela WhatsApp Cloud API (Meta)."""
    expected_token = os.getenv("WHATSAPP_VERIFY_TOKEN", "")
    if not expected_token:
        raise HTTPException(
            status_code=503,
            detail="WHATSAPP_VERIFY_TOKEN não configurado no ambiente.",
        )

    if hub_mode == "subscribe" and hub_verify_token == expected_token and hub_challenge:
        return hub_challenge

    raise HTTPException(status_code=403, detail="Falha na verificação do webhook.")


@app.post("/webhooks/whatsapp", tags=["WhatsApp"])
async def receive_whatsapp_event(payload: dict[str, Any]) -> dict[str, str]:
    """Recebe mensagens/áudios vindos do WhatsApp.

    TODO (Fase 1 da PoC):
    1. Validar assinatura HMAC (X-Hub-Signature-256) da Meta.
    2. Extrair mensagem de texto ou áudio sem registrar dados sensíveis em log.
    3. Transcrever áudio (STT) quando aplicável.
    4. Passar o texto por `app.domain.dialogue.handle_user_message` e LLM (com persona_neto.md).
    5. Responder no WhatsApp e agendar lembretes proativos.
    """
    _ = payload
    return {"status": "received"}
