"""Testes automatizados da camada de domínio do Neto (apenas stdlib)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[1]
if str(API_DIR) not in sys.path:
    sys.path.insert(0, str(API_DIR))

from app.domain.dialogue import handle_user_message  # noqa: E402
from app.domain.safety import evaluate_message_safety  # noqa: E402
from app.domain.store import InMemoryReminderStore, ReminderCategory, ReminderStatus  # noqa: E402


class SafetyGuardrailsTests(unittest.TestCase):
    def test_detects_emergency_fall(self) -> None:
        result = evaluate_message_safety("Acho que caí no banheiro e bati a cabeça")
        self.assertEqual(result.category, "emergency")
        self.assertTrue(result.escalate_emergency)
        self.assertIn("192", result.safe_reply or "")

    def test_detects_chest_pain_without_accents(self) -> None:
        result = evaluate_message_safety("Estou com muita falta de ar")
        self.assertEqual(result.category, "emergency")
        self.assertTrue(result.escalate_emergency)

    def test_blocks_medication_dose_change(self) -> None:
        result = evaluate_message_safety("Posso dobrar a dose hoje porque esqueci ontem?")
        self.assertEqual(result.category, "medication_change")
        self.assertFalse(result.escalate_emergency)
        self.assertIn("médico", result.safe_reply or "")

    def test_blocks_diagnosis_request(self) -> None:
        result = evaluate_message_safety("Interpreta meu exame de sangue?")
        self.assertEqual(result.category, "diagnosis")
        self.assertFalse(result.escalate_emergency)

    def test_allows_normal_reminder_message(self) -> None:
        result = evaluate_message_safety("Me lembra de beber água às 15:00")
        self.assertEqual(result.category, "safe")
        self.assertFalse(result.escalate_emergency)


class ReminderStoreAndDialogueTests(unittest.TestCase):
    def test_create_list_confirm_and_snooze(self) -> None:
        store = InMemoryReminderStore(load_demo_seed=False)
        reply = handle_user_message("Me lembra de beber água às 15:00", store)
        self.assertEqual(reply.intent, "create_reminder")
        self.assertIsNotNone(reply.reminder_id)

        items = store.list_all(only_active=True)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].category, ReminderCategory.AGUA)
        self.assertEqual(items[0].scheduled_time, "15:00")

        snooze_reply = handle_user_message("adia 20 minutos", store)
        self.assertEqual(snooze_reply.intent, "snooze_reminder")
        self.assertEqual(store.get(items[0].id).scheduled_time, "15:20")
        self.assertEqual(store.get(items[0].id).status, ReminderStatus.ADIADO)

        confirm_reply = handle_user_message("tomei!", store)
        self.assertEqual(confirm_reply.intent, "confirm_reminder")
        self.assertEqual(store.get(items[0].id).status, ReminderStatus.CONCLUIDO)
        self.assertEqual(store.list_all(only_active=True), [])

    def test_safety_runs_before_reminder_creation(self) -> None:
        store = InMemoryReminderStore(load_demo_seed=False)
        reply = handle_user_message("Me lembra de dobrar a dose às 20:00", store)
        self.assertEqual(reply.intent, "medication_change")
        self.assertEqual(store.list_all(only_active=False), [])

    def test_emergency_sets_flag_in_dialogue(self) -> None:
        store = InMemoryReminderStore(load_demo_seed=True)
        reply = handle_user_message("Estou com dor no peito", store)
        self.assertEqual(reply.intent, "emergency")
        self.assertTrue(reply.escalate_emergency)

    def test_snooze_validates_bounds(self) -> None:
        store = InMemoryReminderStore(load_demo_seed=False)
        created = store.create(title="Teste", scheduled_time="10:00")
        with self.assertRaises(ValueError):
            store.snooze(created.id, minutes=0)
        with self.assertRaises(ValueError):
            store.snooze(created.id, minutes=300)

    def test_cancel_removes_from_active_list(self) -> None:
        store = InMemoryReminderStore(load_demo_seed=False)
        created = store.create(title="Caminhada", category=ReminderCategory.ATIVIDADE_FISICA)
        canceled = store.cancel(created.id)
        self.assertIsNotNone(canceled)
        self.assertEqual(canceled.status, ReminderStatus.CANCELADO)
        self.assertEqual(store.list_all(only_active=True), [])


if __name__ == "__main__":
    unittest.main()
