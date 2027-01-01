# resources/translations, formato + workflow editorial canon

> **Status:** Canônico. F2-S.11 setup.
>
> **Locales:** `pt_br` (dev primário, sempre completo) e `en_intl` (alvo da própria 1.0, corte `C-09` alterado pelo líder em 25/08/2026, `GODS_LAWS.md` GW-29). Medido em 23/12/2026 com os comandos da seção "Validação": os dois catálogos têm as mesmas 362 chaves; `pt_br` tem as 362 preenchidas, e `en_intl` tem 357 preenchidas e 5 vazias, todas falas do Gus, cujo inglês espera a aprovação do líder (`GODS_LAWS.md` GW-37; [`guia-de-estilo.md`](guia-de-estilo.md) §1) e que até lá caem para o português (`docs/tech/contrato-i18n.md` §3.2). O inglês que falta é trabalho dos itens `D19a` e `D19b` da tabela de pendências.
>
> **Idiomas futuros:** só espanhol, francês, italiano e alemão, os latinos que a fonte do jogo desenha (decisão do líder de 23/12/2026; `docs/tech/contrato-i18n.md` §2.1). Nenhum tem catálogo ainda, e o identificador de cada um espera a decisão do líder.
>
> **Loader:** ainda não implementado. Nasce em `domain/i18n/`, com o parser do `docs/tech/contrato-i18n.md` §6.2, e lê o formato que o item `B9` desenhar.
>
> **Regra e estilo:** a regra de locale, fallback, chave, placeholder e limite de caixa é o `docs/tech/contrato-i18n.md`, que vence este manual onde os dois divergirem (§9 do contrato). Como o texto se escreve em cada idioma, com o glossário e a tabela de nomes, está no [`guia-de-estilo.md`](guia-de-estilo.md) desta pasta.

---

## Formato canon

```markdown
## CHAVE_NOME_UPPER_SNAKE
Valor da chave. Pode ter
múltiplas linhas até a próxima ## .

## OUTRA_CHAVE
Outro valor.

## DIALOGUE_GUS_INTRO_001
Bloco de diálogo longo.
Várias linhas preservadas.
Quebras de linha respeitadas.
```

### Regras

1. **Chave inicia com `## ` exato** (dois `#` + espaço + nome). Sem espaço extra.
2. **Chave em UPPER_SNAKE_CASE** sempre. Até o lint automático existir, o comando de linha fora do formato, na seção "Validação", acusa a chave que foge da regra.
3. **Valor coleta até próxima `## `** ou EOF. Trim de whitespace nas pontas.
4. **Linhas com 1 `#` ou 3+ `###` são ignoradas** (servem como organização visual do arquivo).
5. **Linhas em branco entre chaves são ignoradas.**
6. **Interpolação:** a parte variável vai entre chaves, dentro do valor, pela regra do `docs/tech/contrato-i18n.md` §6: chave nova com número ou gênero usa placeholder nomeado (`{count}`) e a sintaxe ICU de plural e `select` (§6.2); as chaves já publicadas mantêm a posição (`{0}`, `{1}`, ...) até migrarem (§6.3). Quem resolve é o loader, ainda não implementado.

---

## Organização por seções (convenção)

Cada arquivo locale tem seções `## §N. Título` (1 `#` = comentário organizacional, não chave).

Seções canon:

| §N | Domínio | Exemplos |
|---|---|---|
| §1 | Menu principal | `MENU_START_GAME`, `MENU_QUIT` |
| §2 | Settings | `SETTINGS_VIDEO`, `SETTINGS_AUDIO` |
| §3 | Acessibilidade | `A11Y_REMAP_CONTROLS`, `A11Y_REDUCE_MOTION` |
| §4 | Save/Load | `SAVE_SUCCESS`, `LOAD_FAILED` |
| §5 | HUD + combate | `HUD_HP_LABEL`, `COMBAT_VICTORY` |
| §6 | Dialogue | `DIALOGUE_GUS_INTRO_001` (id-based por arco) |
| §7 | Errors + system | `ERROR_GENERIC`, `INFO_AUTOSAVE` |

Expandir seções conforme arcos: `§8 Items`, `§9 Quests`, `§10 In-world docs`, etc.

---

## Naming convention

| Prefix | Domínio | Exemplo |
|---|---|---|
| `MENU_` | Texto de menu principal | `MENU_START_GAME` |
| `SETTINGS_` | Settings UI | `SETTINGS_VIDEO` |
| `A11Y_` | Acessibilidade | `A11Y_REMAP_KEYBOARD` |
| `SAVE_` | Save system | `SAVE_SUCCESS` |
| `LOAD_` | Load system | `LOAD_FAILED` |
| `HUD_` | HUD elements | `HUD_HP_LABEL` |
| `COMBAT_` | Combate turn-based | `COMBAT_VICTORY` |
| `DIALOGUE_<ARC>_<ID>` | Dialogue por arco | `DIALOGUE_GUS_INTRO_001` |
| `ERROR_` | Mensagens de erro | `ERROR_FILE_NOT_FOUND` |
| `INFO_` | Mensagens informativas | `INFO_AUTOSAVE` |
| `ITEM_<NAME>` | Items inventário (futuro) | `ITEM_TAVUS_DRIVE` |
| `QUEST_<NAME>_<KEY>` | Quests | `QUEST_PELICANO_TITLE` |
| `LORE_<DOC>_<KEY>` | In-world docs lore | `LORE_PACTO_SENSORIAL_PARAGRAPH_03` |

---

## Workflow editorial

### Adicionar nova chave (dev pt-br)

1. Editar `pt_br.md`, adicionar `## NOVA_CHAVE` + valor em seção apropriada.
2. **MUST** adicionar mesma chave em `en_intl.md` com valor **vazio** (paridade estrutural).
3. Conferir a paridade com o comando da seção "Validação": a saída vazia diz que os dois catálogos têm os mesmos nomes.
4. No código, o texto entra só pela chave, nunca como literal (`GODS_LAWS.md` GW-39).

### Tradução en_intl, antes do lançamento (corte `C-09` alterado em 25/08/2026)

1. Sweep completo de `en_intl.md`, preencher valores em inglês americano informal (`GODS_LAWS.md` GW-45), pelas regras do [`guia-de-estilo.md`](guia-de-estilo.md) §3.
2. Validar paridade: toda chave em pt_br MUST existir em en_intl com valor não-vazio.
3. Audit cultural: gírias regionais, expressões idiomáticas, ajustes Brasil → Internacional.
4. Test in-game: trocar locale via debug menu, ver overflow de texto em UI.

### Novo idioma (futuro: só espanhol, francês, italiano ou alemão)

1. Criar o catálogo do idioma copiando a estrutura de `en_intl.md` (vazia), com o identificador que o líder decidir (`docs/tech/contrato-i18n.md` §2.1).
2. Traduzir progressivamente.
3. Registrar o idioma no registro de locales, que é dado e não código; o tratamento especial do idioma, como o plural e o fallback, vai nos campos desse registro (`docs/tech/contrato-i18n.md` §2.2).
4. A tela de idioma (`SETTINGS_LANGUAGE`) passa a mostrar o idioma sozinha, porque a lista vem do registro; nada se acrescenta à mão no menu (`docs/tech/contrato-i18n.md` §3.1).

---

## Anti-patterns proibidos

- ❌ Texto do jogador escrito como literal no código: sempre por chave (`GODS_LAWS.md` GW-39).
- ❌ Adicionar key em pt_br sem placeholder em en_intl.
- ❌ Chaves duplicadas (o comando da seção "Validação" as acusa).
- ❌ Chaves em camelCase / snake_case / kebab-case (sempre UPPER_SNAKE_CASE).
- ❌ Interpolação via `%` ou f-string. Usar a parte variável entre chaves, no valor (regra 6).
- ❌ Lore textos longos escritos no código. Mover pra `LORE_*` keys.

---

## Validação

### Manual (G1)

Rode os comandos na pasta `resources/translations/`. Cada um imprime o resultado: leia o valor impresso, e não só o código de saída.

Chaves, preenchidas e vazias, em cada catálogo. A conta trata como separador as linhas `---` e `>` que os catálogos usam entre seções.

```bash
for f in pt_br.md en_intl.md; do
  awk '/^## / {if (k) n[v > 0]++; k = /^## [A-Z][A-Z0-9_]*[[:space:]]*$/; v = 0; next}
       k && NF && !/^(#|---|>)/ {v++}
       END {if (k) n[v > 0]++; print FILENAME ": " n[1] + n[0] " chaves, " n[1] + 0 " preenchidas, " n[0] + 0 " vazias"}' "$f"
done
```

Paridade de nomes. Saída vazia: os dois catálogos têm os mesmos nomes.

```bash
diff <(awk '/^## [A-Z][A-Z0-9_]*[[:space:]]*$/ {print $2}' pt_br.md | sort) \
     <(awk '/^## [A-Z][A-Z0-9_]*[[:space:]]*$/ {print $2}' en_intl.md | sort)
```

Chave duplicada. Saída vazia: nenhuma.

```bash
awk '/^## [A-Z][A-Z0-9_]*[[:space:]]*$/ {print FILENAME, $2}' pt_br.md en_intl.md | sort | uniq -d
```

Linha `## ` fora do formato, que os comandos acima não contam como chave. Saída vazia: toda linha `## ` é seção (`## §N. Título`) ou chave em UPPER_SNAKE_CASE.

```bash
awk '/^## / && !/^## (§|[A-Z][A-Z0-9_]*[[:space:]]*$)/ {print FILENAME ":" FNR ": " $0}' pt_br.md en_intl.md
```

No jogo, valor vazio cai para o português, e chave que não existe em catálogo nenhum aparece crua na tela, com diagnóstico alto no log e assert em build de debug (`docs/tech/contrato-i18n.md` §3).

### Automatizada (futuro F2-CI.X)

- Job CI valida paridade estrutural (toda chave pt_br MUST existir em en_intl).
- Lint key naming convention (UPPER_SNAKE_CASE).
- Detecta chaves órfãs (key existe mas nunca usada em código via grep).

---

## Cross-refs

- `docs/tech/contrato-i18n.md` (a regra: locale, fallback, chave, placeholder, limite de caixa e caracteres)
- [`guia-de-estilo.md`](guia-de-estilo.md) (como o texto se escreve em cada idioma, com o glossário e a tabela de nomes)
- `GODS_LAWS.md` GW-39 (texto do jogador só por chave, nunca literal no código) e GW-45 (fala brasileira informal e inglês americano informal)
- `CONTRACT.md` §6 (acessibilidade D1, subtitles + closed captions)
- Memo: `project_i18n_canonico` (decisão dev pt-br + en-intl na própria 1.0, corte `C-09` alterado pelo líder em 25/08/2026)
