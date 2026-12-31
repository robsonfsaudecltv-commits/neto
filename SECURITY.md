# Política de Segurança e Dados — Neto

A confiança de pessoas idosas, familiares e órgãos públicos depende de rigor em segurança e privacidade desde o primeiro dia.

---

## Dados proibidos no repositório

Por ser um repositório público, **é estritamente proibido versionar**:

- Chaves de API, tokens, senhas ou certificados privados (`.env`, `*.pem`, `*.key`, etc.).
- Dados pessoais ou sensíveis reais (nome completo, CPF, telefone, endereço, histórico de saúde, medicamentos reais, gravações de voz reais).
- Capturas de tela ou logs contendo conversas reais.

Para testes, utilize **exclusivamente dados fictícios**.

---

## Reporte de vulnerabilidades

Se você encontrar uma falha de segurança, exposição de dados ou comportamento perigoso na IA (por exemplo, orientação médica inadequada):

1. **Não publique** detalhes exploráveis em *issues* abertas antes da correção.
2. Enquanto o projeto estiver em fase inicial, entre em contato diretamente com os mantenedores por canal privado (defina um e-mail dedicado de segurança antes de iniciar pilotos reais, ex.: `seguranca@...`).
3. Inclua, se possível: descrição do problema, passos para reproduzir e impacto estimado.

---

## Segurança clínica e escalonamento

- O Neto **não** deve responder recomendando diagnóstico, troca de remédio ou alteração de dosagem.
- Relatos de emergência (queda, dor no peito, falta de ar, confusão súbita) devem orientar busca imediata de ajuda humana (ex.: **SAMU 192**, familiar/cuidador configurado) e acionar o fluxo de alerta definido no ambiente de produção.
- Antes de qualquer piloto com pessoas reais, é obrigatório revisar controles de criptografia, consentimento (LGPD) e aprovação ética aplicável (ex.: CEP em contexto universitário).
