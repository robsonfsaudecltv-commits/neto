# Acessibilidade 60+/80+ e Tutorial Lúdico de 5 Minutos

A tecnologia só melhora a qualidade de vida quando **dá prazer de usar** e não faz a pessoa sentir que "errou".

---

## Diretrizes de acessibilidade e UX

- **Pouquíssimos elementos na tela:** uma tela principal com botão grande de voz ("Falar com o Neto"), status simples ("Estou ouvindo" / "Falando") e botão discreto para repetir o tutorial ou pedir ajuda.
- **Legibilidade e contraste:** fonte grande e ajustável, alto contraste, ícones claros acompanhados de rótulo curto em português simples.
- **Tolerância a pausas e dicção:** muitos assistentes de voz interrompem pessoas idosas antes que terminem a frase. O detector de fim de fala deve permitir pausas mais longas.
- **Velocidade de voz ajustável:** padrão levemente mais pausado, com opção de falar mais devagar ou repetir a última frase.
- **Zero punição e zero jargão:** nunca exibir códigos de erro ou termos como "timeout", "token" ou "sync". Em falhas de rede, dizer algo acolhedor: *"A internet deu uma piscadinha. Pode tentar de novo daqui a pouquinho?"*
- **Privacidade audível:** permitir escolher se o Neto pode falar nomes de remédios em voz alta ou apenas avisar *"Está na hora do seu cuidado da manhã"*.

---

## Roteiro do tutorial lúdico (~5 minutos)

O tutorial não usa slides longos nem texto técnico: **o próprio Neto guia a conversa**, com ritmo leve e reforço positivo.

| Etapa | Duração | Ação da pessoa idosa | Objetivo |
|---|---|---|---|
| **1. Boas-vindas** | ~1 min | Ouvir o Neto e tocar no botão grande | Perder o medo de tocar na tela |
| **2. Dizer o nome** | ~1 min | Falar como gosta de ser chamada | Criar vínculo e testar o microfone |
| **3. Criar um lembrete real ou de brincadeira** | ~1 min | Ex.: *"Me lembra de beber água daqui a pouco"* | Sentir o poder prático do Neto |
| **4. Confirmar um lembrete** | ~1 min | Responder *"Tomei"* ou *"Já fiz"* | Aprender o ciclo de confirmação |
| **5. Encerramento comemorativo** | ~1 min | Ouvir um resumo leve e saber onde pedir ajuda | Sair confiante e com sensação de conquista |

O roteiro completo e auditável fica em [`packages/prompts/tutorial_5min.md`](../packages/prompts/tutorial_5min.md).

---

## Convite suave do WhatsApp para o App

O WhatsApp funciona desde o primeiro dia. O convite para instalar o app acontece **sem pressão**, após alguns dias de uso positivo, destacando benefícios concretos:
- *"No meu aplicativo a gente pode conversar sem precisar ficar segurando botão, e o alarme toca mesmo se a internet cair."*
- *"Leva só 5 minutinhos e eu mesmo te ensino passo a passo."*
