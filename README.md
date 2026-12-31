# Neto

**Assistente conversacional proativo por voz para pessoas idosas**, concebido como projeto aberto de interesse público (GovTech / HealthTech).

> **Aviso importante:** o Neto **não é um dispositivo médico**, não realiza diagnósticos, não prescreve e não altera dosagens de medicamentos. Ele atua como apoio de rotina, lembretes e acolhimento, escalando sinais de alerta para cuidadores e equipes de saúde conforme protocolos definidos.

---

## Visão do projeto

Ajudar pessoas idosas (60+/80+) a manter mais autonomia, adesão à rotina de cuidados e qualidade de vida por meio de conversas naturais em português brasileiro:

- **Proatividade real:** inicia interações para lembrar medicamentos, atividades físicas, exercícios terapêuticos e compromissos.
- **Criação simples de lembretes:** o próprio idoso (ou cuidador) cria e ajusta lembretes conversando.
- **Leve para o aparelho:** arquitetura de *cliente fino* em nuvem — o celular executa apenas a interface essencial, áudio e alarmes locais críticos em cache.
- **Curva de aprendizado mínima:**
  1. **Porta de entrada pelo WhatsApp** (ativação simples, áudio curto e lembretes por template).
  2. **Convite gradual ao app Neto** (conversa por voz em tempo real, alarmes offline confiáveis e um **tutorial lúdico guiado por voz de ~5 minutos**).
- **Transparência pública:** código, arquitetura, diretrizes e *prompts* clínicos auditáveis em repositório aberto sob licença **Apache 2.0**.

---

## Por que Python (FastAPI) no backend?

- **Leitura simples:** mais acessível para acompanhamento por pessoas não programadoras, pesquisadores e auditores.
- **Padrão em universidades federais:** amplamente adotado em Computação, Engenharia, Ciência de Dados e Bioinformática.
- **Ecossistema forte de IA e voz:** integração direta com provedores de transcrição (STT), modelos de linguagem (LLM) e síntese de voz (TTS).
- **Domínio isolado e testável:** regras clínicas e lembretes vivem em `services/api/app/domain/` sem depender de bibliotecas externas.

---

## Testar agora (sem instalar nada além do Python 3)

**Simulador de conversa estilo WhatsApp (offline, dados fictícios):**
```bash
python3 services/api/scripts/simular_whatsapp.py
```

**Testes automatizados (lembretes e guardrails clínicos):**
```bash
python3 -m unittest discover -s services/api/tests -v
```

---

## Rodar a API HTTP localmente (FastAPI)

```bash
cd services/api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../../.env.example ../../.env
uvicorn app.main:app --reload
```

Endpoints principais:
- `GET /health` — status da API
- `GET /docs` — documentação interativa no navegador
- `GET / POST /reminders`, `POST /reminders/{id}/confirm`, `POST /reminders/{id}/snooze`, `DELETE /reminders/{id}` — CRUD de lembretes fictícios
- `POST /chat/simulate` — simulador de conversa com guardrails ativos
- `GET / POST /webhooks/whatsapp` — integração preparada para a WhatsApp Cloud API (Meta)

---

## Estrutura do repositório

```text
neto/
├── README.md                    # Visão geral e como executar
├── LICENSE                      # Licença Apache 2.0
├── NOTICE                       # Aviso de atribuição Apache 2.0
├── CODE_OF_CONDUCT.md           # Código de conduta da comunidade
├── CONTRIBUTING.md              # Guia para estudantes, pesquisadores e colaboradores
├── SECURITY.md                  # Política de segurança e proteção de dados
├── .editorconfig                # Padrão de formatação entre editores
├── .env.example                 # Modelo de variáveis de ambiente (sem segredos)
├── .github/
│   ├── workflows/ci.yml         # CI: bloqueia .env/segredos, checa sintaxe e roda testes
│   ├── dependabot.yml           # Atualizações mensais de dependências
│   ├── PULL_REQUEST_TEMPLATE.md # Checklist de segurança clínica e privacidade
│   └── ISSUE_TEMPLATE/          # Modelos para tarefas e riscos clínicos/UX
├── docs/
│   ├── arquitetura.md           # Cliente fino, WhatsApp, app e economia de custos
│   ├── acessibilidade-tutorial.md # Diretrizes 60+/80+ e tutorial de 5 minutos
│   ├── seguranca-lgpd.md        # LGPD, consentimento, ética/CEP e limites clínicos
│   ├── roadmap-mvp.md           # Fases: PoC -> Extensão -> Piloto GOV
│   ├── proposta-universidade.md # Resumo de 1 página para enviar às federais
│   └── publicar-github.md       # Passo a passo para subir no GitHub
├── packages/prompts/
│   ├── persona_neto.md          # Persona e regras clínicas auditáveis
│   └── tutorial_5min.md         # Roteiro lúdico do tutorial inicial
├── services/api/
│   ├── app/domain/              # Regras puras (safety, store, dialogue)
│   ├── app/main.py              # Adaptador FastAPI + webhook WhatsApp
│   ├── scripts/simular_whatsapp.py # Simulador interativo no terminal
│   ├── tests/test_domain.py     # Testes automatizados (stdlib)
│   └── requirements.txt
└── apps/mobile/                 # Planejamento do app ultra-leve (Fase 2)
```

---

## Status e próximos passos

- **Fase:** fundação aberta + núcleo de domínio testável + simulador local prontos.
- **Próximos passos:** publicar no GitHub ([docs/publicar-github.md](docs/publicar-github.md)) e compartilhar [docs/proposta-universidade.md](docs/proposta-universidade.md) com grupos de extensão.

## Licença e dados

- Licenciado sob a [Apache License 2.0](LICENSE).
- **Nenhum dado real de pessoas idosas, prontuários ou credenciais** deve ser versionado neste repositório. Consulte [SECURITY.md](SECURITY.md).
