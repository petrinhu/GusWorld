# Auditoria AUD-6: portões de qualidade da GW-19, com foco no portão 5 (segurança)

Item: AUD-6 do TODO.md (linha 360). Dependências C5a a C5f: todas ✅.
Commit auditado: ad27f52981fb256180b8b83c1afd00a604dbe12d (branch onda-8).
Data da leitura: 22/12/2026.
Status deste relatório: leitura de conteúdo e de API pública, mais as execuções locais da seção 9. Nenhum build, teste de janela ou escrita de git foi executado.

## 1. Escopo

Confere os cinco portões da GW-19 (AUDITORIAS.md, cap. 1): (1) zero aviso com -Werror; (2) ASan e UBSan; (3) clang-tidy e cppcheck; (4) gitleaks, com histórico; (5) gate de mensagem de commit, com as metades (a) CI e (b) gancho local. Ponteiros: AUDITORIAS.md cap. 1, GODS_LAWS.md GW-19 (linhas 158 a 172), GW-25 (linhas 202 a 213) e GW-28 (linhas 225 a 227).

Fora do escopo: conteúdo dos termos proibidos, dos caminhos cifrados e de docs/_secret/, docs/book/ e docs/narrative/deep/stinger/. Não foram lidos nem citados.

## 2. Método

- Leitura de arquivos: workflows em .github/workflows/, scripts em tools/security/, tools/git-hooks/, tools/ci/local/ e tools/ci/commit_gate/, e os ganchos em .git/hooks/ e ~/.claude/githooks/.
- Conclusões de CI do commit auditado por API pública de leitura (runs?head_sha=ad27f52981fb256180b8b83c1afd00a604dbe12d, total_count 10; jobs do run 51169193878, Mensagem de commit).
- Configuração de git lida por arquivo: .git/config, ~/.gitconfig:8, .gitattributes.
- Execuções locais da seção 9, feitas pela thread principal.

## 3. Achados

| ID | Severidade | Descrição | Evidência | Recomendação | Estado Auditado |
|---|---|---|---|---|---|
| AUD6-01 | IMPORTANTE | A metade (b) do portão 5 (gancho instalado no clone) só roda por ação manual. Nenhum workflow chama check_hook.sh; ele aparece apenas em tools/ci/local/mirror.sh, que é um espelho local. Sem CI, não há rastro automático de que o gancho está presente e executável. | Nenhum resultado de check_hook em .github/workflows/. tools/ci/local/check_hook.sh:1-8 (cabeçalho: "run on the real clone") e tools/ci/local/mirror.sh:23-24, 247. TODO.md linha 363 (C7) declara o mesmo limite. | Registrar a saída da execução da seção 9 e decidir pelo líder se a metade (b) ganha gatilho automático local (pre-push), sem criar portão de fachada no servidor. | em aberto (decisão do líder) |
| AUD6-02 | IMPORTANTE | Portão 1 (Build com -Werror) sem run concluído no commit auditado, na hora da leitura. O run 51169193862 (Build) estava em fila. | API: runs?head_sha=ad27f52..., entrada "Build", status queued. Gate -Werror: build.yml:149-153. Notificações posteriores do canal de CI informaram sucesso do workflow Build em runs mais novos. | Reler a conclusão do run Build do commit auditado antes de fechar o item. | em aberto (reler) |
| AUD6-03 | MENOR | Escape por variável de ambiente GUSWORLD_COMMIT_GATE_OVERRIDE. Com a lista de termos indisponível, o gate deixa passar o commit com aviso, sem checar a mensagem. É visível (imprime AVISO) e declarado na docstring. Não é falha, mas reduz a garantia do gate quando a variável está definida. | tools/security/commit_gate.py:221-233 (ramo com override, retorno 0 sem verificação) e :253-261 (override com achado, retorno 0). | Manter visível. Registrar que o uso é exceção do líder. | ok (declarado) |

Nota: não há achado CRÍTICO. Ausência de achado não é prova de ausência de problema nos pontos não executados (seção 5).

## 4. O que está em ordem

Portões de CI no commit auditado (API pública, lidos em 22/12/2026):
- Portão 2 (sanitizadores): run 51169194058 "Sanitizadores", success.
- Portão 3 (análise estática): run 51169194113 "Análise estática" (cppcheck), success; run 51169193883 "Análise estática com clang-tidy", success.
- Portão 4 (segredo com histórico): run 51169193859 "Segredo no histórico", success.
- Portão 5, metade (a): run 51169193878 "Mensagem de commit", success. Job único com 11 passos, todos success. O passo de prova vermelha altera uma cópia extraída de git archive, nunca o arquivo rastreado, e confirma que o original segue intacto (commit-gate.yml:76-96).
- Outros workflows: LEI ZERO (51169193861), Camadas (51169193879) e Formatação (51169194166), todos success.

Portão 5, metade (b), conferido por conteúdo:
- .git/hooks/commit-msg existe e tem o mesmo conteúdo de tools/git-hooks/commit-msg (48 linhas, idênticos), delegando a tools/security/commit_gate.py. .git/hooks/pre-commit existe (LEI ZERO).
- Há core.hooksPath global (~/.gitconfig:8 aponta para /home/petrus/.claude/githooks). O .git/config do repositório não o sobrescreve. O gancho global /home/petrus/.claude/githooks/commit-msg chama _chain.sh, que faz exec no gancho local somente se ele for executável (_chain.sh:28-32). O gancho local não é sombreado.
- A chave git-crypt existe por nome (.git/git-crypt/keys/default). Nada além disso foi lido.
- Os termos (tools/security/termos_proibidos.txt) estão no .gitattributes como cifrados (.gitattributes:12). Quando a lista não é legível, commit_gate.py bloqueia (commit_gate.py:223-245), que é a falha fechada que a GW-19 exige.
- docs/security/commit-gate.md existe.

## 5. Limites desta auditoria (não verificado)

- Varredura de histórico por termo sensível: não executada, porque a lista de termos é cifrada e não pode ser lida por agente. Comando para o líder, com -i e os termos dele: `git log --all -p | grep -ci <termo>`. Não usar git grep.
- Cobertura real da lista de termos pelas quatro classes (GW-25, AUDITORIAS.md:24): comprovada só pelo fixture de teste, não pela lista real.
- Conclusão do run Build do commit auditado (AUD6-02).

## 6. Recomendações

1. Reler a conclusão do run Build do commit auditado e fechar AUD6-02.
2. Decidir pelo líder se a metade (b) ganha gatilho automático local, sem portão de fachada no servidor (AUD6-01).
3. Manter AUD-6 como pendente de verificação até os passos 1 e 2. Não marcar ✅ por leitura.
4. Não abrir nova rodada de auditoria. Correção de achado verifica-se no CI, conforme o manual.

## 7. Veredito

Portão 5: PARCIAL. Metade (a) verde no commit auditado. Metade (b) com desenho correto, conteúdo conferido e execução local aprovada (seção 9). Portão 1 sem conclusão registrada no commit auditado na hora da leitura. AUD-6 permanece pendente de verificação.

## 9. Execuções locais (thread principal, 22/12/2026)

- `test -x .git/hooks/commit-msg` e `test -x .git/hooks/pre-commit`: ambos executáveis.
- `python3 -I tools/security/test_commit_gate.py`: 21 testes, OK.
- `bash tools/ci/local/check_hook.sh .`: HOOK CHECK PASSED; a cadeia chegou aos ganchos commit-msg e pre-commit do repositório por core.hooksPath.
- `gh api` do commit na hora da execução (head 2d1d004): os dez workflows estavam em fila, sem conclusão. Isso não fecha o AUD6-02, que trata do commit auditado.
