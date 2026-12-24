# Plano de Animacoes - GusWorld

Status: escada enxuta por papel, decisao do lider de 23/12/2026; o resto entra depois como dado. Estetica: pixel art PixelLab, sprite canonico 180x180 (`docs/art/style-guide.md` §8), chibi, low top-down. Regra inquebravel: cada geracao reforca os tracos-assinatura canonicos do personagem (ver memoria feedback_reforcar_caracteristicas_canonicas_geracao).

## Matriz por papel (escada enxuta)

| Papel | Mapa | Luta | Especial |
|---|---|---|---|
| Party (7) | andar com 3 desenhos por direcao | 13 desenhos por membro | 8 desenhos (1 anim epica por membro) |
| Inimigo comum | 4 desenhos | 5 desenhos: parado 2, golpe 2, dor 1 | nao |
| Chefe | 4 desenhos | 13 desenhos | nao |
| NPC de cidade que anda | andar com 3 desenhos por direcao | nao | nao |
| Lore/conceito (~90) | parado, 1 desenho por direcao | nao | nao |

- **Derrota do inimigo:** efeito do motor, sem quadro proprio.
- **Corpo de inimigo:** um corpo rende 2 ou 3 especies por troca de cor e detalhe.
- **Personagem limpo:** nenhum quadro traz efeito pintado; o efeito e peca a parte, posta por cima pelo motor (`docs/art/style-guide.md` §11).
- **Volume:** o jogo inteiro fica entre 1.400 e 2.200 desenhos; perde suavidade, e a bancada de arte (`docs/art/style-guide.md` §16) diz onde ela faz falta.

## Direcoes por contexto
- **Mapa**: 4 direcoes cardeais, cada uma desenhada, sem espelhar; no deslocamento diagonal, a cardeal mais proxima (GW-26). Todo personagem que aparece no mapa.
- **Combate**: 1 direcao de batalha (frente/3-4). Party + inimigos.
- **Signature**: 1 anim epica. Ex: Gus = Dragon Victory (aura cyan->vermelho do dragao, `docs/art/style-guide.md` §4.6, + Vyrdragon); Caua = electric combo; etc.

## Splash de apresentacao (primeiro encontro)
Moldura tematica por faccao. Esquerda: nome completo + "apelido" + resumo da lore. Direita: o personagem de frente, respirando, sem giro (decisao do lider de 23/12/2026); nao custa desenho novo.

## Pipeline de geracao
- Novos: `create_character` (mode standard, 8 dir, 128, chibi, high detail, low top-down).
- Ja-feitos em 4 dir: `generate-8-rotations-v3` (REST v2) a partir do south (preserva o sprite, nao recria).
- Gus (image-based, REST v2): `animate-with-text-v3` por animacao (first_frame = rotacao + action descritiva).
- Animacoes MCP: `animate_character` (template) pros characters do MCP.
- Session limit ~70-80 geracoes/janela (reseta 4h America/Recife) -> rodar em ONDAS. Creditos: 2000/mes (folga).

## Ordem de execucao
1. **Primeira fatia**, na ordem de producao de `docs/design/primeira-fatia-jogavel.md` §5.5, cada imagem conferida pela ficha de 8 conferencias (`docs/art/style-guide.md` §14) e aprovada pelo lider.
2. Resto da party, na escada enxuta.
3. Inimigos do slice (quando o encontro for definido).
4. Lore (~90 secundarios): parado, 1 desenho por direcao.

---

**Última revisão:** 23/12/2026: escada enxuta por papel, apresentacao sem giro e sprite de 180x180, pelas decisoes de arte do lider de 23/12/2026.
