# Rythmes, accompagnements et grilles d'accords

**Sommaire** — 1. Choisir le bon format · 2. `.sprhythm` (grooves) · 3. `.spsong` (accompagnement) · 4. Structure, fin,
coups d'annonce, mesures 6/8 · 12/8 · 3/4 · 5. Accords · 6. ChordPro et grille du pupitre · 7. Recettes · 7 bis. Ce que l'app ne sait pas faire ·
8. Importer, régler, partager · 9. Avant de livrer.
Listes longues (316 grooves, phrasés, 20 styles Auto Song, 120 effets du rythme) : [grooves.md](grooves.md).

## 1. Choisir le bon format

| Format | Contenu | Où l'importer (détail : §8) |
|---|---|---|
| `.sprhythm` | un ou plusieurs **grooves de batterie** | module **Accompagnement → « Importer / Exporter »**, ou Réglages |
| `.spsong` | **un accompagnement complet** : groove, tempo, accords, instrument, structure | même menu, ou fenêtre d'un pad « Jouer l'accompagnement » |
| ChordPro `.cho` | **paroles + accords** | même menu (en fait un accompagnement simple), ou fiche d'un morceau de setlist (paroles) |
| grille texte du pupitre | accords **à lire** pendant qu'on joue, sans son (§6) | à coller dans le morceau de setlist → « Grille d'accords » |

Avant d'écrire un fichier : un des 316 grooves intégrés ([grooves.md](grooves.md)) convient souvent ; l'**Auto Song** (module
Accompagnement, « Mode expert », bouton « Générer ») compose un morceau complet en 20 styles et 12 tonalités, et « Depuis ma
guitare » remplit la grille en jouant la fondamentale de chaque mesure ; les **versions** d'un groove (light, variante, refrain, intro, fin) sont calculées par l'app — ne les écris jamais.

Notions : le **BPM est toujours celui de la noire** (30…300), même en 6/8 ou 12/8. Durée d'une mesure en noires :
2/4 = 2, 3/4 = 3, 4/4 = 4, 5/4 = 5, 7/4 = 7, **6/8 = 3**, **7/8 = 3,5**, **9/8 = 4,5**, **12/8 = 6**. Une ballade 6/8
« noire pointée = 60 » s'écrit **90** BPM (noire = pointée × 1,5). Le module **Métronome**, lui, compte la croche en 6/8, 9/8 et 12/8.

## 2. `.sprhythm` — grooves de batterie

JSON UTF-8, extension `.sprhythm` (ou `.json`). ⛔ **Toutes les clés sont obligatoires**, même vides : une seule
manquante (souvent `fill` ou `styles`) et **tout le fichier est refusé**.

```json
{ "version": 1,
  "patterns": [ {
    "id": "perso_mon_groove", "name": "Rock — Mon groove", "styles": ["rock"],
    "signature": "4/4", "stepsPerBar": 16, "bars": 1, "bpm": 120,
    "lanes": { "kick":      "X.......X.......",
               "snare":     "....X.......X...",
               "closedHat": "x.x.x.x.x.x.x.x." },
    "fill":  { "snare":     "....X.......xxXX" } } ] }
```

| Clé | Règle |
|---|---|
| `version` | `1` |
| `id` | unique, préfixé `perso_` ; un id de groove intégré est **ignoré sans un mot** ; deux fichiers au même id : un seul compte |
| `name` | « Style — Nom » |
| `styles` | liste (`[]` permis) ; le 1ᵉʳ = rubrique dans l'app (`rock`, `blues`, `chanson`, `manouche`, `zouk`… ; `ecole` ou `metronome` = exercice, toujours joué exactement comme écrit) ; la liste donne aussi la couleur de la fin (metal, punk, blues/shuffle/jazz, reggae/ska, latin/afro, hiphop/trap/lofi, house/techno/trance/dnb/dance/disco…, funk/soul, ballad/waltz, sinon rock) |
| `signature` | `2/4` `3/4` `4/4` `5/4` `7/4` `6/8` `7/8` `9/8` `12/8` — autre valeur : motif écarté |
| `stepsPerBar` | pas par mesure (tableau ci-dessous) |
| `bars` | longueur du motif en mesures (1, 2, 4, 8, 12, 16) ; les grilles font `stepsPerBar × bars` caractères |
| `bpm` | entier (`120`, `120.0` ; jamais `120.5`) : tempo conseillé |
| `lanes` | voix → grille du motif |
| `fill` | voix → grille du break, **toujours UNE mesure** ; `{}` = break muet |

**Grille** : un caractère par pas, du plus fort au plus doux :

| `A` | `X` | `x` | `m` | `o` | `g` | `.` `-` ou espace |
|---|---|---|---|---|---|---|
| accent fort (124) | accent (110) | normal (90) | moyen (74) | ghost (55) | ghost très doux (36) | silence |

`|` est ignoré et sert à séparer les temps (`"X...|....|X...|...."`) ; tout autre caractère est supprimé, et une longueur fausse
décale le motif **sans avertissement**. ⚠️ L'espace compte pour un pas : `"X... X..."` = 9 pas. Écris les nuances qui comptent : une voie
qui en a garde les siennes ; un charley tout en `x` est joué à plat, sauf si le swing lui donne du toucher (§3).

| Mesure | Grille conseillée | 1 pas = |
|---|---|---|
| 4/4 binaire | 16 (temps aux pas 0, 4, 8, 12) | double-croche |
| 4/4 ternaire (shuffle, swing, blues) | 12 (temps 0, 3, 6, 9 ; croche swing = 2, 5, 8, 11) | croche de triolet |
| 3/4 | 12 | double-croche |
| 2/4 · 5/4 · 7/4 | 8 · 20 · 28 | double-croche |
| 6/8 | 12 (une croche = 2 pas) | double-croche |
| 7/8 · 9/8 | 14 · 18 | double-croche |
| 12/8 | 12 (un pas par croche) | croche |

Le swing réglable ne décale que les grilles binaires : pour un vrai shuffle, écris les triolets (`"x.xx.xx.xx.x"`).

**Voix** : `kick`, `snare`, `rim` (cross-stick), `clap`, `closedHat`, `openHat`, `ride`, `crash`, `tomHi`, `tomMid`, `tomLo`,
`cowbell`, `congaHi`, `congaLo`, `clave`, `shaker`, `tambourine`. Une voix inconnue est ignorée ; sans aucune voix
reconnue, le motif est écarté. Le fichier ne choisit pas le son : c'est celui de
l'accompagnement ou du pad qui le joue.

Exemples : `rythme-pop-2-mesures.sprhythm` (motif de 2 mesures, ghost et open hat en fin de phrase),
`rythmes-ternaires-shuffle-68-valse.sprhythm` (3 motifs : ballade 6/8, shuffle en 12 pas, valse musette),
`rythme-exercice-batteur-4-mesures.sprhythm` (charley en noires → croches → doubles, rubrique École).

## 3. `.spsong` — accompagnement complet

Un seul réglage en JSON, à la racine (ni tableau ni enveloppe). Décodeur **tolérant** : une clé absente prend sa valeur
par défaut ; mais une clé **présente** de mauvais type ou de valeur inconnue (`"kit": "rock"`, `"quality": "major"`,
`"bpm": "100"`, `"updatedAt": "2026-12-10"`, un `id` non UUID) fait **refuser tout le fichier**. N'écris ni `id` ni
`updatedAt`. À l'import, un accompagnement de **même nom** (casse ignorée) est remplacé.

| Clé | Défaut | Valeurs |
|---|---|---|
| `name` | `"?"` | toujours la mettre |
| `bpm` | 100 | tempo (en mode programme : celui de la 1ʳᵉ ligne) |
| `patternID` | null | groove du mode live (id intégré ou rythme perso **importé avant**). **Accords sans batterie : `"accomp_only"`** (motif muet de l'app). ⛔ Jamais null : le module garderait le groove chargé avant, et un pad du soundboard ne jouerait rien (« Accompagnement introuvable ») |
| `soundFont` | null | `"GeneralUser-GS"` = vraie batterie acoustique de la banque intégrée (**conseillé**) ; null = synthèse |
| `kit` | `tr909` | `tr808` `tr909` `analog` `acoustic` `percussion` : la synthèse, jouée si `soundFont` est null **ou introuvable**. Avec `GeneralUser-GS`, le kit n'est qu'un **repli** : mets `acoustic` (comme les exemples) |
| `variant` | `base` | mode live seulement (ignoré par un programme) : la version jouée **en boucle** — `base`, `light` (charley éclairci, couplet calme), `variante` (petites touches en plus), `refrain` (crash sur le 1 de **chaque** mesure : rare en boucle). Détail : [grooves.md](grooves.md). Jamais `theEnd` ni `fill2` (la chute ou le break à chaque mesure) |
| `swing` | 0 | 0…0,6 — le **toucher**. 0 = grille jouée strictement, comme une machine ; **0,1 à 0,15 = naturel** (conseillé : charley écrit à plat nuancé, petites variations, roulements qui montent) ; au-delà, le contretemps se décale (0,33 ≈ ternaire), sans effet sur un groove déjà ternaire |
| `mutedParts` | 0 | éléments de batterie **coupés**, à additionner : 1 grosse caisse, 2 caisse claire, 4 charley, 8 cymbales, 16 toms, 32 autres. Ex. 3 = sans grosse caisse ni caisse claire, pour qu'un batteur les joue. Dans l'app : « Éléments joués » |
| `autoBreakBars` / `autoEndBars` | null | live : break toutes les N mesures / fin après N mesures |
| `program` | `[]` | lignes de structure (§4) ; vide = mode live |
| `loopProgram` | true | programme en boucle |
| `endProgramWithFill` | false | fin « the end » (§4) |
| `accompEnabled` | false | **true pour entendre les accords** |
| `accompInstrument` | `piano` | `piano` `pianoBright` `rhodes` `organ` `pad` `guitarNylon` `guitarSteel` `guitarClean` `strings` `synthStrings` ; basses : `bassFinger` `bassPick` |
| `accompPhrasing` | `quarters` | basses : `bassRoot` `bassRootFifth` `bassRootOctave` `bassArp` `bassPump` `bassWalking` `bassFunk` `bassDisco` `bassReggae` `bassWalk8` `bassRiff16` ; autres : `sustained` `halves` `quarters` `eighths` `popOneThree` `arpUp` `arpUpDown` `arp16` `arpTriplet` `alberti` `picking` `travis` `fingerstyle` `compBossa` `skankReggae` `stabsFunk` `houseStab` `popBallad` `chuckBerry` `riffPower` `riffGallop`… (liste complète : [grooves.md](grooves.md)) — jamais un phrasé de basse sur un piano ni l'inverse |
| `accompVariation` | 0 | variante de son de l'instrument |
| `accompProgression` | 4 × Do | `{ "loopBars": n, "chords": [n accords] }` — **les deux clés obligatoires** (§5) |
| `rhythmVolume` / `accompVolume` | 1 / 1 | 0…1 (conseil : 0,9 / 0,8) |
| `accompFX` | rien | effets sur les **accords** (ci-dessous) ; les effets de la batterie (« FX rythme ») se posent au soundboard, pas dans ce fichier |
| `launchHit` / `introStyle` | null | §4 |
| `clickMode`, `signatureRaw`, `clickVoiceRaw`, `subdivision`, `clickPattern…` | — | réservés aux réglages du **Métronome** (`clickMode: true`), qui n'a pas de bouton d'import : à omettre |
| `songStyleID`, `songVariantID`, `songKey`, `songVersion`, `songPhases` | null | mémoire de l'Auto Song : à omettre |

**`accompFX`** (toutes facultatives) : `modMode` 0 aucune · 1 chorus · 2 flanger · 3 phaser · 4 trémolo · 5 vibe ·
6 rotary (cabine rotative, sur l'orgue) · 7 vibrato · 8 ensemble · 9 trémolo harmonique ; `modRate` 0,1…20 Hz, `modDepth` et `modMix`
0…1 ; `delayOn`, `delayMs` 1…900, `delayFeedback` 0…90, `delayMix` 0…100 ; `reverbType` −1 aucune · 0 petite pièce ·
1 pièce · 2 grande pièce · 3 salle · 4 grande salle · 5 plaque · 6 chambre · 7 grande chambre · 8 cathédrale, `reverbMix` 0…100.
`modDiv` / `delayDiv` calent sur le tempo : 1 = 1/32, 2 = 1/16, 3 = 1/8, 4 = 1/4, 5 = 1/2, **6 = croche pointée**,
7 = 1 temps, 8 = 2, 9 = 4, 10 = 8, 11 = 16 (fractions de temps : la noire, mais la **croche** en x/8).

Exemples : `accomp-pop-I-V-vi-IV.spsong` (mode live), `accomp-blues-12-mesures-la.spsong` (programme 2 × 12 en
lignes de 8 + 4, orgue rotary), `accomp-chanson-structure-groove-perso.spsong` (48 mesures, groove perso, tonique en mesure 47, chute en 48).

## 4. Structure, fin, coups d'annonce, mesures 6/8 · 12/8 · 3/4

**Ligne de programme** : `{ "patternID": "pop_basic", "variant": "refrain", "bars": 8, "bpm": 116, "playBreakAtEnd": true, "hitAtStart": true }`.
`patternID` est **obligatoire** (sinon fichier refusé) ; `variant` (défaut `base`) : `light` intro / couplet calme,
`base` couplet, `refrain`, `variante` pont ; `bars` défaut 4 (le module propose
1, 2, 4, 8, 16, 32, 64 ; une autre valeur, 12 par exemple, est jouée et s'ajoute au menu) ; **écris toujours `bpm`** (défaut 100) ;
`playBreakAtEnd` : la dernière mesure de la ligne est un break.

**Règle des mesures** : les accords avancent d'une case par mesure jouée depuis le début du programme, donc
**total des `bars` du programme = nombre d'accords = `loopBars`**. L'**intro** (`introStyle`) est une mesure de batterie
seule jouée AVANT : elle ne compte pas. ⚠️ Une ligne dont le groove est inconnu (rythme perso pas encore importé) est
**sautée** : les accords suivants se décalent.

**Grooves de plusieurs mesures** (`[8 mes.]`, `[12 mes.]`…) : le motif suit le compteur de mesures du **morceau**, pas celui de la ligne.
Fais commencer la ligne sur un multiple de sa longueur (8 mesures : après 0, 8, 16… mesures), et en boucle, que le total en
soit un aussi ; sinon le groove part au milieu de sa phrase. Une intro de 4 mesures se marie donc à des grooves de 1, 2 ou 4 mesures.

Dans l'app : « Utiliser le programme », « Ajouter séquence », « Cymbale » (= `launchHit`, « Cymb. » sur une ligne), « Intro »,
« Finir le programme par « The End » » (= `endProgramWithFill`, grisé tant que la lecture est en boucle), « Auto fin » (= `autoEndBars`).

**La fin — une seule méthode** : `"loopProgram": false` + `"endProgramWithFill": true`. La **dernière mesure** du
programme est alors **remplacée** par la chute « the end » (roulement + coup final), puis tout s'arrête. Elle n'ajoute
**pas** de mesure : la règle ci-dessus tient, mais les accords se **taisent** pendant la chute. Donc, dans la dernière ligne :
- **avant-dernière mesure = la tonique** : c'est le dernier accord qu'on entend ;
- **dernière mesure = la chute** : sa case d'accord est obligatoire mais muette (répète la tonique).

Sur un refrain final de 8 mesures en Sol : `C G D Em C D` **`G`** `(G)` — 6 mesures de grille, la tonique, la chute ; la ligne reste à 8. S'il
faut garder les 8 mesures entières du refrain, ajoute une **ligne de 2** (tonique, chute), jamais une ligne de 9 ou 10.
Un `playBreakAtEnd` sur la dernière ligne est sans effet.
⛔ Ne mets **jamais** `"variant": "theEnd"` dans une ligne : chaque mesure de la ligne rejouerait la chute, sans accords,
et le programme continuerait derrière. En mode live : `autoEndBars: N` joue N mesures, **puis** une mesure de fin (en plus).

**Coups d'annonce** (son = `launchHit` ; s'il est null, un crash) :
- `launchHit` réglé (`crash` `ride` `openHat` `clap` `cowbell` `tom`) → coup **automatique** sur le 1 de la 1ʳᵉ ligne,
  de chaque ligne dont la version change, et de la ligne qui suit un break ;
- `hitAtStart: true` sur une ligne → coup sur son 1 **en plus** de ces cas (utile pour une ligne qui reprend la même
  version) ; inutile là où le coup est déjà automatique ; ignoré sur une ligne d'**une** mesure qui est aussi un break.
- Jamais de coup sur un break ni sur la chute. En live, `launchHit` frappe au départ, à chaque changement de version et après un break.

**Intro** (`introStyle`) : `count` (décompte 1-2-3-4), `toms`, `cymbals` (charley + cymbale). `count` compte les **noires** de la mesure : 3 coups
en 3/4, mais aussi **3 en 6/8** (on entend un 3/4) et 6 en 12/8. En 6/8 et 12/8, prends `cymbals` (croches qui montent ; elle
swingue, donc à éviter, sur un 6/8 de style blues ou jazz) ou null.

### 6/8, 12/8, 3/4, shuffle : ce qui change

Les phrasés comptent en « temps » de l'app : la **croche** en 6/8, 9/8 et 12/8, la noire ailleurs. Leur nom trompe donc en x/8 :
`quarters` y joue des croches. D'autres coupent la mesure en 4, quelle qu'elle soit.

| Groove | Vont bien | Deux fois plus serré (doubles-croches) | Tombent à côté |
|---|---|---|---|
| **6/8** | `quarters` (6 accords en croches : la ballade soul), `popDev3` (un accord par temps pointé), `sustained` ; basse : `bassRoot`, `bassArp` (accords de 3 sons) | `eighths`, `arpUp`, `arpUpDown` (tourne rond avec des accords de 4 sons), `picking` | `arpTriplet` (18 notes !), `halves`, `popOneThree`, `popBallad`, `chuckBerry`, les autres `…Dev` |
| **12/8** | `quarters` (12 croches), `popDev2` ou `popBallad` (4 par mesure, un par temps pointé), `popDev3`, `jazzDev1` (2 et 4), `sustained` ; basse : `bassRoot` | `eighths`, `arpUp`, `picking` (24 notes) | `arpTriplet`, `halves`, `popOneThree`, `chuckBerry` |
| **3/4** | `quarters`, `eighths`, `arpUp`, `arpUpDown`, `picking`, `sustained` ; basse : `bassRoot`, `bassArp` | — | `popBallad`, `compBossa`, `stabsFunk`, tous les `…Dev` sauf `popDev1`, `arpTriplet` |
| **4/4 ternaire** (shuffle, swing) | `chuckBerry`, `arpTriplet`, `quarters`, `halves`, `popOneThree`, `jazzDev1`, `jazzDev3` ; basse : `bassWalking` | — | `eighths`, `arpUp`, `picking`… : croches droites contre le shuffle |

**Version `light` en 6/8 et 12/8** : le charley en croches y passe en noires, à cheval sur les temps pointés → garde `base` au couplet et
fais la différence avec `refrain`.

**Choisir un groove 6/8 ou 12/8 pour une pointée donnée** : le tempo conseillé d'un groove n'oblige à rien, c'est le `bpm` du fichier qui joue.
Écris pointée × 1,5 : 50 → 75, 55 → 83, **60 → 90**, 66 → 99, 72 → 108, 80 → 120. Les tempos d'usine des ballades sont très lents une fois
convertis (`rk_ballad68` 64 = pointée 43, `bl_slow128` 54 = 36) : monte-les. Caisse claire au bon endroit :
- **6/8**, sur le 2ᵉ temps pointé : `rk_ballad68` (le plus simple), `lf2_rock68_8` (8 mesures), `bl_minor68` (ride), `groove_68` (avec la
  grosse caisse sur le même temps).
- **12/8**, sur les temps 2 et 4 : `go_ballad128` (gospel, soul), `ch_slow128`, `rb_slow128`, `bl_slow128`, `pop_doowop`. Une mesure de 12/8 = deux
  mesures de 6/8 : un accord dure deux fois plus longtemps.

## 5. Accords

`chords` : **un accord par mesure**, `{ "root": 0…11, "quality": … }` ; un accord sur 2 mesures s'écrit deux fois ;
`loopBars` = nombre d'accords (≤ 256).

| root | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| note | C Do | C♯/D♭ | D Ré | D♯/E♭ | E Mi | F Fa | F♯/G♭ | G Sol | G♯/A♭ | A La | A♯/B♭ | B Si |

`quality` : `maj` (0 4 7) · `min` (0 3 7) · `dom7` 7 · `maj7` · `min7` · `dim` (0 3 6, **triade** diminuée) · `aug` ·
`sus4` · `sus2` · `six` 6 · `nine` 9. Pas de renversement ni de basse (D/F♯ → D). Replis : m9 → `min7`, 13 → `dom7`,
add9 → `maj` ou `sus2`. **Transposer** = ajouter le même nombre de demi-tons à chaque `root`, modulo 12.

**m7♭5 (demi-diminué, le ii d'un ii-V-i mineur)** : pas de nature exacte.
- `dim` sur la même fondamentale (Bø → B `dim` : B D F, il manque le A) — **le choix par défaut** : c'est ce que fait
  l'Auto Song de l'app (ii-V-i mineur jazz = `dim` · `dom7` · `min`) et ce que donne l'import ChordPro ; obligatoire avec une
  **basse** ou un phrasé qui joue la fondamentale.
- `min` une tierce mineure au-dessus (Bø → D `min` : D F A, les trois notes du haut exactes) — plus doux, pour piano / pad
  en accords tenus, mais la fondamentale entendue devient D.
- Pas `min7` sur la même fondamentale : sa quinte juste contredit le ♭5.
Exemple ii-V-i en Ré mineur : Eø · A7 · Dm · Dm → `{4 dim} {9 dom7} {2 min} {2 min}`.

## 6. ChordPro et grille du pupitre

**ChordPro** (`.cho`, `.crd`, `.pro`, `.chopro`, `.chordpro`, `.txt`) :
```
{title: Balade en Sol}
{key: G}
{tempo: 84}
{comment: Couplet}
[G]Sur la route du [D]soir, le ciel [Em]se met à [C]chanter
{start_of_chorus}
[C]Et je joue, [G]je joue en[D]core
{end_of_chorus}
```
Importé comme **accompagnement** (module Accompagnement ou pad) : nom = `{title:}` (sinon le nom du fichier), tempo = `{tempo:}` (30…300, sinon 90),
accords `[X]` dans l'ordre, **un par mesure**, deux identiques consécutifs **fusionnés**, **16 au plus** ; groove `rock_basic`,
batterie acoustique, piano tenu. `{key:}` et les durées sont ignorés → pour une vraie structure, fais un `.spsong`.
Importé dans une **fiche de setlist** : les paroles (accords compris, affichés en couleur par le prompteur) remplacent les
paroles ; `{title}`, `{tempo}`, `{key}` remplissent ce qui est vide.
Symboles lus : `C` `Am` `F#m` `Bb` `Gsus4` `Cmaj7`/`CM7` `Am7` `G7`/`G9`/`G13` `C6` `Bdim`/`Bm7b5`/`Bø` (→ dim) `Caug` `D/F#`.
⚠️ Jamais de section entre crochets : `[Chorus]` = Do, `[Bridge]` = Si, `[Fin]` = Fa. Utilise `{comment: …}`.

**Grille du pupitre** (Mac, iPad, PC) : ce que le musicien LIT en jouant, vue « Accords » du pupitre (Paroles / Accords / Partition). Rien à
importer : on colle le texte dans le morceau de setlist → « Grille d'accords », ou « Écrire la grille » depuis le pupitre ; « Partir des accords
des paroles » la prépare si les paroles ont des `[accords]`.
```
[Couplet] x2
| Am | F | C | G |
| Am . . . | F . G . | % | N.C. |
[Refrain]
| C | G/B | Am7 | Fadd9 | x2
# reprendre au couplet
```
`[Nom]` ouvre une section, `x2` la fait jouer deux fois (en fin de ligne : la ligne) ; `.` ou `/` = un temps de plus sur le même accord ; plusieurs
accords sans point se partagent la mesure ; `%` = la mesure d'avant ; `N.C.` = sans accord ; `#` = remarque. Accords libres
(m7b5, add9, C/E…) : c'est de l'affichage, la grille ne fait aucun son. Une ligne sans `|` = un accord par mesure.

**Partition ou tablature** : module « Partition & tablature » ou vue « Partition » du pupitre — MusicXML, ABC, tablature texte, MIDI, ChordPro.

## 7. Recettes

Partout : `"soundFont": "GeneralUser-GS"`, `"accompEnabled": true`, volumes 0,9 / 0,8, `"swing": 0.12` (0 pour l'électro et les machines). Racines en Do sauf
mention. Pour un morceau qui ne tourne pas en rond, prends la version 8 ou 16 mesures du groove (`lf_…`, `lf2_…`).

| Usage | Groove (BPM) | Instrument · phrasé | Grille | Astuce |
|---|---|---|---|---|
| Pop | `pop_basic` 100-120, `lf_pop8` 116, `pop_ballad` 72 | `piano` · `popOneThree` | I-V-vi-IV : 0 · 7 · 9m · 5 | intro light 4, couplet 8, refrain 8 |
| Rock | `rock_eights` 120-130, `rk_classic70` 118, `rock_hard` 135 | `guitarClean` · `riffPower` ; `organ` · `eighths` | La : 9 · 7 · 2 · 9 | `hitAtStart` au refrain |
| Blues 12 | `shuffle` 96, `bl_chicago` 110, `lf_bl_texas12` 124 (12 mes.), `bl_slow128` 54 | `organ` ou `guitarClean` · `chuckBerry` ; `bassFinger` · `bassWalking` ; 12/8 : `organ` · `quarters` | La : 9 2 9 9 · 2 2 9 9 · 4 2 9 4 en `dom7` | 12 mesures = lignes de 8 + 4 |
| Bossa | `bossa` 120-140, `lf2_bossa8` 128 | `guitarNylon` · `compBossa` | 2 min7 · 7 dom7 · 0 maj7 · 0 maj7 | `reverbType` 1 ; Ré mineur : §5 |
| Jazz | `jazz_swing` 140, `lf_jazz8`, `jz_brushballad` 60, `jz_bebop` 220 | `rhodes` · `jazzDev3` ; `bassWalking` | 2 min7 · 7 dom7 · 0 maj7 · 9 dom7 | |
| Jazz manouche | `mn_pompe` 180-220, `mn_slow` 116, `mn_valse` 180 (3/4) | `guitarSteel` · `quarters` (la pompe) | La mineur : 9 min · 4 dom7 · 2 min · 11 dim (Am6, E7, Dm6, Bø) | m6 → `min` |
| Ballade 6/8, soul | `rk_ballad68` ou `lf2_rock68_8` à 80-100 ; 12/8 : `go_ballad128` à 80-100 | `piano` ou `organ` · `quarters` ; nappe : `sustained` | 0 · 9m · 5 · 7 | pointée 60 = `bpm` 90 ; couplet `base`, intro `cymbals` (§4) |
| Valse, chanson | `waltz` 120, `ch_musette` 184 ; 4/4 : `ch_ballad` 70, `ch_varpop` 118 | `piano` · `quarters` ; `organ` | 0 · 5 · 7 dom7 · 0 | |
| Funk | `funk_basic` 104, `funk_ghost` 96 | `guitarClean` · `stabsFunk` ; `bassFunk` | E9 : 4 nine ; ou 4 min7 · 9 dom7 | `modMode` 3 léger |
| Reggae | `reggae_onedrop` 74, `ska` 150 | `organ` · `skankReggae` ; `bassReggae` | Sol : 7 · 0 · 2 · 0 | `delayOn`, `delayDiv` 6, `delayFeedback` 30 |
| Zouk, rumba, raï | `zk_zouk` 124, `zk_love` 88 ; `fl_rumba` 104 ; `mg_rai` 100 | `rhodes` · `eighths` ; `guitarNylon` · `eighths` | 9m · 5 · 0 · 7 ; rumba : 9m · 7 · 5 · 4 dom7 | |
| Country | `country_train` 120, `co_twostep` 130 | `guitarSteel` · `travis` | Sol : 7 · 0 · 2 · 7 | |
| Hip-hop / lo-fi | `hiphop_lofi` 78, `hiphop_boom` 90 | `rhodes` · `halves` | 7 min7 · 0 dom7 · 5 maj7 · 2 min7 | chorus + `reverbType` 2 |
| Électro | `house_classic` 124, `lf_house16` | `pad` · `houseStab` | 9m · 5 · 0 · 7 | |
| Metal / punk | `mt_gallop` 150, `punk` 180 | `guitarClean` · `riffGallop` / `riffPower` | Mi : 4m · 0 · 2 · 4m | |
| Entraînement batteur | `ec_1` à `ec_13`, ou un `.sprhythm` d'exercice | `accompEnabled: false` | — | `mutedParts` pour jouer l'élément coupé ; « Travailler ce rythme » ouvre le Cours de batterie |
| Basse + batterie pour s'exercer | groove du style | `bassFinger` · `bassRootFifth` | la grille du morceau | |
| Un morceau précis | groove proche ou perso | selon le style | relevée mesure par mesure | même `bpm` que la fiche du morceau |

## 7 bis. Ce que l'app ne sait pas faire (le dire, et proposer le repli)

| Demande | Limite réelle | Repli conseillé |
|---|---|---|
| Accords hors des 11 natures (`maj` `min` `dom7` `maj7` `min7` `dim` `aug` `sus4` `sus2` `six` `nine`) | pas de **m6**, m9, m11, mMaj7, **dim7**, m7♭5, 7sus4, 7♭9 / 7♯9, add9, 11, 13, power chord | m6 → `min` ; m9 / m11 → `min7` ; mMaj7 → `min` ; dim7 → `dim` ; m7♭5 → §5 ; 7sus4 → `sus4` ; 7♭9, 7♯9, 11, 13 → `dom7` ; add9 → `sus2` ou `maj` ; maj9 → `maj7` ; C5 → `maj` |
| Deux accords dans une mesure | **un accord par mesure** pour ce qui SONNE | à l'affichage, la grille du pupitre les montre (§6) ; pour le son, garde l'accord principal de la mesure ; ou un groove demi-tempo (`rock_halftime`, `pop_future`) joué au double du tempo : une mesure de l'app = une demi-mesure du morceau |
| Renversement, basse imposée (C/E) | basse ignorée | l'accord sans sa basse |
| Strumming précis, rythme d'accords sur mesure | phrasés **fixes** ([grooves.md](grooves.md)) | `eighths`, `popOneThree`, `picking` ; pompe manouche → `quarters` |
| Basse ET piano ensemble, cordes, mélodie | **un seul instrument** d'accompagnement, pas de mélodie | un **fichier MIDI** complet sur un pad « Jouer un fichier MIDI » ou dans le Lecteur audio : « Instruments joués » coupe la partie qu'on joue soi-même ; ou une 2ᵉ partie sur un autre pad ; pour un solo improvisé : module Gammes & modes |
| Changer de tempo ou de mesure en cours | seulement d'une **ligne de programme** à l'autre | une ligne par tempo / par groove |
| Plusieurs accompagnements dans un fichier | **un** `.spsong` = un réglage | un fichier par morceau |
| Batterie seule | `accompEnabled: false` (ou un `.sprhythm`) | — |

## 8. Importer, régler, partager

**Le chemin qui fait tout** (Mac, iPad, PC ; modes facile et expert) : module **Accompagnement** → menu **« Importer / Exporter »**
(*Import / Export*) :
- « Accompagnement (.spsong) » → « « Nom » importé — chargé et rangé dans Mes accompagnements. » ;
- « Grille d'accords ChordPro (.cho, .pro, .txt) » ; « Rythmes (.sprhythm, .json) » ;
- « Télécharger » : le catalogue en ligne ;
- « Exporter cet accompagnement (.spsong)… » : ce qui est réglé à l'écran, à envoyer à un autre musicien.

Sur PC, les imports de ce menu n'existent que dans l'application Windows. ⛔ **Les rythmes perso d'abord, l'accompagnement ensuite.**

**Autres chemins**
- **iPad** : toucher un `.spsong` ou un `.sprhythm` dans Fichiers, ou le recevoir par AirDrop, ouvre SoundSetGo et l'importe.
  Sur **Mac**, le double-clic fait de même ; sur **PC**, il ne fait rien : passer par le menu.
- **Rythmes** : Réglages → « Importer des contenus » → « Importer des rythmes… » → « N rythme(s) importé(s). » (au niveau facile, ouvrir
  d'abord « Réglages avancés »).
- **Soundboard** : un pad « Jouer l'accompagnement » a ses boutons « Importer » et « Exporter » ; l'accompagnement importé est choisi sur ce pad.
- **Paroles** : Setlist → modifier un morceau → « Importer ChordPro ».

**Le retrouver** : Accompagnement → « Mes accompagnements » ; pads « Jouer l'accompagnement » et « Cycle d'accompagnements » ; Gammes & modes →
bloc « Accompagnement (avec ou sans solo) » → « Charge Accompagnement ». Un rythme importé rejoint la banque (« Parcourir ») et les pads de rythme.
**Vers un pad** : « Pad live (morceau) » garde l'accompagnement vivant ; « Pad audio (boucle figée) » en fait un son de 16 mesures au plus.
**Mettre à jour** : réimporter un accompagnement du même nom le remplace. **Supprimer** : « Gestion des fichiers (samples / loops)… » →
onglet « Contenus » (menu Actions ; iPad : Réglages → « Données & sauvegarde ») ; un fichier de rythmes s'y supprime en entier.

**Après l'import, dire quoi régler à l'oreille** dans le module. « Mode facile » : tempo, groove, grille, volumes batterie / accords, et trois
cartes (« Batterie seule », « Batterie + accords », « Avec une fin »). « Mode expert », en plus : « Swing », « Éléments joués », phrasé,
« Variante » (le son de l'instrument), programme, Auto Song, « Transposer » − / + (ou « Selon l'accordeur » si la guitare est accordée plus bas
ou a un capo). En jeu : breaks, pause, fin, versions et effets de batterie au pied →
[soundboard-live.md](soundboard-live.md).

Anciennes extensions `.scsong` / `.scrhythm` : même contenu, toujours lues.

## 9. Avant de livrer

1. `python scripts/validate_rhythm.py rythme.sprhythm accompagnement.spsong grille.cho` : corriger chaque ✗, lire chaque ⚠
   (les rythmes passés ensemble comptent comme importés) ; le résumé affiché doit décrire ce que tu voulais.
2. Sans exécution : toutes les clés du `.sprhythm`, longueur de chaque grille, ids `perso_`, une grille par `.spsong`,
   `loopBars` = accords = mesures du programme, fin par `endProgramWithFill`, jamais `patternID` null en live (accords seuls : `accomp_only`), grooves longs calés sur un multiple de leur longueur,
   valeurs prises dans ce fichier.
3. Livrer le fichier (nom exact), l'**ordre** et le **chemin** d'import, et deux lignes sur les choix faits.
