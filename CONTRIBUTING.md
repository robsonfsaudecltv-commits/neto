# Como contribuir com o Neto

Obrigado por querer ajudar a melhorar a qualidade de vida da pessoa idosa! O Neto é um projeto aberto sob licença Apache 2.0 e recebe contribuições de diferentes áreas — não só de programação.

---

## Frentes abertas para colaboração (ideal para equipes universitárias)

| Frente | Perfis sugeridos | Onde atuar |
|---|---|---|
| **Backend e WhatsApp** | Computação, Sistemas, Engenharia | `services/api/` |
| **App Mobile e Áudio** | Computação, Design, Engenharia | `apps/mobile/` |
| **IA, Voz e Prompts** | Ciência de Dados, IA, Letras, Psicologia | `packages/prompts/` |
| **Saúde e Segurança Clínica** | Medicina, Enfermagem, Farmácia, Fisioterapia, Gerontologia | `packages/prompts/` e `docs/seguranca-lgpd.md` |
| **UX, Acessibilidade e Tutorial** | Design, Terapia Ocupacional, Psicologia | `docs/acessibilidade-tutorial.md` |
| **LGPD, Ética e Governança** | Direito, Políticas Públicas | `docs/seguranca-lgpd.md` |

---

## Regras essenciais

1. **Nunca suba dados reais:** nada de nomes, telefones, receitas, áudios reais de idosos ou prontuários. Use apenas dados fictícios/sintéticos.
2. **Nunca suba segredos:** chaves de API, tokens e senhas ficam somente no arquivo `.env` local (ignorado pelo Git).
3. **Respeite os limites clínicos:** alterações em `packages/prompts/` que mexam com orientações de saúde devem ser revisadas com critério e documentadas no *Pull Request*.
4. **Linguagem simples e inclusiva:** tudo o que for falado ou mostrado ao idoso deve evitar jargões técnicos e frases longas.

---

## Fluxo de contribuição

1. Crie uma *issue* descrevendo a melhoria ou problema (ou escolha uma *issue* aberta).
2. Faça um *fork* e crie uma *branch* descritiva (ex.: `feat/lembrete-remedio`, `docs/roteiro-tutorial`).
3. Faça *commits* pequenos e claros em português ou inglês consistente.
4. Abra um *Pull Request* explicando o que mudou, por que mudou e como testar.
5. Aguarde revisão antes do *merge*.

---

## Código de conduta resumido

- Seja respeitoso, acolhedor e colaborativo — especialmente com quem está contribuindo pela primeira vez.
- Critiquem ideias e código, nunca pessoas.
- Mantenham o foco no impacto positivo, na segurança e na dignidade da pessoa idosa.
