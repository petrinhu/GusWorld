# DEPLOY_CHECKLIST.md - Checklist de Release Irreversível do GusWorld

> **Não há banco de dados, servidor, ambiente de produção, blue-green ou canary neste projeto.** LEI ZERO do `GODS_LAWS.md`: o jogo liga só no GlintFx e no sistema operacional, e roda inteiro na máquina do jogador. O que é **irreversível** aqui é **publicar** (criar tag, publicar release pública, abrir a página da loja, publicar a demonstração), **pagar** a taxa da loja, que não tem reembolso, ou quebrar compatibilidade de save. Este checklist substitui o deploy de serviço web pelo equivalente real deste projeto. Hub: `Standards.md`.

> Antes de executar qualquer operação marcada como irreversível, percorra **todos** os itens abaixo.

---

## FASE 0 - Classificação da mudança

- Quebra de compatibilidade de save sentida pelo jogador (sobe o componente **A** da versão, GW-23)
- Mudança no formato do envelope binário de save, configuração, mapa ou catálogo (GW-25) sem caminho de migração
- Criação de tag e publicação de release pública
- Cadastro na loja e pagamento da taxa da loja, que não tem reembolso; o gasto é do líder, no momento dele (GW-11), e o valor está em `docs/folha-de-custos.md`
- Abertura da página da loja e publicação da demonstração, no mesmo dia, só depois de a missão de abertura ser aceita pelos três testadores (decisão do líder de 23/12/2026)
- Merge em `main`, push ao remoto público, ou qualquer ação visível em remoto: exige **autorização explícita do líder naquele contexto**, sempre - aprovação anterior não vale para sempre

---

## FASE 1 - Pré-condições de qualidade (antes de tocar em tag)

- CI verde nas **nove entradas** da matriz do workflow `Build`, que cobrem **cinco plataformas** (GW-09, GW-20): Fedora, Ubuntu, Arch, CachyOS e Windows, todas em `:latest`. O Fedora segue `fedora:latest` por decisão do líder ("Manter :latest e medir"). A versão medida é a que sai no log do run do SHA que recebe a tag (`VERSION_ID`). A branch push runs only Fedora (GCC); a wave pushed without a pull request closes with `gh workflow run build.yml --ref <branch> -f modo=completo`, and the closing commit never carries `[skip ci]`, which also skips the secret and privacy gates
- Os **cinco portões** da GW-19 fechados: zero aviso de compilação (`-Werror`), ASan e UBSan em build separado, `clang-tidy`/`cppcheck` no CI, `gitleaks` no histórico completo (modo `git`). Limite declarado: o histórico inclui tudo o que está rastreado; o que fica fora do git não chega ao repositório público e este gate não o varre. O limite também está escrito no workflow `gitleaks.yml`. Busca manual de termo: `git log --all -p | grep -ci <termo>`, com `-i`, e o **gate de mensagem de commit** (`tools/security/commit_gate.py`) instalado e com o teste próprio verde (`python3 tools/security/test_commit_gate.py`)
- **Sexto portão, fora dos cinco da GW-19:** CVE do ambiente de build (TST-3a to TST-3d), covering Fedora, Ubuntu, Arch and CachyOS, workflow `Portão de CVE` (`cve.yml`). Barra só CVE crítica com correção publicada, com grype `0.122.1` e SHA-256 fixo. Ubuntu is also scanned with trivy, and Windows has no coverage. The gate runs on every tag, on a push to `main` that changes code, build or CI, once a day on the default branch and by hand; on a work branch or a pull request it runs only when an image or the scan changes (called by `build.yml`)
- ⚠️ O quinto portão é **gancho local**, não etapa de CI: ele roda na máquina de quem commita. Um clone sem `tools/git-hooks/install.py` executado **não tem o portão**, e o CI verde não prova o contrário. Antes de taggear, confirme que o gancho está instalado no clone de onde a tag vai sair
- Suíte de **replay determinístico** (GW-17: mesma semente + mesma lista de comandos reproduz o mesmo estado final): **não aplicável enquanto não houver domínio com comando e evento** (a suíte nasce com a onda do núcleo `D1`, em `TODO.md`)
- Marcação REUSE/SPDX íntegra em todo arquivo tocado (GW-08)
- `resources/livros/` e `resources/glb/` seguem fora do git; Git LFS íntegro no restante do binário pesado (GW-15)

---

## FASE 2 - Validação de compatibilidade

- Se a mudança quebra o formato de save: aviso explícito nas release notes, e o componente **A** da versão sobe (GW-23)
- Se não quebra: componente **B** (recurso novo, compatível para trás) ou **C** (correção, sem recurso novo e sem quebra), conforme a tabela da GW-23
- Quando a fatia toca save, configuração, mapa ou catálogo: o `internal-auditor` confirma que `AUDITORIAS.md` cobre a mudança antes de seguir

---

## FASE 3 - Aprovação e publicação (passo irreversível)

- **Aval explícito do líder no contexto**, tanto para a tag quanto para a release: a GW-23 fixa o formato da versão, mas não autoriza taggear por si só
- Tag no formato **`vA.B.C.D`**, componente certo conforme a Fase 2
- Release notes agrupadas por tema, escritas para o jogador (destaques, corrigido, quebra de compatibilidade), nunca changelog cru de commit

---

## FASE 4 - Pós-publicação

- Confirmar a tag no remoto por `git ls-remote <url> <tag>` - **nunca só pela mensagem do `git push`**, que já mentiu antes em cenário de remoto duplo
- **Nenhuma reescrita de tag já publicada.** Erro grave descoberto depois vira tag corretiva nova, nunca `--force` sobre a já publicada
- Registro no `TODO.md` do que mudou, quando, e quem aprovou (o líder, com timestamp real, GW-12)
