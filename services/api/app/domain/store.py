"""Repositório em memória para a PoC do Neto (somente dados fictícios).

Em produção, esta camada será substituída por PostgreSQL + fila/agendador
com criptografia em repouso e trilha de auditoria (ver docs/seguranca-lgpd.md).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Iterable


class ReminderCategory(str, Enum):
    MEDICAMENTO = "medicamento"
    AGUA = "agua"
    ATIVIDADE_FISICA = "atividade_fisica"
    TERAPEUTICA = "terapeutica"
    PESSOAL = "pessoal"


class ReminderStatus(str, Enum):
    PENDENTE = "pendente"
    CONCLUIDO = "concluido"
    ADIADO = "adiado"
    CANCELADO = "cancelado"


@dataclass
class Reminder:
    id: int
    title: str
    category: ReminderCategory
    scheduled_time: str  # Formato HH:MM para simplicidade na PoC
    status: ReminderStatus = ReminderStatus.PENDENTE
    notes: str | None = None
    updated_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "title": self.title,
            "category": self.category.value,
            "scheduled_time": self.scheduled_time,
            "status": self.status.value,
            "notes": self.notes,
            "updated_at": self.updated_at,
        }


class InMemoryReminderStore:
    """Armazenamento simples em memória com seed fictício para demonstração."""

    def __init__(self, *, load_demo_seed: bool = False) -> None:
        self._items: dict[int, Reminder] = {}
        self._next_id = 1
        if load_demo_seed:
            self.create(
                title="Remédio de uso contínuo da manhã (EXEMPLO FICTÍCIO)",
                category=ReminderCategory.MEDICAMENTO,
                scheduled_time="08:00",
                notes="Dado sintético apenas para demonstração.",
            )
            self.create(
                title="Beber um copo de água",
                category=ReminderCategory.AGUA,
                scheduled_time="10:00",
            )
            self.create(
                title="Caminhada leve ou alongamento",
                category=ReminderCategory.ATIVIDADE_FISICA,
                scheduled_time="16:30",
            )

    def _touch(self, reminder: Reminder) -> Reminder:
        reminder.updated_at = datetime.now(timezone.utc).isoformat()
        return reminder

    def list_all(self, *, only_active: bool = False) -> list[Reminder]:
        items: Iterable[Reminder] = self._items.values()
        if only_active:
            items = (
                item
                for item in items
                if item.status in {ReminderStatus.PENDENTE, ReminderStatus.ADIADO}
            )
        return sorted(items, key=lambda item: (item.scheduled_time, item.id))

    def get(self, reminder_id: int) -> Reminder | None:
        return self._items.get(reminder_id)

    def create(
        self,
        *,
        title: str,
        category: ReminderCategory = ReminderCategory.PESSOAL,
        scheduled_time: str = "09:00",
        notes: str | None = None,
    ) -> Reminder:
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("O título do lembrete não pode ficar vazio.")
        reminder = Reminder(
            id=self._next_id,
            title=cleaned_title,
            category=category,
            scheduled_time=scheduled_time.strip() or "09:00",
            notes=notes.strip() if notes else None,
        )
        self._items[reminder.id] = reminder
        self._next_id += 1
        return reminder

    def confirm(self, reminder_id: int) -> Reminder | None:
        reminder = self._items.get(reminder_id)
        if reminder is None:
            return None
        reminder.status = ReminderStatus.CONCLUIDO
        return self._touch(reminder)

    def snooze(self, reminder_id: int, minutes: int = 15) -> Reminder | None:
        reminder = self._items.get(reminder_id)
        if reminder is None:
            return None
        if minutes < 1 or minutes > 180:
            raise ValueError("O adiamento deve ser entre 1 e 180 minutos.")
        try:
            hour, minute = (int(part) for part in reminder.scheduled_time.split(":", 1))
            base = datetime(2026, 1, 1, hour, minute)
            reminder.scheduled_time = (base + timedelta(minutes=minutes)).strftime("%H:%M")
        except ValueError:
            pass
        reminder.status = ReminderStatus.ADIADO
        return self._touch(reminder)

    def cancel(self, reminder_id: int) -> Reminder | None:
        reminder = self._items.get(reminder_id)
        if reminder is None:
            return None
        reminder.status = ReminderStatus.CANCELADO
        return self._touch(reminder)
