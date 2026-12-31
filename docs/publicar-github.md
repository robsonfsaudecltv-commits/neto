# Como Publicar o Neto no GitHub (passo a passo)

Tudo já está preparado localmente em `/home/robson/Downloads/neto`. Assim que você instalar o **Git**, basta seguir os comandos abaixo.

---

## 1. Instalar o Git (se ainda não estiver instalado)

No Linux (Debian/Ubuntu):
```bash
sudo apt update && sudo apt install git -y
```

Configure seu nome e e-mail (usados nos commits):
```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu-email@exemplo.com"
```

---

## 2. Criar o repositório vazio no GitHub

1. Acesse `https://github.com/new`.
2. **Repository name:** `neto`
3. **Visibility:** `Public`
4. **Não marque** *Add a README*, *.gitignore* nem *license* (todos já existem nesta pasta).
5. Clique em **Create repository** e copie a URL do repositório (ex.: `https://github.com/SEU-USUARIO/neto.git`).

---

## 3. Inicializar o Git e enviar os arquivos

```bash
cd /home/robson/Downloads/neto
git init -b main
git status                  # confira se NÃO aparece nenhum .env ou dado pessoal
git add .
git commit -m "chore: estrutura inicial, docs, guardrails e simulador do Neto"
git remote add origin https://github.com/SEU-USUARIO/neto.git
git push -u origin main
```

---

## 4. Configurações recomendadas logo após publicar

Na aba **Settings** do repositório no GitHub:
- **Code security:** ativar *Secret scanning* e *Push protection*.
- **Branches:** adicionar regra de proteção na branch `main` exigindo *Pull Request* e CI verde antes do merge.
- **About:** adicionar descrição curta e tópicos (`govtech`, `healthtech`, `acessibilidade`, `fastapi`, `whatsapp`, `open-source`).
- **E-mail de segurança:** substituir o placeholder em `SECURITY.md` por um canal real antes de iniciar pilotos.
- **Revisão jurídica opcional:** antes de formalizar parceria com órgão público, comparar o arquivo `LICENSE` com o texto oficial em `https://www.apache.org/licenses/LICENSE-2.0.txt`.
