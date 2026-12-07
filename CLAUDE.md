# Horários colaboradoras — app PWA dos telemóveis (horários, trocas de turno, férias)

**Para continuar o trabalho, ler primeiro `APP DE HORARIOS NO TERMINAL DE DADOS.md` (documento completo, fora do Git).**

Gerida pelo **Terminal de Dados** (projeto `meu\tabacarias\Tabacarias terminal de extração dados zonsoft`):
- Apps › **App de horários** (`funcionarias/painel_app_horarios.py`): importar o Excel, 1.ª semana da rotação, receber pedidos, publicar, ligar telemóveis.
- Funcionárias › **Horários** (ver/alterar dias) e › **Férias e faltas** (as férias são uma lista só, a tabela `ausencia` da `funcionarias.db`).
- Lógica e formato dos dados: `funcionarias/fhorarios.py` (cabeçalho). Notas: `funcionarias/CLAUDE.md`.

## Circuito
- `data.js` é **gerado pelo Terminal** (não editar à mão; `build_data.py` está obsoleto): rotação + `alteracoes` + `ferias` + `aplicados` + `pedidos`.
- Esta pasta é o clone do repositório **público** `tabacariasdistricom/horarios-colaboradoras` (GitHub Pages:
  https://tabacariasdistricom.github.io/horarios-colaboradoras/). O Excel fica fora do Git (`.gitignore`).
- Alterações nos telemóveis = **pedidos** (1 JSON em `pedidos/AAAA-MM/<id>.json`) no repositório **privado** `tabacariasdistricom/horarios-pedidos`,
  pela API do GitHub com uma chave fine-grained (só esse repositório, Contents read/write) guardada em `localStorage` (`hor_chave`), que chega pelo
  link `...#chave=...`. Os telemóveis leem os pedidos uns dos outros (de 2 em 2 min e ao voltar à app); o Terminal aplica-os ao receber/publicar.
- Sem chave a app é só de consulta. A 1.ª semana da rotação vem do Terminal (já não se escolhe no telemóvel).
- `sw.js`: rede primeiro, só a mesma origem (a API do GitHub nunca vai para a cache); a `C = 'horarios-vN'` sobe a cada publicação.
- Decisão do utilizador (2026-12-07): nomes e horários não são informação delicada, podem estar no repositório público; os pedidos entram sem aprovação.
