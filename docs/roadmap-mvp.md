# Roadmap do MVP — Neto

## Fase 0 — Fundação aberta *(atual)*
- [x] Definir nome (**Neto**), licença (**Apache 2.0**) e arquitetura de cliente fino.
- [x] Criar estrutura pública do repositório com documentação auditável e prompts base.
- [ ] Publicar no GitHub e configurar proteção de *branch* + verificação de segredos.
- [ ] Reunir primeiras frentes de universitários federais.

## Fase 1 — Prova de Conceito no WhatsApp
- [ ] Conectar webhook real da **WhatsApp Cloud API** (ambiente de teste/sandbox).
- [ ] Implementar fluxo mínimo com dados fictícios:
  - ativação simples e boas-vindas;
  - criação de lembrete por texto ou áudio curto;
  - disparo proativo de lembrete (template aprovado);
  - confirmação (*"tomei"* / *"adiar"*) e resumo para cuidador fictício.
- [ ] Validar guardrails clínicos com estudantes/profissionais da saúde.

## Fase 2 — App ultra-leve + Tutorial lúdico de 5 min
- [ ] Escolher stack mobile (Flutter ou React Native/Expo — Android primeiro).
- [ ] Implementar botão único de voz em tempo real (WebRTC / fallback assíncrono).
- [ ] Implementar cache local de alarmes críticos (funcionar sem internet).
- [ ] Construir o tutorial interativo guiado por voz (`packages/prompts/tutorial_5min.md`).
- [ ] Criar fluxo de convite suave do WhatsApp para o app.

## Fase 3 — Projeto de extensão universitária e piloto controlado
- [ ] Aprovação ética (CEP, quando aplicável) e validação de LGPD.
- [ ] Piloto pequeno (ex.: 20 a 50 pessoas idosas + cuidadores) acompanhando:
  - taxa de adesão aos lembretes;
  - facilidade de uso e conclusão do tutorial;
  - latência e qualidade de compreensão de fala;
  - custo mensal por usuário ativo.

## Fase 4 — Endurecimento para parceria GOV
- [ ] Auditoria de segurança e acessibilidade.
- [ ] Painel web para cuidadores e equipes de saúde (UBS/ESF).
- [ ] Estudo de integração com padrões públicos (**FHIR / RNDS**, cadastro assistido via **Gov.br**).
- [ ] Apresentação dos resultados do piloto e código aberto a secretarias e órgãos públicos.
