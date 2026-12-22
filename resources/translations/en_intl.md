# en_intl.md, international English translations

> Locale fallback international. **VALUES sendo preenchidos para a própria 1.0** (canon: dev em pt-br, en-intl entra no lançamento; corte `C-09` alterado pelo líder em 25/08/2026, `GODS_LAWS.md` GW-29; ver `docs/tech/contrato-i18n.md`).
>
> Paridade estrutural com pt_br.md obrigatória: toda key em pt_br.md MUST existir aqui (valor vazio aceito durante G1).
>
> Formato: `## CHAVE_UPPER_SNAKE` + valor abaixo.
>
> Última revisão: 2026-05-19.

---

## §1. Main menu

## MENU_START_GAME
Start game

## MENU_CONTINUE
Continue

## MENU_NEW_GAME
New game

## MENU_LOAD_GAME
Load

## MENU_SAVE_GAME
Save

## MENU_OPTIONS
Options

## MENU_CREDITS
Credits

## MENU_QUIT
Quit

## MENU_QUIT_CONFIRM
Quit the game?

## MENU_QUIT_CONFIRM_YES
Yes, quit

## MENU_QUIT_CONFIRM_NO
Cancel

---

## §2. Settings (accessibility canon CONTRACT §6)

## SETTINGS_TITLE
Settings

## SETTINGS_VIDEO
Video

## SETTINGS_AUDIO
Audio

## SETTINGS_CONTROLS
Controls

## SETTINGS_ACCESSIBILITY
Accessibility

## SETTINGS_LANGUAGE
Language

## SETTINGS_BACK
Back

## SETTINGS_APPLY
Apply

## SETTINGS_REVERT
Revert

## SETTINGS_RESET_DEFAULTS
Restore defaults

---

## §3. Accessibility (4 D1 gates canon)

## A11Y_REMAP_CONTROLS
Remap controls

## A11Y_REMAP_KEYBOARD
Keyboard

## A11Y_REMAP_GAMEPAD
Controller (gamepad)

## A11Y_REDUCE_MOTION
Reduce motion

## A11Y_REDUCE_MOTION_DESC
Turns off screen shake, motion blur and parallax. Reduces discomfort for players sensitive to motion.

## A11Y_SUBTITLES
Subtitles

## A11Y_CLOSED_CAPTIONS
Closed captions (audio description)

## A11Y_SUBTITLE_SIZE
Subtitle size

## A11Y_SUBTITLE_SIZE_SMALL
Small

## A11Y_SUBTITLE_SIZE_MEDIUM
Medium

## A11Y_SUBTITLE_SIZE_LARGE
Large

## A11Y_SUBTITLE_BG
Opaque subtitle background

---

## §4. Save / Load

## SAVE_SLOT_EMPTY
Slot {0}, empty

## SAVE_SLOT_LABEL
Slot {0}

## SAVE_SLOT_AUTO_NAME
Auto

## SAVE_SLOT_READONLY_TAG
(read-only)

## SAVE_TIMESTAMP_LABEL
Saved at {0}

## SAVE_LOCATION_LABEL
Location: {0}

## SAVE_PLAYTIME_LABEL
Play time: {0}

## SAVE_XP_LABEL
XP {0}

## SAVE_CHAPTER_LABEL
Ch. {0}

## SAVE_SCREEN_TITLE_SAVE
Save

## SAVE_SCREEN_TITLE_LOAD
Load

## SAVE_SCREEN_SUBTITLE_SAVE
{0} slots (list scrolls); overwriting asks for confirmation; the Auto slot is read-only

## SAVE_SCREEN_SUBTITLE_LOAD
{0} slots (list scrolls); empty slots cannot be selected

## SAVE_SCREEN_FOOTER_SAVE
Up/Down to navigate (scroll wheel works too) · Enter saves here · Esc goes back

## SAVE_SCREEN_FOOTER_LOAD
Up/Down to navigate (scroll wheel works too) · Enter loads · Esc goes back

## SAVE_CONFIRM_OVERWRITE
Overwrite this slot?

## SAVE_OVERWRITE_CONFIRM_YES
Yes, overwrite

## SAVE_OVERWRITE_CONFIRM_NO
Cancel

## SAVE_CONFIRM_EMPTY
Save to Slot {0} (empty)?

## SAVE_EMPTY_CONFIRM_YES
Save

## SAVE_EMPTY_CONFIRM_NO
Cancel

## SAVE_SUCCESS
Game saved.

## SAVE_FAILED
Save failed. Check your disk space.

## SAVE_CONFIRM_DELETE
Delete this slot? This cannot be undone.

## SAVE_DELETE_CONFIRM_YES
Yes, delete

## SAVE_DELETE_CONFIRM_NO
Cancel

## SAVE_DELETE_BUTTON_LABEL
Delete

## SAVE_LOAD_WARN_DAMAGED
This save is damaged.

## SAVE_LOAD_WARN_VERSION
This save is from a newer version and cannot be loaded in this version of the game.

## SAVE_LOAD_RECOVER_TRY
Try to recover

## SAVE_LOAD_RECOVER_FAILED
Recovery failed (no valid backup).

## SAVE_LOAD_SLOT_DAMAGED_LABEL
! Damaged

## SAVE_LOAD_SLOT_VERSION_LABEL
! Incompatible version

## SAVE_LOAD_WARN_CANCEL
Cancel

## SAVE_LOAD_WARN_CONTROLS_DIFF
The controls in this save differ from the current ones.

## SAVE_LOAD_CONTROLS_USE_SAVE
Use the save's controls

## SAVE_LOAD_CONTROLS_KEEP_CURRENT
Keep current

## LOAD_CONFIRM
Load this save? Unsaved progress will be lost.

## LOAD_SUCCESS
Save loaded.

## LOAD_FAILED
Failed to load the save. The file may be corrupted.

## LOAD_MIGRATION_REQUIRED
Save from an earlier version. Migrating...

# decisão pendente do líder: forma em inglês do nome não fixada no canon; contrato-i18n §7 atribui a decisão a quem administra o canon. Valor vazio cai para pt_br (PLACES.md traz só 'Praça da Compilação')
## LOCATION_PRACA_COMPILACAO

## LOCATION_UNKNOWN
Unknown location

---

## §4b. Title screen (SAVE-LOAD-UI step 4)

## TITLE_LOGO_PREFIX
Gus

## TITLE_LOGO_SUFFIX
World

## TITLE_SUBTITLE
vertical slice

## TITLE_FOOTER_HINT
Up/Down to navigate · Enter to select

## TITLE_NEW_GAME_CONFIRM
Start a new game? Auto will be overwritten as you play.

## TITLE_NEW_GAME_CONFIRM_YES
Yes, start

## TITLE_NEW_GAME_CONFIRM_NO
Cancel

---

## §4c. Difficulty selection screen (MODOS-MORTE Phase 0)

## SAVE_DIFFICULTY_TITLE
Choose difficulty

## SAVE_DIFFICULTY_HINT
This choice is permanent for this save. To play differently, start a new save.

## SAVE_DIFFICULTY_FACIL_LABEL
Easy

## SAVE_DIFFICULTY_FACIL_DESC
If you lose, you return to your last save.

## SAVE_DIFFICULTY_MEDIO_LABEL
Normal

## SAVE_DIFFICULTY_MEDIO_BADGE
Recommended

## SAVE_DIFFICULTY_MEDIO_DESC
If you lose, you wake up at the Hospital. Costs a bit of credit.

## SAVE_DIFFICULTY_DIFICIL_LABEL
Hard

## SAVE_DIFFICULTY_DIFICIL_DESC
If you lose, you wake up far away and badly weakened. You recover gradually.

## SAVE_DIFFICULTY_HARDCORE_LABEL
Hardcore

## SAVE_DIFFICULTY_HARDCORE_DESC_LOCKED
Something darker waits beyond Hard. Beat it to unlock.

## SAVE_DIFFICULTY_HARDCORE_DESC_UNLOCKED
Only for the bravest, who risk everything on one life. There is NO SAVE here. Play at your own risk.

## SAVE_DIFFICULTY_HARDCORE_BADGE_LOCKED
[LOCKED]

## SAVE_DIFFICULTY_CONFIRM_TITLE_FACIL
Play on Easy?

## SAVE_DIFFICULTY_CONFIRM_TITLE_MEDIO
Play on Normal?

## SAVE_DIFFICULTY_CONFIRM_TITLE_DIFICIL
Play on Hard?

## SAVE_DIFFICULTY_CONFIRM_BODY
This applies to the whole save and never changes once you start. To play differently, just start a new save anytime.

## SAVE_DIFFICULTY_CONFIRM_YES_FACIL
Yes, play on Easy

## SAVE_DIFFICULTY_CONFIRM_YES_MEDIO
Yes, play on Normal

## SAVE_DIFFICULTY_CONFIRM_YES_DIFICIL
Yes, play on Hard

## SAVE_DIFFICULTY_CONFIRM_NO
Cancel

## SAVE_DIFFICULTY_FOOTER_HINT
Up/Down to navigate · Enter to select

## §5. HUD + combat (placeholders)

## HUD_HP_LABEL
HP

## HUD_AP_LABEL
AP

## HUD_MANA_LABEL
MANA

## HUD_ACTION_LABEL
ACTION

## HUD_TURN_LABEL
Turn

## COMBAT_PLAYER_TURN
Your turn

## COMBAT_ENEMY_TURN
Enemy turn

## COMBAT_BANNER_BATTLE
BATTLE!

## COMBAT_INTRO_ENCARAR
[Enter] Face it

## COMBAT_INTRO_AUTORESOLVE
[Q] Resolve without facing it

## COMBAT_BANNER_PLAYER_TURN
{0}'s turn

## COMBAT_BANNER_ENEMY_TURN
{0}'s turn

## COMBAT_BANNER_CHOOSE_ACTOR
Choose who acts

## COMBAT_SELECT_TARGET
Choose a target:

## COMBAT_VICTORY
Victory.

## COMBAT_DEFEAT
Defeat.

## COMBAT_DEFEAT_BARK
{0}: Oops. Rebooting in 3, 2...

## COMBAT_DEFEAT_BARK_GENERIC
Rebooting in 3, 2...

## COMBAT_DEFEAT_CHESS_NOTE
In chess, when the king falls, the game is over.

## COMBAT_FLEE
Flee

## COMBAT_FLEE_FAILED
Escape failed.

## COMBAT_FLEE_SUCCESS
Got away.

## COMBAT_PANEL_ENEMIES
ENEMIES

## COMBAT_PANEL_ACTIONS
ACTIONS

## COMBAT_PANEL_HAND
CARD HAND

## COMBAT_ACTION_ATTACK
Attack

## COMBAT_ACTION_DEFEND
Defend

## COMBAT_ACTION_SCAN
Scan

## COMBAT_ACTION_GAMBIT_PREDICT
Gambit: Predict

## COMBAT_ACTION_GAMBIT_REORDER
Gambit: Reorder (+1)

## COMBAT_VERB_GAMBITO
Gambit

## COMBAT_VERB_COMPILAR
Compile

## COMBAT_ACTION_USE_CARD
Use Card

## COMBAT_ACTION_PASS
Pass

## COMBAT_ACTION_RESTART
Restart

## COMBAT_TURN_ROUND
Round {0}: {1}

## COMBAT_LOG_ACTION
[{0}] {1} -> {2} ({3})

## COMBAT_LOG_ACTION_NOTARGET
[{0}] {1}

## COMBAT_LOG_STATUS_APPLIED
[{0}] status {1} (x{2}, turns left: {3})

## COMBAT_LOG_STATUS_EXPIRED
[{0}] status {1} expired

## COMBAT_LOG_DEFEATED
[{0}] defeated

## COMBAT_LOG_INCAPACITATED
[{0}] incapacitated

## COMBAT_LOG_COMPILED
COMPILED: {0}

## COMBAT_LOG_COMPILE_ERROR
COMPILE ERROR

## COMBAT_LOG_COMPILE_UNAVAILABLE
COMPILE: compiler module offline.
## COMBAT_LOG_AUTORESOLVE_UNAVAILABLE
RESOLVE WITHOUT FACING: routine offline.
## COMBAT_LOG_GAMBIT_UNAVAILABLE
GAMBIT: prediction offline.
## COMBAT_ACTOR_RESOURCES
AP {0}/{1} | Mana {2}/{3}

---

## §6. Dialogue (placeholders)

## DIALOGUE_CONTINUE
Continue

## DIALOGUE_CHOICE_PROMPT
Choose:

# decisão pendente do líder: fala original do Gus (GW-37); não traduzir nem alterar sem autorização nova do líder. Valor vazio cai para pt_br (contrato-i18n §3.2)
## DIALOGUE_GUS_INTRO_001

# decisão pendente do líder: fala original do Gus (GW-37); não traduzir nem alterar sem autorização nova do líder. Valor vazio cai para pt_br (contrato-i18n §3.2)
## DIALOGUE_GUS_INTRO_002

### NPC Bertoldo (M7-DIALOGO, npc_intro) — values empty until post-v1.0.0 (canon)

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N0_GREET

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N1_HOOK

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N1_HOOK_CHOICE_CURIOSO

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N1_HOOK_CHOICE_PRAGMATICO

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N1_HOOK_CHOICE_SECO

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N2A_CURIOSO

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N2B_PRAGMATICO

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N2C_SECO

# decisão pendente do líder: bloco Bertoldo, en_intl.md linha 368, diz 'values empty until post-v1.0.0 (canon)', que conflita com C-09 (GW-29). GW-13 impede avançar sobre canon contraditório. Valor vazio cai para pt_br
## DIALOGUE_NPC_INTRO_N3_RECONVERGE

---


### Scene 15 (comic-reliefs/cena-15-pergunta-amanha.md), in-game form

> Convertida da prosa de `docs/narrative/comic-reliefs/cena-15-pergunta-amanha.md` (Cena 15) em 2026-07-28.
> Falas no registro `warm`; narração no registro `terminal`, speaker `terminal`.
> Três arquivos em `resources/dialogues/`: `cena15_m1_pergunta`, `cena15_m2_intervalo`, `cena15_m3_coda`.

## DIALOGUE_CENA15_M1_N01_ABERTURA
The Infernal Ducts, in the block being rebuilt. Makeshift scaffolding, new cable run over the burnt one. Cauã is teaching five kids sitting on crates, and the smallest one won't leave his side.

## DIALOGUE_CENA15_M1_N02_ESCREVE
Write the step. Say what you want. She gets it.

## DIALOGUE_CENA15_M1_N03_ERRADO
And if I write it wrong?

## DIALOGUE_CENA15_M1_N04_PERDOA
She forgives. You fix it later.

## DIALOGUE_CENA15_M1_N05_JAESCREVE
The smallest one starts writing before Cauã finishes talking.

## DIALOGUE_CENA15_M1_N06_PRONTO
Done.

## DIALOGUE_CENA15_M1_N07_LEITURA
Cauã reads over his shoulder.

## DIALOGUE_CENA15_M1_N08_LIGATUDO
You wrote "turn everything on".

## DIALOGUE_CENA15_M1_N09_EQUEEUQUERO
That's what I want.

## DIALOGUE_CENA15_M1_N10_TUDOOQUE
Everything what?

## DIALOGUE_CENA15_M1_N11_TUDO
Everything.

## DIALOGUE_CENA15_M1_N12_APAGA
Delete the "everything".

## DIALOGUE_CENA15_M1_N13_RIEM
The other kids laugh. The smallest one doesn't find it funny at all, and erases it with great seriousness.

## DIALOGUE_CENA15_M1_N14_CONSERTAR
And if I don't know how to fix it?

## DIALOGUE_CENA15_M1_N15_MECHAMA
Then you call me.

## DIALOGUE_CENA15_M1_N16_NAOESTIVER
And if you're not there?

## DIALOGUE_CENA15_M1_N17_OLHABLOCO
Cauã stops. He looks at the kid. Then he looks at the block around them, which two weeks ago had more people sitting in it.

## DIALOGUE_CENA15_M1_N18_OUTRO
Then you call someone else. There's always someone else.

## DIALOGUE_CENA15_M1_N19_ACEITA
The kid accepts the answer right away, the way only an eight-year-old can. He goes back to writing. Cauã lets out his breath.

## DIALOGUE_CENA15_M1_N20_CAUA
Cauã.

## DIALOGUE_CENA15_M1_N21_OI
Yeah.

## DIALOGUE_CENA15_M1_N22_COMPILAR
What does compile mean?

## DIALOGUE_CENA15_M1_N23_SILENCIO
Silence. One of the older kids looks up, curious, because he never asked either.

## DIALOGUE_CENA15_M1_N24_EQUANDO
It's when...

## DIALOGUE_CENA15_M1_N25_NAOCONTINUA
The sentence doesn't continue.

## DIALOGUE_CENA15_M1_N26_AMANHA
Ask me tomorrow.

## DIALOGUE_CENA15_M1_N27_SAIDA
He puts the stylus away and leaves slowly. His hand stays still the whole way. None of the kids find that strange: Cauã always comes back.

## DIALOGUE_CENA15_M2_N01_CATEDRAL
The Cathedral of Neo-Sylvania, late afternoon. The echo gives every footstep back half a second later. Cauã walks in and hates the place immediately. Bento is sitting on a step, cleaning one of the shield's gears with a rag, and doesn't look up.

## DIALOGUE_CENA15_M2_N02_MOSAICO
You are standing on the mosaic.

## DIALOGUE_CENA15_M2_N03_CHAOINTEIRO
There's mosaic on the whole floor.

## DIALOGUE_CENA15_M2_N04_TEM
There is.

## DIALOGUE_CENA15_M2_N05_EPISANDO
And you are standing on it.

## DIALOGUE_CENA15_M2_N06_PES
Cauã looks down at his own feet. He takes a step to the side. It doesn't help. He gives up.

## DIALOGUE_CENA15_M2_N07_PERGUNTAR
I gotta ask you something.

## DIALOGUE_CENA15_M2_N08_PERGUNTA
Ask.

## DIALOGUE_CENA15_M2_N09_NAOPERGUNTA
Cauã doesn't ask. Bento keeps cleaning the gear and doesn't help. A good few seconds go by, and the echo gives nothing back, because nobody spoke.

## DIALOGUE_CENA15_M2_N10_MOLEQUE
A kid asked me something yesterday.

## DIALOGUE_CENA15_M2_N11_E
And?

## DIALOGUE_CENA15_M2_N12_AMANHA
And I told him to ask me tomorrow.

## DIALOGUE_CENA15_M2_N13_AMANHAEHOJE
Tomorrow is today.

## DIALOGUE_CENA15_M2_N14_LIMPA
Bento cleans the gear.

## DIALOGUE_CENA15_M2_N15_NEMCOMPILA
You said mine doesn't even compile.

## DIALOGUE_CENA15_M2_N16_FALEI
I did.

## DIALOGUE_CENA15_M2_N17_ZOANDO
Were you messing with me?

## DIALOGUE_CENA15_M2_N18_PARA
Bento stops cleaning. He sets the rag down in his lap.

## DIALOGUE_CENA15_M2_N19_NAO
No.

## DIALOGUE_CENA15_M2_N20_ECO
The echo gives the no back half a second later. Cauã hears it twice.

## DIALOGUE_CENA15_M2_N21_SILENCIO
Bento doesn't add anything, and the pause goes past the point where adding something would still be comfortable.

## DIALOGUE_CENA15_M2_N22_PALAVRA
But you say the word every day.

## DIALOGUE_CENA15_M2_N23_PROMESSA
That is not a lie, lad. It is a promise.

## DIALOGUE_CENA15_M2_N24_SENTA
Cauã sits on the step, two below him. He doesn't ask permission. Bento doesn't complain.

## DIALOGUE_CENA15_M2_N25_PROMESSADEQUE
A promise of what?

## DIALOGUE_CENA15_M2_N26_VERDADE
That one day the word will be true in your mouth.

## DIALOGUE_CENA15_M2_N27_NAODECIDO
That is not mine to decide.

## DIALOGUE_CENA15_M2_N28_LEVANTA
Cauã sits with that for a while. Then he gets up and leaves. Halfway down the nave, he stops.

## DIALOGUE_CENA15_M2_N29_BENTO
Bento.

## DIALOGUE_CENA15_M2_N30_GAROTO
Lad.

## DIALOGUE_CENA15_M2_N31_OBRIGADO
Thank you.

## DIALOGUE_CENA15_M2_N32_FECHO
Bento doesn't answer. He waits for the echo to give the word back, and only then goes back to cleaning the gear.

## DIALOGUE_CENA15_M3_N01_CAIXOTE
The Infernal Ducts, later. The kid is sitting on the same crate, with the same stylus.

## DIALOGUE_CENA15_M3_N02_FALOU
You told me to ask you tomorrow.

## DIALOGUE_CENA15_M3_N03_FALEI
I did.

## DIALOGUE_CENA15_M3_N04_EAMANHA
It's tomorrow.

## DIALOGUE_CENA15_M3_N05_SENTA
Cauã sits down next to him on the crate.

## DIALOGUE_CENA15_M3_N06_ELONGO
Then sit properly, because this takes a while.

### Inácia Berenger, Mercado da Sucata Honesta (D52)

# decisão pendente do líder: fala nova do D52, com o texto em pt_br ainda em proposta a ratificar pelo líder; a forma em inglês do par mana e bateria também é decisão dele. Valor vazio cai para pt_br (contrato-i18n §3.2)
## DIALOGUE_INACIA_BATERIA_N01_POUCOMANA

## §7. Errors + system messages

## ERROR_GENERIC
Something went wrong.

## ERROR_FILE_NOT_FOUND
File not found: {0}

## ERROR_INVALID_SAVE
Invalid or corrupted save.

## ERROR_SAVE_VERSION_NEWER
This save was created in a newer version of the game. Update the game to load it.

## INFO_AUTOSAVE
Autosave in {0} min.

## INFO_AUTOSAVE_DONE
Autosave complete.

---

## §8. Combat data names (cards, status, families, combos)

> Structural parity with pt_br.md §8 (values empty until post-v1.0.0).

### Card families (FAMILY_<id>_NAME)

## FAMILY_ELETRICO_NAME
Electric

## FAMILY_BIOQUIMICO_NAME
Biochemical

## FAMILY_SONICO_NAME
Sonic

## FAMILY_CINETICO_NAME
Kinetic

## FAMILY_CRIPTOGRAFICO_NAME
Cryptographic

### Status (STATUS_<id>_NAME)

## STATUS_STUN_NAME
Stun

## STATUS_POISON_NAME
Poison

## STATUS_CORRODE_NAME
Corrosion

## STATUS_DISRUPT_NAME
Interference

## STATUS_SILENCE_NAME
Silence

## STATUS_KNOCKBACK_NAME
Knockback

## STATUS_BREAK_NAME
Fracture

## STATUS_EXPOSE_NAME
Exposure

## STATUS_DECRYPT_NAME
Decryption

## STATUS_SHIELD_NAME
Shield

## STATUS_REGEN_NAME
Regeneration

## STATUS_HASTE_NAME
Haste

## STATUS_SLOW_NAME
Slow

## STATUS_SOBRECARGATERMICA_NAME
Thermal Overload

## STATUS_RESFRIAMENTO_NAME
Cooling

## STATUS_REFLECT_NAME
Reflection

## STATUS_BLINDAGEMEM_NAME
EM-Shield

## STATUS_NULLPROOF_NAME
Null-Proof

## STATUS_SCRYING_NAME
Black-Mirror

## STATUS_ECO_NAME
Mold

## STATUS_PROVOCADO_NAME
False Door

### Curated combos (COMBO_<comboId>_NAME)

## COMBO_PULSO_STREAM_NAME
Double Discharge

## COMBO_RAIZ_NULL_NAME
Inverse Antidote

### Actor names for the slice (ACTOR_<id_upper>)

## ACTOR_GUS
Gus

## ACTOR_CAUA
Cauã

## ACTOR_JACI
Jaci

# decisão pendente do líder: forma em inglês do nome não fixada no canon; contrato-i18n §7 atribui a decisão a quem administra o canon. Valor vazio cai para pt_br (CHARS.md: 'Bertoldo Caím', 'Seu Bertoldo')
## ACTOR_BERTOLDO

# decisão pendente do líder: forma em inglês do nome não fixada no canon; contrato-i18n §7 atribui a decisão a quem administra o canon. Valor vazio cai para pt_br (combat.md usa 'Sentinela-Bit')
## ACTOR_SENTINELA_BIT

## ACTOR_DAEMON_GUARD
Daemon Guard

### Slice placeholder cards (CARD_<id>_NAME)

## CARD_PULSO_ELETRICO_NAME
Electric Pulse

## CARD_SCAN_BASICO_NAME
Basic Scan

### System menu (pause + sound config, MENU-PAUSA-CONFIG-SOM)

## MENU_SYSTEM_KICKER
System

## MENU_PAUSE_TITLE
Paused

## MENU_PAUSE_HINT
{0} confirms, {1} returns to the game

## SETTINGS_MUSIC_VOLUME
Music volume

## SETTINGS_SFX_VOLUME
Sound effects (SFX) volume

## MENU_PLACEHOLDER_TEXT
Coming soon.

## MENU_TO_TITLE
Main menu

## MENU_TO_TITLE_CONFIRM_TITLE
Return to the main menu? Unsaved progress may be lost.

## MENU_TO_TITLE_CONFIRM_YES
Yes

## MENU_TO_TITLE_CONFIRM_NO
Cancel

## CARD_RAIZ_CURA_NAME
Healing Root

### Master special cards (techMagic executor, ADR-016; effect nickname, provisional)

## CARD_EXEC_VOLTA_NAME
Volt-Leech

## CARD_EXEC_NEWTON_NAME
Force-Law

## CARD_EXEC_PYTHAGORAS_NAME
Hypotenuse

## CARD_EXEC_MANDELBROT_NAME
Fractal-Echo

## CARD_EXEC_ADA_NAME
Re-Run

## CARD_EXEC_GODEL_NAME
Null-Proof

## CARD_EXEC_FARADAY_NAME
EM-Shield

## CARD_EXEC_EULER_NAME
Bridge-Walk

## CARD_EXEC_TURING_NAME
Decrypt-All

## CARD_EXEC_MENGER_NAME
Barter

## CARD_EXEC_TESLA_NAME
Coil-Arc

## CARD_EXEC_EINSTEIN_NAME
Time-Dilate

## CARD_EXEC_PLANCK_NAME
Quantum-Lock

## CARD_EXEC_DEE_NAME
Black-Mirror

## CARD_EXEC_MAXWELL_NAME
Spectra-Wave

## CARD_EXEC_HAYEK_NAME
Free-Order

## CARD_EXEC_MISES_NAME
Calc-Edge

## CARD_EXEC_VONNEUMANN_NAME
Fork

## CARD_EXEC_BRUNO_NAME
Echo-Self

## CARD_EXEC_URANDOM_NAME
urandom

### Controls screen (keyboard remap, M2)

## CONTROLS_HINT
Select an action and press the new key · Esc cancels the capture

## CONTROLS_CAPTURE_PROMPT
Press a key...

## CONTROLS_COL_ACTION
Action

## CONTROLS_COL_KEYBOARD
Keyboard

## CONTROLS_COL_GAMEPAD
Controller

## CONTROLS_NAV_HINT
Up/Down to navigate · Enter to remap · Esc to go back

## CONTROLS_GROUP_MOVEMENT
Movement

## CONTROLS_GROUP_WORLD
World

## CONTROLS_GROUP_COMBAT
Combat

## CONTROLS_GROUP_MENU_DIALOGUE
Menu & Dialogue

## CONTROLS_SWAP_NOTICE
(!) swapped key with: {0}

## CONTROLS_RESTORE_CONFIRM_TITLE
Restore the controls to factory defaults?

## CONTROLS_RESTORE_CONFIRM_YES
Yes, restore

## CONTROLS_RESTORE_CONFIRM_NO
Cancel

## CONTROLS_DISCARD_CONFIRM_TITLE
Discard unapplied changes?

## CONTROLS_DISCARD_CONFIRM_YES
Yes, discard

## CONTROLS_DISCARD_CONFIRM_NO
Cancel

## CONTROLS_NO_BINDING
None

## ACTION_MOVE_FORWARD
Move forward

## ACTION_MOVE_BACKWARD
Move backward

## ACTION_MOVE_LEFT
Move left

## ACTION_MOVE_RIGHT
Move right

## ACTION_MOVE_RUN
Run

## ACTION_INTERACT
Interact / Talk

## ACTION_MENU_OPEN
Open menu

## ACTION_MENU_CLOSE
Close menu

## ACTION_MENU_CONFIRM
Confirm

## ACTION_MENU_CANCEL
Cancel / Back

## ACTION_MENU_NAV_UP
Navigate up

## ACTION_MENU_NAV_DOWN
Navigate down

## ACTION_MENU_NAV_LEFT
Navigate left

## ACTION_MENU_NAV_RIGHT
Navigate right

## ACTION_COMBAT_ATTACK_BASIC
Basic attack

## ACTION_COMBAT_DEFEND
Defend

## ACTION_COMBAT_CAST
Cast (card)

## ACTION_COMBAT_CARD_1
Card 1

## ACTION_COMBAT_CARD_2
Card 2

## ACTION_COMBAT_CARD_3
Card 3

## ACTION_COMBAT_END_TURN
End turn

## ACTION_DIALOGUE_CONTINUE
Continue dialogue

## ACTION_DIALOGUE_SKIP
Skip dialogue

## ACTION_DIALOGUE_CHOICE_1
Choice 1

## ACTION_DIALOGUE_CHOICE_2
Choice 2

## ACTION_DIALOGUE_CHOICE_3
Choice 3

## ACTION_DIALOGUE_CHOICE_4
Choice 4

## ACTION_INVENTORY_OPEN
Open inventory

## ACTION_INVENTORY_CLOSE
Close inventory

## ACTION_DIARY_OPEN
Open diary

## SETTINGS_GAME
Game

## SETTINGS_EXIT_SAVE_SLOT_PROMPT
Ask where to save when quitting

## SETTINGS_EXIT_SKIP_AUTOSAVE
Skip autosave when quitting without saving

## SETTINGS_TOGGLE_ON
On

## EXITPROMPT_TITLE
Save before quitting?

## EXITPROMPT_SAVE_EXIT
Save and quit

## EXITPROMPT_EXIT_NO_SAVE
Quit without saving

## EXITPROMPT_CANCEL
Cancel

## SETTINGS_TOGGLE_OFF
Off
