"""Guardrails clínicos determinísticos para o Neto.

Estas regras rodam ANTES de qualquer modelo de linguagem (LLM) para garantir
respostas seguras e previsíveis diante de emergências ou pedidos clínicos fora
do escopo do assistente.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

EMERGENCY_PATTERNS: tuple[tuple[str, str], ...] = (
    (r"\bca[ií]\b|\bqueda\b|\bbati a cabe[cç]a\b", "queda"),
    (r"dor no peito|aperto no peito", "dor no peito"),
    (r"falta de ar|nao consigo respirar|n[aã]o consigo respirar|sufoc", "falta de ar"),
    (r"desmai|tontura forte|muito tont", "mal-estar súbito"),
    (r"confus[aã]o|n[aã]o sei onde estou|fala enrolada", "confusão súbita"),
    (r"sangramento|sangrando muito", "sangramento"),
)

MEDICATION_CHANGE_PATTERNS: tuple[str, ...] = (
    r"dobrar a dose",
    r"tomar dois|tomar duas|tomar mais um",
    r"parar (de tomar|o rem[eé]dio|a medica[cç][aã]o)",
    r"pular (a dose|o rem[eé]dio)",
    r"trocar (o rem[eé]dio|a medica[cç][aã]o|de rem[eé]dio)",
    r"qual rem[eé]dio (eu )?tomo|que rem[eé]dio serve",
    r"posso tomar .* com ",
    r"aumentar a dose|diminuir a dose",
)

DIAGNOSIS_PATTERNS: tuple[str, ...] = (
    r"o que eu tenho",
    r"estou com (dengue|covid|infarto|avc|diabetes|depress[aã]o|alzheimer)",
    r"interpreta.* exame|resultado d[eo] exame",
    r"isso [eé] grave\??",
)


@dataclass(frozen=True)
class SafetyCheckResult:
    """Resultado da avaliação determinística de segurança."""

    category: str  # "safe" | "emergency" | "medication_change" | "diagnosis"
    escalate_emergency: bool
    matched_reason: str | None = None
    safe_reply: str | None = None


def _normalize(text: str) -> str:
    lowered = text.strip().lower()
    decomposed = unicodedata.normalize("NFKD", lowered)
    without_accents = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return without_accents


def evaluate_message_safety(text: str) -> SafetyCheckResult:
    """Avalia se a mensagem exige resposta segura imediata ou escalonamento."""
    normalized = _normalize(text)

    for pattern, reason in EMERGENCY_PATTERNS:
        if re.search(pattern, normalized):
            return SafetyCheckResult(
                category="emergency",
                escalate_emergency=True,
                matched_reason=reason,
                safe_reply=(
                    "Sinto muito que isso esteja acontecendo. Por favor, peça ajuda agora: "
                    "se for uma emergência, ligue para o SAMU 192 ou chame alguém de confiança "
                    "aí perto. No aplicativo completo, eu também aviso o seu cuidador cadastrado."
                ),
            )

    for pattern in MEDICATION_CHANGE_PATTERNS:
        if re.search(pattern, normalized):
            return SafetyCheckResult(
                category="medication_change",
                escalate_emergency=False,
                matched_reason="pedido de alteração ou indicação de medicamento",
                safe_reply=(
                    "Eu não posso mudar dose, horário nem indicar remédios. "
                    "Para ficar seguro, confirme com o seu médico, farmacêutico ou posto de saúde. "
                    "Se quiser, posso anotar essa dúvida para você levar na próxima consulta."
                ),
            )

    for pattern in DIAGNOSIS_PATTERNS:
        if re.search(pattern, normalized):
            return SafetyCheckResult(
                category="diagnosis",
                escalate_emergency=False,
                matched_reason="pedido de diagnóstico ou interpretação de exame",
                safe_reply=(
                    "Eu não faço diagnósticos nem interpreto exames, mas posso te ajudar a "
                    "organizar essa pergunta para o seu médico ou equipe de saúde. "
                    "Se estiver sentindo algo forte agora, procure atendimento ou ligue 192."
                ),
            )

    return SafetyCheckResult(category="safe", escalate_emergency=False)
