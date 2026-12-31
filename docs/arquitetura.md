# Arquitetura — Neto

## Princípio central: cliente fino em nuvem (não *pixel streaming*)

Para rodar bem em smartphones simples e redes móveis 3G/4G instáveis sem consumir a franquia de dados da pessoa idosa, o Neto adota uma arquitetura de **cliente fino (*thin client*)**:

- **No aparelho:** interface mínima e acessível, captura/reprodução de áudio e **cache local dos alarmes críticos** (medicamentos precisam tocar mesmo sem internet).
- **Na nuvem:** inteligência artificial, agenda proativa, regras clínicas, transcrição/síntese de voz e integrações.

Evitamos *pixel streaming* (transmissão contínua de vídeo de interface), pois ele encarece o custo público, exige banda alta e sofre com latência em redes móveis.

---

## Visão geral

```mermaid
flowchart LR
    Idoso["Pessoa idosa"]
    WA["WhatsApp (entrada fácil)"]
    App["App Neto (voz tempo real + alarmes offline)"]
    API["Backend FastAPI (services/api)"]
    Sched["Agendador proativo"]
    IA["Pipeline STT + LLM + TTS (com guardrails)"]
    DB[("PostgreSQL")]
    Cuidador["Cuidador / UBS (futuro painel)"]

    Idoso <-->|áudio curto e texto| WA
    Idoso <-->|voz em tempo real WebRTC| App
    WA <--> API
    App <--> API
    Sched --> API
    API <--> DB
    API <--> IA
    API -->|"alertas e resumo"| Cuidador
```

---

## Estratégia em dois canais

| Canal | Papel | Como funciona |
|---|---|---|
| **WhatsApp** | Porta de entrada e criação do hábito | Ativação simples; mensagens proativas fora da janela de 24h via templates aprovados pela Meta; conversa por áudio curto (push-to-talk) e texto. |
| **App Neto** | Experiência principal e mais acessível | Botão único grande de voz; conversa em tempo real (preferencialmente via **WebRTC**); alarmes locais confiáveis; tutorial lúdico guiado por voz de ~5 minutos. |

---

## Estratégia de economia de custos (escala GOV)

Modelos de voz em tempo real costumam ser o maior custo unitário. Para manter o projeto viável em escala pública:

1. **Áudios pré-gerados / em cache** para lembretes rotineiros (*"Bom dia! Está na hora do seu medicamento."*).
2. **IA conversacional em tempo real** acionada somente quando a pessoa responde, faz uma pergunta ou pede um novo lembrete.
3. **Fallback assíncrono** (áudio curto) quando a conexão móvel estiver muito instável.

---

## Próximas decisões arquiteturais

- Escolha do provedor de STT/LLM/TTS para a PoC (comparando latência em PT-BR, custo por minuto e política de privacidade).
- Framework mobile do app ultra-leve (**Flutter** ou **React Native/Expo** — começar por Android).
- Estratégia de hospedagem aderente a requisitos públicos e LGPD antes de pilotos reais.
- Interoperabilidade futura com padrões de saúde pública (**FHIR / RNDS**) e login assistido (**Gov.br** apenas no cadastro, nunca como barreira diária).
