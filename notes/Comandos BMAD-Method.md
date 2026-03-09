
# Bmad-Method

## ⚙️ Opções opcionais (etapas que podem ser realizadas antes de um passo obrigatório)

| Ordem | Workflow | Código | Agente associado | Descrição curta |
|------|----------|--------|-------------------|-----------------|
| 1️⃣ | Sprint Status | /bmad-bmm-sprint-status | Bob – 🏃 Scrum Master | Resuma o status atual do sprint e indique o próximo caminho. |
| 2️⃣ | Quick Spec (anytime) | /bmad-bmm-quick-spec | Barry – 🚀 Quick Flow Solo Dev | Crie uma especificação rápida para pequenas alterações ou ajustes pontuais. |
| 3️⃣ | Document Project (anytime) | /bmad-bmm-document-project | Mary – 📊 Business Analyst | Gere documentação geral do projeto (caso queira registrar o que já foi construído). |

---

## ✅ Etapas obrigatórias (primeiro passo obrigatório a ser executado)

| Ordem | Workflow | Código | Agente associado | Descrição curta |
|------|----------|--------|-------------------|-----------------|
| 4️⃣ | Sprint Planning | /bmad-bmm-sprint-planning | Bob – 🏃 Scrum Master | Gere o plano de sprint (lista de histórias, prioridades e estimativas) que inicia a fase de implementação. |
| 5️⃣ | Create Story | /bmad-bmm-create-story | Bob – 🏃 Scrum Master | Escolha a próxima história do plano de sprint e prepare‑a para desenvolvimento. |
| 6️⃣ | Dev Story | /bmad-bmm-dev-story | Amelia – 💻 Developer Agent | Implemente a história, escreva código, testes unitários e execuções. |
| 7️⃣ | QA Automation Test | /bmad-bmm-qa-automate | Quinn – 🧪 QA Engineer | Gere ou execute testes automatizados (API/E2E) para validar a implementação. |
| 8️⃣ | Code Review | /bmad-bmm-code-review | Amelia – 💻 Developer Agent | Revise o código desenvolvido; se houver falhas, volte ao passo Dev Story para correções. |
| 9️⃣ | Retrospective (opcional ao final de um épico) | /bmad-bmm-retrospective | Bob – 🏃 Scrum Master | Reflita sobre o que foi feito, lições aprendidas e planeje melhorias para o próximo ciclo. 

---

## Agent

### Bmad‑Agent‑Bmm‑Dev

- **Descrição resumida**

  Create Mode – Story cycle: Execute story implementation tasks and tests then CR (Code Review) then back to DS (Dev Story) if fixes needed.”

- **Then ask “Dev about <tarefa>”**

  ```Dev about implementing the LLM service```

- **Atalhos**
  - **CS:** Create Story
  - **VS:** Validate Story
  - **DS:** Dev Story
  - **CR:** Code Review

---

## Recomendações práticas

| Etapa | Agente recomendado | Por quê |
|------|--------------------|---------|
| **Implementar novas features** (ex.: LLM service, streaming API) | Amelia 💻 Developer (/dev) | Tem suporte nativo ao workflow DS (Dev Story) e CR (Code Review). |
| **Pequenas correções ou ajustes de UI** | Barry 🚀 Quick‑Flow Solo Dev (/quick-flow-solo-dev) | Rápido, sem necessidade de replanejamento completo. |
| **Documentar arquitetura, endpoints, diagramas** | Paige 📚 Technical Writer (/tech-writer) | Gera documentação estruturada e padronizada (Markdown, Mermaid). |
| **Revisar/Completar PRD e questões de segurança** | John 📋 Product Manager (/pm) | Garante que a PRD esteja completa (inclui a seção Security pendente). |

---

