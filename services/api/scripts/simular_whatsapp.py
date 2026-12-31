"""Simulador local do Neto em linha de comando (sem instalar dependências).

Uso (a partir da raiz do repositório):
    python3 services/api/scripts/simular_whatsapp.py
"""

from __future__ import annotations

import sys
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[1]
if str(API_DIR) not in sys.path:
    sys.path.insert(0, str(API_DIR))

from app.domain.dialogue import handle_user_message  # noqa: E402
from app.domain.store import InMemoryReminderStore  # noqa: E402


def main() -> None:
    store = InMemoryReminderStore(load_demo_seed=True)
    print("=" * 60)
    print("Simulador do Neto (dados 100% fictícios, modo offline)")
    print("Digite 'sair' para encerrar ou 'ajuda' para exemplos.")
    print("=" * 60)

    while True:
        try:
            user_text = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nNeto: Até logo! Cuide-se bem.")
            break

        if user_text.lower() in {"sair", "exit", "quit"}:
            print("Neto: Até logo! Estou por aqui quando precisar.")
            break

        result = handle_user_message(user_text, store)
        print(f"Neto [{result.intent}]: {result.reply}")
        if result.escalate_emergency:
            print("[ALERTA SIMULADO] Evento marcado para escalonamento de emergência.")


if __name__ == "__main__":
    main()
