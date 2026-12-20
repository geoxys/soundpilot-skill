# Presets d'effets SoundSetGo (`.fx`)

Un `.fx` est un **fichier texte JSON (UTF-8)** contenant un ou plusieurs effets du rack ; l'utilisateur
l'installe avec **« Importer »** (*Import*). On n'écrit que les réglages voulus : **tout ce qui manque prend sa
valeur par défaut**. Les identifiants (amplis, baffles, rubriques, énumérations) et les plages de chaque
champ sont dans **[fx-ids.md](fx-ids.md)** — ouvre-le pour écrire `params`. **Jouer** le son (scènes, pédales
d'expression, pédalier, nappe, instrument joué à la guitare) : [rack-live.md](rack-live.md).

**Sommaire** — §0 Faut-il un fichier ? · §1 Enveloppe · §2 Un effet · §3 Règles de `params` (types, champs
entiers, `mixSchema`, pièges) · §4 Méthode · §5 Importer · §6 Repères de dosage (modulation, delay,
réverbe) · §7 Niveau et compensation · §8 Vérifier et livrer · §9 Points de départ par style.

## 0. Faut-il un fichier ?

Souvent non : **retoucher un son dans l'app est plus rapide et s'entend tout de suite**. Dans la page du
rack d'effets (guitare, voix, synthé ou batterie) :
- **« Sons signature »** (*Signature tones*) : la banque (1032 sons), avec recherche (« wah », « plexi », « The
  Edge ») et « Essayer » (un son tiré au hasard dans ce rack) ;
- **la barre du haut** : Boost, Reverb, Modulation, Delay, Compresseur… s'allument et se coupent d'un clic. Cliquer un
  effet absent du son en ajoute un, discret ;
- **« Réglages détaillés »** (*Detailed settings*, affichages Visuel et Expert) : toutes les rubriques, une recherche par
  nom ou usage, et par rubrique « Réinitialiser » / « Essayer » (variantes toutes faites) ;
- **« Création guidée »** (*Guided creation*) : un assistant qui fabrique un son en quelques questions ;
- puis **« Sauvegarder »** (*Save*, la disquette) range le son dans « Mes effets », ou retouche le son signature.

Fais un `.fx` quand la demande est un son précis que la banque n'a pas, un **lot** de sons (un set, un
pack à partager), ou des réglages introuvables pour l'utilisateur. Cite toujours le son d'usine le plus
proche (§9).

## 1. L'enveloppe

```json
{ "format": "soundpilot.fx", "formatVersion": 1, "generator": "assistant-ia", "author": "Prénom",
  "pack": "Nom du lot (si plusieurs effets)", "defaultCategory": "user", "effects": [ { … }, { … } ] }
```

- `format` **obligatoire**, exactement `"soundpilot.fx"` — sinon fichier **refusé** (l'extension ne compte pas).
- `effects` **obligatoire** : tableau **non vide** d'objets.
- `defaultCategory` : rubrique des effets qui n'en déclarent pas (défaut `user` = « Mes effets »).
- `formatVersion` (1), `generator`, `author`, `pack`, `createdAt` (ISO-8601) : facultatifs.

## 2. Un effet

```json
{ "id": "perso.crunch-blues", "name": "Crunch blues — Tweed", "gear": "Type S • Green Screamer → Tweed cranké",
  "category": "jazzRock", "scope": "guitar", "notes": "Micro manche, volume guitare à 10.",
  "tags": ["blues"], "params": { "ampID": "fenderBassmanG", "drive": 0.4, "mixSchema": 2, "toneSchema": 1, "level": -3 } }
```

| Clé | Rôle |
|---|---|
| `id` | **Identité stable**, préfixée (`auteur.nom-du-son`). Republier le même id = **mise à jour** sur place. Absent → chaque import crée un nouvel effet. ⚠️ Un id de **son d'usine** (`bbking`, `acdc`…) **remplace** ce son. |
| `name` / `gear` | Nom affiché / matériel évoqué sous le nom. |
| `category` | Rubrique (fx-ids §1), qui décide du rack où le son apparaît. **Règle : l'instrument d'abord, le style ensuite** — toute basse va dans `bass` (même reggae, funk, dub : les 83 basses d'usine y sont), une voix dans une rubrique `voice*`, la batterie dans `drum*` ; une guitare qui joue la basse dans `bassFromGuitar` ; le style ne départage que les guitares (`funkSoul`, `metal`, `ambient`…). Inconnue → `defaultCategory`. |
| `scope` | Texte libre, **ignoré** par l'import (tout texte est accepté). Usage : `guitar` (guitare **et** basse), `voice`, `synth`, `drums`. |
| `notes` | Comment jouer le son, de quel son d'usine il part. Affiché à l'import, puis gardé comme **notes du son** (au survol dans la banque, sous le nom du pad). |
| `tags` | Tableau de textes (catalogue). |
| `replaces` | Id d'un effet installé que celui-ci remplace (id changé entre deux versions). |
| `base` | **Partir d'un son existant** : l'id d'un son d'usine (ou d'un son de l'utilisateur). L'app complète avec tous ses réglages, `level` compris ; n'écris que l'écart. Un id inconnu : l'effet n'est pas importé. |
| `adjust` | Avec `base` seulement : des **écarts** ajoutés aux réglages de départ. `{"drive": -0.1, "level": 2}` = un peu moins saturé, 2 dB plus fort. Nombres seulement. |
| `params` | **Objet** des réglages (§3). Avec `base` : seulement ceux qui changent (il peut manquer). |

```json
{ "id": "perso.srv-doux", "name": "SRV plus doux", "category": "clean", "base": "srv",
  "params": { "reverbMix": 12 }, "adjust": { "drive": -0.1, "ampTreble": -2 } }
```

⛔ **Un mauvais type au niveau de l'effet fait refuser TOUT le fichier** : `id`, `name`, `gear`, `category`,
`scope`, `notes`, `replaces`, `base` sont des textes, `tags` un tableau de textes, `params` un objet. Tous les
réglages vont **dans `params`**.

## 3. Règles de `params`

- Décodage **tolérant clé par clé** : clé absente → défaut ; **clé inconnue ou mal orthographiée → ignorée
  sans message** ; **valeur du mauvais type → ignorée sans message**. D'où le validateur (§8).
- Nombres JSON sans guillemets. Booléens `true` / `false` (**jamais** `0` / `1` : ignoré). Les
  **énumérations sont des nombres** : `"modMode": 1`, jamais `"chorus"` (seuls `modifiers` et `guitarSynth`
  prennent des noms : fx-ids §13–14). Hors plage → borné par l'app.
- **Champs entiers** — une vraie décimale (`1.5`) y est **ignorée** (défaut gardé) ; `6.0` passe, écris `6`. Ce sont tous
  les champs à **valeurs numérotées** de fx-ids (`compType`, `modMode`, `rvbType`, `instr.fbkHarm`…), les divisions (`…Div`), les
  demi-tons, degrés et tonalités (`capoFrets`, `pitchSemi`, `pitchDeg`, `choirDeg1`, `transpose`, `pitchKey`, `tuneKey`, `vocNote`), les
  nombres de voix, pas, cycles et notes (`dblVoices`, `stutCount`, `filtSeqSteps`, `cycles`, `arpNotes`), `setup.pickup` / `coil`, les clés
  `…Schema`, et les tableaux `stageOrder`, `mutedStages`, `stringTransposes`. Tous les autres nombres acceptent des décimales.

### Les cinq pièges qui changent le son

1. **Écris toujours `"mixSchema": 2`** dans chaque `params`. Sans elle, `delayMix`, `delayFeedback` et `reverbMix`
   sont lus comme un vieux patch et nettement baissés (ton delay à 20 % sortirait bien plus discret).
2. **`"tempoSchema": 1`** dès que tu poses `delayDiv` ou `modDiv` (calage au tempo) : sinon la division est
   relue dans une ancienne numérotation (la croche pointée `6` devient « off »). Avec une division, la valeur
   en ms / Hz écrite est **recalculée au chargement** sur le tempo du rack (il en a toujours un : le dernier
   réglé, 120 BPM au départ) — écris-la quand même à 120 BPM (croche pointée = 375 ms). Le tempo se règle
   dans « Réglages détaillés », sur la ligne « Calée selon le BPM » (bouton « Tap », et ± BPM), ou au
   pied / par un pad réglé sur l'action « Tap tempo ».
3. **`"toneSchema": 1`** dès que tu poses `driveTone` (0 = sombre … 1 = brillant). Sans elle, sur une saturation
   distortion, fuzz ou metal, `driveTone` est relu **à l'envers** (0,6 devient 0,4) : ton son brillant sort sourd.
   Un `.fx` d'avant novembre 2026 ne la porte pas, et l'app le convertit comme il faut : ne l'ajoute pas à un
   vieux fichier sans remplacer aussi `driveTone` par 1 − sa valeur.
4. **`level` est ABSOLU** (dB), pas un écart : §7.
5. **`noiseReductionOn` : laisse `false`** (défaut) — elle mange les traînes. Pour un son fort gain, le gate.

En pratique : **écris les trois clés dans chaque `params`** (`"mixSchema": 2, "tempoSchema": 1, "toneSchema": 1`).

**Ne voyage pas** : les fichiers de capture d'ampli et d'IR (seuls leurs noms : `namModel`, `lstmModel`,
`cabID`, `roomIR` — sans effet si l'utilisateur ne les a pas) ; l'instrument en plugin (`guitarSynth.plugin`) ; l'état de performance (`savedOutputVolume`,
`savedInputGainDb`, `savedBoost…`), **effacé à l'import** ; `updatedAt`, `isUser`.

## 4. Méthode

1. **Rack et ampli** : guitare → ampli guitare ; basse → ampli basse + `"category": "bass"` ; guitare qui joue la
   basse → ampli basse, `"capoOn": true, "capoFrets": -12`, `"category": "bassFromGuitar"` ; voix → `voice*` + rubrique voix ; clavier → `synthKeys` ; batterie → `drum*` (fx-ids §1–2).
2. **Partir d'un son qui existe** : `"base": "<id>"` (§2), avec un son du §9 ou **n'importe quel son d'usine**. Si tu peux exécuter du
   code, `python scripts/validate_fx.py --list gary moore` le cherche (nom, matériel, rubrique, id ; `catalog.json` à côté du script).
   Tu ne vois pas ses réglages : écris l'écart dans `adjust`, une valeur voulue dans `params`. N'écris tout toi-même que si aucun
   son ne s'approche.
3. **Saturation** : `drive` 0,05 clair · 0,25–0,4 limite du crunch · 0,45–0,6 crunch / rock · 0,6–0,72 fort
   gain (avec `driveTight` 0,6–0,9, `gateOn`, `preOutDb` −4). Autre type de saturation → pars d'un son qui l'a déjà. **Un son clair sur un ampli qui croque** (`fenderDeluxe`, `voxAC30`, `fenderBassmanG`…)
   porte `"driveOverride": 0` : sinon l'étage saturé de l'ampli reste dans le son, même à `drive` 0,05.
4. **Effets** (§6), **niveau** (§7), **vérifier** (§8).

## 5. Importer dans SoundSetGo

- **Mac, iPad, PC** : page du rack d'effets → en-tête → **« Importer »** (*Import*, affichages **Visuel** et **Expert** ;
  une icône en Visuel). Plusieurs fichiers d'un coup, un `.fx` multi-effets ou un pack `.fxpack` / `.zip`. La fenêtre
  **« Importer des effets »** s'ouvre : effets cochés, rubrique modifiable, « Nouveau » / « Met à jour « X » » / « Remplace
  le son d'usine « X » », notes. Rien n'est installé avant **« Installer »**. Le son arrive dans sa rubrique de la banque.
- **iPad** : « Importer » ouvre Fichiers. Toucher le `.fx` dans Fichiers (ou AirDrop) l'installe aussi, mais **sans
  fenêtre de revue** : un id de son d'usine le remplace aussitôt.
- **En affichage Simple**, « Importer », « Exporter » et « Sauvegarder » sont masqués : passe en Visuel, ou clique un
  **bouton vide** du rack → « Un fichier « .fx » ». L'effet s'y range directement.
- Plusieurs sons → **un seul `.fx` avec plusieurs entrées** dans `effects` (un `.fxpack` est un ZIP de `.fx`).

## 6. Repères de dosage

**Modulation** — défauts si tu n'écris rien : `modRate` 1,5 Hz · `modDepth` 0,4 · `modMix` 0,4 · `modFeedback` 0.

| Effet (`modMode`) | `modRate` (Hz) | `modDepth` | `modMix` | autre |
|---|---|---|---|---|
| chorus léger (1) | 0,4–0,6 | 0,2–0,3 | 0,2–0,3 | |
| chorus marqué, années 80 (1) | 0,8–0,9 | 0,45–0,5 | 0,45–0,5 | |
| ensemble / nappe (8) | 0,4 | 0,4 | 0,4 | |
| flanger (2) | 0,2–0,3 | 0,6 | 0,45 | `modFeedback` 0,4 (jet : 0,6) |
| phaser lent (3) | 0,35–0,5 | 0,5 | 0,35 | `modFeedback` 0,2 ; rapide : 0,8 Hz |
| trémolo (4) | 4 (2–6) | 0,7 | 1 | carré : `instr.modShape` 2, ou slicer (10) à 8 Hz |
| vibe (5) / cabine rotative (6) | 0,9 | 0,65 / 0,6 | 0,55 | |
| vibrato (7) | 5,5 | 0,2 | 1 | |

**Delay** — défauts : `delayMs` 0 (coupé) · `delayFeedback` 17,5 % · `delayMix` 12 % · `delayToneHz` 9000.

| Usage | `delayMs` | `delayFeedback` | `delayMix` | autre |
|---|---|---|---|---|
| slapback (rockabilly, country) | 90–180 | 5–10 | 8–9 | `dlyModeled` true, `delayKind` 0 (bande) |
| discret sous le jeu | 300–400 | 12–18 | 6–9 | |
| présent / solo | 380–480 | 20–27 | 12–17 | |
| croche pointée (U2) | 375 + `delayDiv` 6 | 26–35 | 16–22 | `tempoSchema` 1 |
| ambient | 500 et plus | 35 | 15–22 | `delayPing` true |

Couleur analogique : `delayToneHz` 4000–6000, `delayWow` / `delaySat` 0,1–0,2, `dlyModeled` true.

**Réverbe** — défaut : coupée (`reverbMix` 0). Il faut `"rvbModeled": true` (+ `rvbType`) **ou** `reverbPreset` ≥ 0.

| Usage | `reverbMix` | `rvbDecay` | type |
|---|---|---|---|
| pièce / ressort discret | 3–6 | 0,25–0,35 | ressort (0) ou plaque (1) |
| présente | 8–12 | 0,45–0,6 | plaque (1) / salle (2) |
| ballade, grande salle | 15 | 0,6–0,7 | salle (2) ou `reverbPreset` 4 |
| nappe ambient | 28–45 | 0,8–0,93 | salle, `rvbPredelayMs` 20–40, `rvbShimmer` 0,25–0,75 |
| nappe qui gonfle derrière le jeu | 45 | 0,93 | salle + `rvbSwellMs` 900 (changements rapides : 400) |

**Accord tenu derrière le jeu** : `ahLevel` 0,45, `ahFadeMs` 350 (rapide 150, ample 600), avec
réverbe et un peu d'ensemble.

## 7. Niveau et compensation

`level` = niveau de sortie **absolu** (dB). Les sons d'usine sont alignés : **pars toujours d'un son d'usine proche** (`base`), tu
pars ainsi du bon niveau, à retoucher par `adjust`, puis **compense chaque modification** pour que le son s'enchaîne sans saut de volume.

Sans `base`, un point de départ grossier : guitare claire ≈ +7, crunch ≈ 0, distortion / fuzz ≈ −8, metal ≈ −15, basse ≈ +3,
voix ≈ +2, batterie ≈ 0. Puis ajuste **à l'oreille dans l'app** (« Niveau du FX »).

**Compensation** : ce qui ajoute du volume (compresseur, `boostDb`, `ampGainDb`, plus de `drive`, plus de médiums) se compense en
baissant `level` ; l'effet est fort sur un son clair, faible sur un son déjà très saturé. Delay et réverbe aux dosages du §6 ne
changent presque pas le volume.

Un solo devant la rythmique du même morceau : +1 à +2 dB. Ne monte pas le volume avec `limiterDb`.

**À l'oreille, dans l'app** : « Niveau du FX » corrige un son, « Égaliser les niveaux » les boutons du rack. Si **toutes**
tes distos passent derrière tes clairs, c'est « Renfort des saturés » (onglet « Niveaux ») : ne retouche pas les fichiers.

## 8. Vérifier et livrer

Si tu peux exécuter du code : `python scripts/validate_fx.py mon-son.fx`. **Code 0** = aucune erreur : l'app
lira tout le fichier et appliquera chaque réglage écrit (relis quand même les ALERTES : valeur bornée, baffle
inconnu, `level` loin de sa famille…). **Code 1** = refus, ou réglage ignoré sans prévenir — **une clé inconnue compte comme une erreur**
(`--allow-unknown` si elle est voulue). Sinon relis : `format`, `effects` non vide, ids préfixés, tout dans `params`, types
(§3), `ampID` / `cabID` pris dans fx-ids, les trois clés `…Schema`, `level` (§7).

Livre un JSON complet (à enregistrer en `nom.fx`, UTF-8), dis où cliquer (§5) et quel son d'usine comparer.

## 9. Points de départ par style

Le plus court et le plus sûr : **`base`** (§2) avec l'un de ces sons, puis seulement ce que la demande change. Dis toujours « c'est proche
du son d'usine *X*, essaie-le d'abord ». `python scripts/validate_fx.py --list <mots>` en cherche d'autres ; fx-ids §16 en liste par style.

| Style demandé | `base` | Retouches courantes |
|---|---|---|
| Clean jazz chaud | `jr-wes` | plus moelleux : `adjust` `ampTreble` −2 ; micro manche |
| Clean blues chantant | `bbking` | limite du crunch : `adjust` `drive` +0,15 |
| Rockabilly slapback | `setzer-rockabilly` | écho : `delayMs` 90–180 |
| Funk sec | `funk-nilerodgers` | plus claquant : `adjust` `ampTreble` +1 |
| Wah funk automatique | `shaft` (au LFO), `slash` (à l'attaque) | vitesse : `electro.filtLFORate` |
| Delay croche pointée | `theedge` | `delayDiv` 6 garde le calage au tempo |
| Blues crunch | `srv` | plus doux : `adjust` `drive` −0,1 ; sans boost : `boostDb` 0 |
| Classic rock | `acdc`, `zeppelin` | écho : §6 |
| Lead planant | `gilmour` | répétitions : `delayFeedback` |
| Grunge | `nirvana-teen` (refrain), `nirvana-come` (couplet) | |
| Metal serré | `meshuggah`, `soundpilot-metal` | porte plus ferme : `gateRelMs` 14–30 |
| Thrash creusé | `metallica` | moins creusé : `adjust` `eqMidDb` +2 |
| Lead metal au tempo | `petrucci` | à la noire : `delayDiv` 7 |
| Ambient shimmer | `poly-shimmer` ; guitare : `exemple-ambient-shimmer.fx` | nappe : `reverbMix`, `rvbShimmer` |
| Accord tenu derrière le jeu | `hold-halo` | réverbe qui gonfle : `rvb-swell-chords` |
| Basse claire ronde | `motown` ; reggae : `astonbarrett` | rubrique `bass` |
| Basse rock à grain | `soundpilot-bass` | grave propre dessous : `driveMix` 0,5 |
| Basse slap | `marcusmiller`, `flea-slap` | |
| Synthé basse | `bass-synth-funk-square` | `instr.bsyWave`, `instr.bsyCutoff` |
| Basse jouée à la guitare | `g2b-soundpilot` ; ronde : `g2b-motown` | rubrique `bassFromGuitar` |
| Chant pop | `voice-pop` | moins d'effet : `reverbMix` 5 |
| Voix de scène | `voice-warm` ; retour : `voice-stage-wedge` ; oreillettes : `voice-stage-iem` | anti-larsen : fx-ids §11 |
| Téléphone, mégaphone | `voice-telephone` | |
| Robot | `voice-vocorobot` | accord : `voice.vocChord` ; note fixe : `voice.vocCarrier` 1 + `vocNote` |
| Justesse forcée | `voice-tune-hard` | discrète : `voice.tuneSpeed` 0,25–0,4 |
| Harmonie à la tierce | `voice-harm-third-up` | autre voix : `electro.pitchDeg` |
| Orgue joué à la guitare | `midi-organ-delay` | instrument : `guitarSynth.voice` ; rubrique `midiSynth` |
| Grosse caisse punchy | `drum-kick-punch` | rack batterie, un micro par élément |
