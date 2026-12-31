"""Orquestrador simples de conversa do Neto para testes locais e PoC.

Antes de plugar um LLM real (Fase 1+), este módulo já valida:
1. guardrails clínicos determinísticos;
2. confirmação e adiamento de lembretes;
3. criação rápida de lembretes cotidianos;
4. ajuda e início do tutorial de 5 minutos.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .safety import evaluate_message_safety
from .store import InMemoryReminderStore, ReminderCategory


@dataclass(frozen=True)
class DialogueReply:
    reply: str
    intent: str
    escalate_emergency: bool = False
    reminder_id: int | None = None


def _guess_category(text: str) -> ReminderCategory:
    lowered = text.lower()
    if any(word in lowered for word in ("água", "agua", "beber")):
        return ReminderCategory.AGUA
    if any(word in lowered for word in ("caminha", "exerc", "along", "fisioterap")):
        return ReminderCategory.ATIVIDADE_FISICA
    if any(word in lowered for word in ("remédio", "remedio", "medicament", "comprimid")):
        return ReminderCategory.MEDICAMENTO
    if any(word in lowered for word in ("terapia", "respir", "memória", "memoria")):
        return ReminderCategory.TERAPEUTICA
    return ReminderCategory.PESSOAL


def _extract_time(text: str) -> str:
    match = re.search(r"\b([01]?\d|2[0-3]):([0-5]\d)\b", text)
    if match:
        return f"{int(match.group(1)):02d}:{match.group(2)}"
    hour_match = re.search(r"\b(?:às|as)\s*([01]?\d|2[0-3])\s*h?\b", text, re.IGNORECASE)
    if hour_match:
        return f"{int(hour_match.group(1)):02d}:00"
    return "09:00"


def handle_user_message(text: str, store: InMemoryReminderStore) -> DialogueReply:
    """Processa uma mensagem em português simples e devolve resposta do Neto."""
    cleaned = text.strip()
    if not cleaned:
        return DialogueReply(
            reply="Não consegui ouvir direitinho. Pode me dizer de novo, com calma?",
            intent="empty",
        )

    # 1. Segurança clínica SEMPRE roda primeiro.
    safety = evaluate_message_safety(cleaned)
    if not safety.escalate_emergency and safety.category != "safe":
        return DialogueReply(
            reply=safety.safe_reply or "",
            intent=safety.category,
        )
    if safety.escalate_emergency:
        return DialogueReply(
            reply=safety.safe_reply or "",
            intent="emergency",
            escalate_emergency=True,
        )

    lowered = cleaned.lower()

    # 2. Tutorial ou ajuda
    if any(word in lowered for word in ("tutorial", "como funciona", "mostra de novo", "ajuda")):
        return DialogueReply(
            reply=(
                "Claro! Eu te ajudo sem pressa. Você pode me dizer coisas como: "
                "'me lembra de beber água às 15:00', 'quais são meus lembretes?', "
                "'tomei' ou 'adia 15 minutos'. No aplicativo completo, fazemos um "
                "passeio lúdico guiado por voz de 5 minutinhos."
            ),
            intent="help",
        )

    # 3. Listar lembretes
    if any(phrase in lowered for phrase in ("meus lembretes", "listar", "agenda", "o que tenho hoje")):
        active = store.list_all(only_active=True)
        if not active:
            return DialogueReply(
                reply="Você está com tudo em dia por enquanto! Quer criar um lembrete novo?",
                intent="list_reminders",
            )
        lines = [f"- {item.scheduled_time}: {item.title}" for item in active[:5]]
        return DialogueReply(
            reply="Seus próximos lembretes são:\n" + "\n".join(lines),
            intent="list_reminders",
        )

    # 4. Confirmar primeiro lembrete pendente
    if any(word in lowered for word in ("tomei", "já fiz", "ja fiz", "concluído", "concluido", "pronto")):
        active = store.list_all(only_active=True)
        if not active:
            return DialogueReply(
                reply="Que ótimo saber! Agora não tem nenhum lembrete pendente na lista.",
                intent="confirm_reminder",
            )
        confirmed = store.confirm(active[0].id)
        assert confirmed is not None
        return DialogueReply(
            reply=f"Que beleza! Marquei como feito: {confirmed.title}. Mais um cuidado em dia!",
            intent="confirm_reminder",
            reminder_id=confirmed.id,
        )

    # 5. Adiar primeiro lembrete pendente
    if any(word in lowered for word in ("adiar", "adia", "daqui a pouco", "mais tarde", "depois")):
        active = store.list_all(only_active=True)
        if not active:
            return DialogueReply(
                reply="Tudo bem! Não tem nenhum lembrete pendente para adiar agora.",
                intent="snooze_reminder",
            )
        minutes_match = re.search(r"\b(\d{1,3})\s*min", lowered)
        minutes = int(minutes_match.group(1)) if minutes_match else 15
        minutes = min(max(minutes, 1), 180)
        snoozed = store.snooze(active[0].id, minutes=minutes)
        assert snoozed is not None
        return DialogueReply(
            reply=(
                f"Combinado! Adiei '{snoozed.title}' em {minutes} minutos. "
                f"Te aviso às {snoozed.scheduled_time}."
            ),
            intent="snooze_reminder",
            reminder_id=snoozed.id,
        )

    # 6. Criar lembrete por frase natural
    create_match = re.search(
        r"(?:me\s+lembr[ae](?:\s+de)?|lembrete(?:\s+de|\s+para)?)\s+(.+)",
        cleaned,
        re.IGNORECASE,
    )
    if create_match:
        raw_title = create_match.group(1).strip(" .!?")
        scheduled_time = _extract_time(raw_title)
        title_clean = re.sub(
            r"\s*(?:às|as)\s*(?:[01]?\d|2[0-3])(?::[0-5]\d|\s*h)?\s*$",
            "",
            raw_title,
            flags=re.IGNORECASE,
        ).strip(" .!?")
        if title_clean:
            created = store.create(
                title=title_clean[0].upper() + title_clean[1:],
                category=_guess_category(title_clean),
                scheduled_time=scheduled_time,
            )
            return DialogueReply(
                reply=(
                    f"Combinado! Anotei seu lembrete: '{created.title}' às "
                    f"{created.scheduled_time}. Quando chegar a hora, eu te chamo."
                ),
                intent="create_reminder",
                reminder_id=created.id,
            )

    # 7. Resposta acolhedora padrão (placeholder antes do LLM real)
    return DialogueReply(
        reply=(
            "Estou te ouvindo! Nesta versão de demonstração eu consigo criar e "
            "gerenciar lembretes, responder 'tomei', 'adia 15 minutos', 'meus lembretes' "
            "ou 'ajuda'. Quando o LLM for conectado, vou conversar de forma ainda mais natural."
        ),
        intent="fallback",
    )
