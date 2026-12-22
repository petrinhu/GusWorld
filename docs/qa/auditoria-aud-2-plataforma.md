# Auditoria AUD-2: matriz de plataforma (cap. 3 da AUDITORIAS.md)

Item: AUD-2 do TODO.md (linha 362). Status na leitura: ⏳ Pendente. Dependências: C4b1 a C4b5 e C5a a C5f.
Commit auditado: fc8bccca2eacb35e423cfa4bc394e1c17a5b4ec0 (branch onda-8).
Data da leitura: 22/12/2026.
Status deste relatório: leitura de arquivo e de API pública, mais a leitura dos jobs do Build pela thread principal (seção 9). Nenhum build foi executado.

## 1. Escopo

Confere o que o item pede: (a) matriz verde no commit; (b) todas as imagens em :latest; (c) nenhum suporte declarado por tabela emprestada, em especial CachyOS não coberto pelo job de Arch. Fora do escopo: conteúdo de docs/_secret/, docs/book/, docs/narrative/deep/stinger/ e tools/security/termos_proibidos.txt, não lidos nem citados.

## 2. Método

- Leitura de arquivo: TODO.md (linhas 349 a 362), AUDITORIAS.md (cap. 3), GODS_LAWS.md (GW-09, linhas 110 a 114; GW-20, linhas 174 a 176), .github/workflows/build.yml, .github/workflows/cve.yml (matriz de imagens), tools/ci/env/cachyos.sh e tools/ci/env/arch.sh.
- Busca por imagens e runners em todos os workflows.
- Busca por texto de suporte declarado em docs/qa (sem resultado).
- Conclusão de CI: API pública de runs do head e, depois, `gh api` dos jobs do run do Build (seção 9).

## 3. Achados

| ID | Severidade | Descrição | Evidência | Recomendação | Estado Auditado |
|---|---|---|---|---|---|
| AUD2-01 | IMPORTANTE | Não há verde comprovado no head. Na leitura, nenhum run do head tinha conclusão registrada: a fila de CI estava cheia por pushes seguidos. Como o item exige matriz verde, ele não fecha com evidência ausente. Não é defeito de código. | API runs?head_sha=fc8bccc, total_count 10, sem conclusion nos runs lidos. Matriz do Build em .github/workflows/build.yml:35-99. | Depois que a fila esvaziar, reler a conclusão de cada uma das nove entradas da matriz com `gh api repos/petrinhu/GusWorld/actions/runs/<id>/jobs` e registrar nome e conclusão. | em aberto (aguarda CI) |
| AUD2-02 | MENOR | Contagem divergente no próprio item. O TODO (linha 362) diz "matriz das cinco entradas verde". A matriz real tem nove entradas em cinco plataformas: Fedora, Ubuntu, Arch e CachyOS (GCC e Clang cada) e Windows (MSVC). AUDITORIAS.md cap. 3 (linhas 42 a 45) e GW-09 (linha 114) dizem nove entradas. Quem contar "cinco" pode dar a matriz por completa com quatro entradas verdes. | TODO.md:362; build.yml:37-99; AUDITORIAS.md:44. | Corrigir a descrição do AUD-2 para "nove entradas em cinco plataformas", por commit com o ID AUD-2, com a aprovação do líder. | ok (texto a corrigir) |

Não há achado CRÍTICO.

## 4. O que está em ordem

- Imagens só em :latest: fedora:latest, ubuntu:latest, archlinux:latest e cachyos/cachyos:latest (build.yml:40, 47, 54, 61, 68, 75, 82, 89). O cve.yml repete o padrão (cve.yml:135, 142, 149, 156). Nenhuma tag versionada ou digest nos workflows. Runners ubuntu-latest e windows-latest.
- CachyOS não é Arch renomeado: imagem própria (build.yml:82, 89), slug próprio e script próprio tools/ci/env/cachyos.sh, que se declara "its own target, not a renamed Arch" (cachyos.sh:8). O Arch usa tools/ci/env/arch.sh (arch.sh:16), que não é reutilizado. Isso atende o alerta da GW-09.
- Build por entrada com verificação de HEAD igual a GITHUB_SHA (build.yml:126 a 141), para impedir que um tarball passe como clone.
- Piso do CMake 4.1 e contagem de testes registrados com zero reprovando (build.yml:146, 147 e 163).
- Itens de origem C4b1 a C4b5 (TODO.md:349 a 353) estão ✅. Dos dependentes, C5b a C5f (linhas 355 a 359) estão ✅. C5a não foi lida.
- Nenhuma plataforma declarada suportada com base em outra. Busca em docs/qa e tools/ci sem resultado; ela não cobre o resto da documentação.

## 5. Limites

- A leitura inicial foi feita sem shell; as conclusões de CI da primeira leitura vieram de consulta de página e a décima entrada não foi confirmada. A seção 9 traz a leitura por `gh api`.
- C5a não foi conferida no TODO.
- A busca de declaração de suporte ficou limitada a docs/qa e tools/ci, para não abrir as pastas proibidas.
- O CI do head muda com o tempo: o que consta aqui é a leitura de 22/12/2026.

## 6. Recomendações

1. Não marcar AUD-2 como ✅ por leitura. Manter pendente até a matriz do Build do head ter conclusão success nas nove entradas, lida pela API.
2. Se alguma entrada falhar, abrir achado com o nome do job e o log.
3. Corrigir a contagem no TODO (AUD2-02), com a aprovação do líder.
4. Não abrir nova rodada de auditoria: a correção verifica-se no CI.

## 7. Veredito

AUD-2 não fecha nesta leitura. A estrutura da matriz está conforme: nove entradas em cinco plataformas, tudo em :latest, CachyOS com job e script próprios. Falta a evidência de verde no head fc8bccc.

Contagem: CRÍTICO 0; IMPORTANTE 1 (AUD2-01); MENOR 1 (AUD2-02).

## 9. Leitura dos jobs do Build (thread principal, 22/12/2026)

Run do Build do commit fc8bccc, lido com `gh api .../actions/runs/51172963825/jobs`: Windows (MSVC) concluído com sucesso; as outras oito entradas (Fedora GCC e Clang, Ubuntu GCC e Clang, Arch GCC e Clang, CachyOS GCC e Clang) ainda em fila, sem conclusão. A matriz não pode ser dada por verde nesta leitura.

## Adendo de 22/12/2026

Releitura do CI feita pela thread principal, só leitura. Nada acima foi editado.

- AUD2-01: FECHADO. Run 51172963825 do workflow Build, head fc8bccc (ancestral de onda-8). Lido com `gh api repos/petrinhu/GusWorld/actions/runs/51172963825/jobs`: as nove entradas da matriz concluíram com `success` (Fedora, Ubuntu, Arch e CachyOS em GCC e Clang; Windows em MSVC).
- AUD2-02: ABERTO. A correção de TODO.md:362 ("cinco entradas" para "nove entradas em cinco plataformas") aguarda a aprovação do líder. Nada foi alterado no TODO.md.
- Veredito: a pendência de AUD-2 restante é só o AUD2-02. A seção 7 descreve a leitura anterior, de antes do verde.
