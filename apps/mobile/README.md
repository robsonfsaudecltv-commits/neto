# App Mobile — Neto *(planejado para a Fase 2)*

Este diretório receberá o aplicativo ultra-leve (*thin client*) do Neto, começando por **Android**.

## Requisitos principais

- **Interface mínima e acessível:** botão único grande de voz, fonte ampliada e alto contraste.
- **Voz em tempo real:** conexão via WebRTC (com fallback para áudio curto em rede instável).
- **Alarmes offline:** sincronização com a nuvem, mas lembretes críticos salvos localmente para tocar mesmo sem internet.
- **Tutorial lúdico de ~5 minutos:** implementação do roteiro em [`packages/prompts/tutorial_5min.md`](../../packages/prompts/tutorial_5min.md).

## Stack a definir com a equipe universitária

Duas boas opções abertas:
- **Flutter** (excelente controle visual e desempenho em Android de entrada).
- **React Native (Expo)** (curva rápida para estudantes que já conhecem JavaScript/TypeScript).
