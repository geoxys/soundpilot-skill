# Soundboard — types de pad, outils, modèles, sons (identifiants)

Les listes de référence. Pour concevoir et fabriquer un soundboard : [soundboards.md](soundboards.md). Pour en jouer (looper,
programme, prises) : [soundboard-live.md](soundboard-live.md).

Le texte entre accents graves est la valeur **exacte** à écrire dans une description pour `scripts/make_sbpack.py`.
L'utilisateur, lui, ne voit jamais ces identifiants : parle-lui avec les **noms** de l'app.

**Sommaire** — 1. Les types de pad · 2. Les outils prêts à poser · 3. Les modèles de départ · 4. Les sons d'un pad ·
5. Recettes toutes faites (boucles, rythmes, pédale, instruments) · 6. Sons d'effet et grooves par usage · 7. Réglages
communs, LED, raccourcis

---

## 1. Les types de pad

Le nom est celui de la liste « Type de pad », dans « Configurer le pad ». La plupart des types existent en plusieurs voies :
Guitare/Basse, Voix, Synthé, Batterie. Les mêmes types existent sur Mac, iPad et PC, sauf mention contraire.

### Commandes et enregistrement

| id | Nom | Ce qu'il fait |
|---|---|---|
| `stopAll` | Tout arrêter / Tout relancer | Ça joue : arrête tout et s'en souvient. Rien ne joue : lance le pattern et les pads prêts. Guitare et voix restent allumées, sauf « Couper aussi les pads d'entrée » (`stopAllCutsInputs`) ; « Tout relancer » les rallume alors. Peut « Démarrer par un 1, 2, 3, 4 » (`countInStart`). Deux limites au [§ 7 de soundboards.md](soundboards.md) |
| `studioRecord` | ENREGISTRER (studio) | 1ᵉʳ appui : enregistre tout ce qui joue. 2ᵉ : arrête et ouvre la prise |
| `tuner` | Accordeur | Ouvre l'accordeur par-dessus ; seul l'instrument accordé est coupé, le reste continue |
| `faceB` | Face B du soundboard | Passe aux 12 autres pads de la banque. Toujours au même endroit sur les deux faces |
| `nextSong`, `prevSong` | Morceau suivant, Morceau précédent | Mode Concert : charge soundboard, tempo et paroles du morceau |
| `lyrics` | Afficher les paroles | Ouvre / ferme les paroles. Double appui : un pattern plus loin ; appui long : retour au début |
| `configState` | Instantané | Rappelle **un** instantané (les pads d'une partie du morceau) ; re-clic : coupe ses pads |
| `configCycle` | Cycle d'instantanés | Passe d'une partie à l'autre : couplet, refrain, pont… |
| `controller` | Contrôleur | Une 2ᵉ grille de 12 commandes au pied : accordeur, morceau, soundboard, paroles, REC… |
| `cycleNav` | Aller à la mesure | Fait repartir le pattern du début, ou de la mesure choisie, sans rien arrêter |
| `fxTransport`, `fxTransportVoice` | MUTE / BYPASS / FX (rack), (voix) | Les 3 boutons du rack au pied : un état, une navette entre deux, ou le tour des trois |
| `pedalPreset`, `pedalCycle` | Réglage, Cycle de pédale d'expression | Change ce que fait la pédale d'expression : wah, volume, pitch… |
| `levelLoud`, `levelQuiet` | Avis : trop fort, Avis : trop faible | Pendant une prise studio, note que le son en cours est trop fort ou trop faible |

### Effets et synthé

Ces pads traitent l'**entrée** (ta guitare, ton micro) ou, au choix, le **son des boucles**. Allume un pad d'effet ou BYPASS **avant
de boucler** : sans lui, l'instrument peut être muet et la boucle vide ([soundboards.md](soundboards.md) § 1).

| id : guitare/basse · voix · synthé · batterie | Nom | Ce qu'il fait |
|---|---|---|
| `effect` · `voiceEffect` · `synthEffect` · `drumsEffect` | FX … au choix | Allume / éteint **un** son précis |
| `effectCycle` · `voiceFXCycle` · `synthFXCycle` · `drumsFXCycle` | Cycle d'effets | Jusqu'à **10** sons sur un pad : court = suivant, double = précédent, long = couper |
| `fxRandomGuitar` · `fxRandomVoice` · `fxRandomSynth` · `fxRandomDrums` | FX au hasard | Tire un son à chaque appui, dans toutes les rubriques ou celles que tu choisis |
| `fxRackGuitar` · `fxRackVoice` · `fxRackSynth` · `fxRackDrums` | FX du rack (en cours) | Le son affiché dans le rack, suivi en direct |
| `fxBonusGuitar` · `fxBonusVoice` · `fxBonusSynth` · `fxBonusDrums` | FX BONUS | Ajoute réverb, delay… au son en cours, sans en changer |
| `effectBypass` · `effectBypassVoice` · — · — | BYPASS | L'instrument, ou la voix, sans effet |
| `fxCalibGuitar` · `fxCalibVoice` · — · — | Calibrage FX | Fait défiler toute la banque, un son par appui, toujours dans le même ordre |

| id | Nom | Ce qu'il fait |
|---|---|---|
| `fxMulti` | FX multi-voies (instruments + voix) | Un son **par entrée**, posés d'un seul appui ; jusqu'à 10 variations |
| `fxMidi` | GUITARE → INSTRUMENT | La note jouée à la guitare sonne en piano, orgue, cordes… en note ou en accord |
| `freeze` | Freeze (nappe tenue) | Gèle la note et la tient ; appui long : le temps de l'appui |
| `autoSolo` | Auto solo (sur la note tenue) | Fait jouer un solo à partir de ta note, au tempo du soundboard |
| `boost` | Boost (solo) | Plus fort pour le solo ; appui long : le temps de l'appui |
| `doubleGuitar` | Doublage (seconde guitare) | Une seconde guitare rejoue ce que tu joues, de l'autre côté ; appui long : le temps de l'appui |
| `pedalSwitch` | Pédale d'expression on / off | Allume / éteint la pédale 1, la 2 ou les deux |
| `wahToggle` | Couper / réactiver wah | Interrupteur de la wah de la pédale d'expression |
| `rhythmFX` | FX rythme | Un effet sur la batterie de tous les rythmes ; entre à la mesure suivante |
| `loopFX` | FX boucle | Un effet calé au tempo sur les pads « Loop Audio » : roulement, demi-vitesse, filtre… |

Les pads **batterie** demandent des micros de batterie déclarés et le mode Multi-entrées. Freeze, boost, auto solo et
pédales en détail : [rack-live.md](rack-live.md).

### Boucles (looper)

| id | Nom | Ce qu'il fait |
|---|---|---|
| `looper` | Loop Audio (Guitare/Basse, Voix, Guitare + Voix, Synthé, Batterie, Partition → instrument) | Enregistre ce que tu joues puis le rejoue en boucle. La voie s'écrit dans `lane`. « Partition → instrument » (pad « Loop partition ») : Mac et PC seulement |
| `undo` | Annuler | Défait la dernière prise ou couche ; appui long : refaire |
| `loopFunction` | Fonction de boucle | **Une** action sur une boucle : à l'envers, ×2, ÷2, ± 1 demi-ton, fondu, solo, vider… |
| `loopFunctionMenu` | Menu de fonctions | Toute la grille devient 12 actions de boucle, le temps d'en choisir une |
| `recordToggle` | Création boucle | Enregistre puis range la prise dans un autre pad. Préfère Loop Audio |

Écris `"type": "masterLoop"` pour le **Loop maître** : une prise libre dont la durée donne le tempo (`"bars"` : combien de
mesures elle représente).

### Tempo, rythme et accompagnement

| id | Nom | Ce qu'il fait |
|---|---|---|
| `playTempo` | Lancer métronome/rythme | Un clic ou un groove de batterie, au tempo du soundboard |
| `rhythmCycle` | Cycle de tempo/rythme | Jusqu'à 10 grooves enchaînés pile à la mesure |
| `song`, `songCycle` | Jouer l'accompagnement, Cycle d'accompagnements | Un accompagnement que tu as enregistré, ou jusqu'à 10 |
| `midiFile` | Jouer un fichier MIDI | Un `.mid` joué par les instruments de l'app ; il impose son tempo ou suit le tien |
| `setTempo` | Définir le tempo (BPM) | Tape le tempo (4 frappes), ou 1 à 4 tempos fixes parcourus à chaque appui |
| `tempoNudge` | Ajuster le tempo (BPM ±) | Appui court : plus vite ; appui long : plus lent |
| `countIn` | Décompte 1, 2, 3, 4 | Compte, puis rien, tout lancer, ou les pads choisis |
| `rhythmControl` | Gestion du rythme (break / pause / fin) | Court : break ; double : pause / reprise ; long : fin |
| `rhythmCue` | Variation rythme | Un appui : break ; deux : fin ; trois : annule. La liste se règle |
| `extraBar` | Allonger le pattern (+mesures) | Ajoute 4 mesures au pattern en cours (ou 1, 2, 3) |

### Sons du pad

| id | Nom | Ce qu'il fait |
|---|---|---|
| `oneShot` | Sample one-shot | Joue un son **une fois**, dès l'appui : jingle, bruitage, intro |
| `loop` | Sample boucle | Joue un son **en boucle** : ambiance, nappe, boucle toute faite |

### Volumes au pied

`volumeInstrument` « Volume instrument (±) » : l'instrument branché, rack compris. `volumeLooper` « Volume looper (±) » : boucles
et samples. `volumeBacking` « Volume métro/accomp. (±) » : clic, rythmes, accompagnements. Appui court : monte ; appui long :
baisse.

### Divers

| id | Nom | Ce qu'il fait |
|---|---|---|
| `lightShow` | Light Show | Allume une guirlande lumineuse sur les LED du pédalier (arc-en-ciel d'usine) ; re-clic : l'éteint. Les boutons des pads qui jouent gardent leur couleur, sauf si « Par-dessus les pads activés » est coché. Animation, palette, vitesse, « Au tempo du soundboard » : dans « Configurer le pad ». Un seul Light Show à la fois |

### Anciens types

`overdub`, `holdRecord` et `playLast` ne sont plus dans la liste « Type de pad ». Les vieux soundboards les gardent ; n'en pose
pas de nouveaux. Pour ajouter une couche : le **double appui** du pad Loop Audio (`"gestures": {"double": "overdub"}`).

---

## 2. Les outils prêts à poser

Un outil = un type de pad avec son nom et ses réglages de départ. Ce sont les cases de « Ajouter ces outils » dans la fenêtre
« Nouveau soundboard ». « Les essentiels » coche Métronome, Rythme, Loop guitare, Effet au hasard, Enregistrer, Tout arrêter.
Dans une description, un outil s'écrit aussi dans `"type"`.

| Famille | Outils |
|---|---|
| Tempo, rythme | `metronome` Métronome · `rhythm` Rythme · `tapTempo` Tap tempo · `countIn` Décompte · `backing` Accompagnement · `rhythmCycle` Cycle de rythmes · `backingCycle` Cycle d'accomp. |
| Boucles, sons | `loopGuitar` Loop guitare · `loopVoice` Loop voix · `undoLoop` Annuler · `loopMenu` Menu boucles · `sample` Son |
| Guitare/Basse | `fxCurrent` Effet du rack · `fxPick` Effet · `fxCycle` Cycle d'effets · `fxRandom` Effet au hasard · `fxBonus` Bonus FX · `fxBypass` Bypass · `fxTransport` MUTE / BYPASS / FX · `wah` Wah · `fxMidi` Guitare → instrument · `freeze` Freeze · `autoSolo` Auto solo · `boost` Boost · `pedalCycle` Cycle pédale · `pedalSwitch` Pédale on / off |
| Voix | `voiceCurrent` Effet voix du rack · `voicePick` Effet voix · `voiceCycle` Cycle voix · `voiceRandom` Voix au hasard |
| Synthé, batterie | `synthCurrent` Effet synthé du rack · `synthPick` Effet synthé · `synthRandom` Synthé au hasard · `drumsCycle` Cycle batterie |
| Volumes | `volInstrument` Volume instrument · `volLooper` Volume boucles · `volBacking` Volume accomp. |
| Commandes | `stopAll` Tout arrêter · `record` Enregistrer · `tuner` Accordeur · `faceB` Face B · `nextSong` Morceau suivant |

(`overdub` existe encore comme outil : voir « Anciens types ».)

---

## 3. Les modèles de départ

Menu du soundboard → « Nouveau soundboard » → « D'où part ce soundboard ? ». **Si un modèle fait l'affaire, dis-le** au lieu de
fabriquer un fichier. Disposition commune : **1** Tout arrêter, **A** Accordeur, **Z** Face B. Le tableau donne les pads 2 à 10.
« Accompagnement » a une boucle mais **aucun pad de son** (son pad « Son » joue un échantillon) : remplace-le par un Effet du rack
ou un Bypass avant de boucler.
Dans « Créa / composition » et « Mega looper », le double appui d'une boucle lance un overdub.

**Pour quoi faire**

| Modèle | Pads 2 à 10 |
|---|---|
| Créa / composition | 4 Loop guitare, Effet du rack, Annuler, Métronome, Tap tempo, Enregistrer |
| Accompagnement | Métronome, Rythme, 2 Accompagnements, Tap tempo, Décompte, Loop guitare, Son, Enregistrer |
| Effets | Effet du rack, 3 Effets, Cycle d'effets, Effet au hasard, Bypass, MUTE / BYPASS / FX, Wah |
| Voix | Effet voix du rack, 2 Effets voix, Cycle voix, Voix au hasard, 2 Loop voix, Métronome, Enregistrer |
| Mega looper | 4 Loop guitare, Effet du rack, 2 Loop voix, Effet voix du rack, Menu boucles |
| Complet (un peu de tout) | Loop guitare, Métronome, Rythme, Accompagnement, Effet du rack, Effet au hasard, Son, Enregistrer, Tap tempo |
| Démo (tous les cycles) | 2 banques. « Cycles » : un cycle de chaque sorte, déjà garni, plus Freeze. « Jeu » : Loop guitare, Loop voix, Auto solo, Boost, Effet au hasard, Pédale on / off, Métronome, Tap tempo, Enregistrer |

**Par musicien** : les sons sont déjà choisis, ça sonne au premier appui.

| Modèle | Sons posés à partir du pad 2 | Ensuite |
|---|---|---|
| Guitare disto | `acdc`, `slash`, `gnr-sweetchild` | Effet au hasard, Bypass, Loop guitare, Métronome, Rythme, Enregistrer |
| Guitare metal | `metallica`, `petrucci`, `dual-recto-5150` | idem |
| Guitare blues | `bbking`, `srv`, `garymoore` | idem |
| Guitare jazz | `rolandjazz`, `jr-joepass`, `jr-carlton` | idem |
| Guitare funk | `funk-nilerodgers`, `rhcp`, `mayer` | idem |
| Bassiste rock | `jpj`, `cliffwilliams`, `lemmy` | idem |
| Bassiste blues | `motown`, `duckdunn`, `jackbruce` | idem |
| Guitare-voix (chanson) | `acoustic-folk-sim`, `acoustic-nylon-sim`, `clapton-clean`, `voice-warm` | Effet au hasard, Loop guitare, Loop voix, Métronome, Enregistrer |
| Clavier / synthé | `retrowave-pad`, `synthwave-lead`, `techno-acid` | Synthé au hasard, Loop, Métronome, Rythme, Accompagnement, Enregistrer |
| Chanteuse | `voice-pop`, `voice-silk`, `voice-warm`, `voice-harm-third-down` | Voix au hasard, Loop voix, Métronome, Rythme, Enregistrer |
| Chanteur | `voice-warm`, `voice-rock`, `voice-intimate`, `voice-harm-third-up` | idem |
| Rap / slam | `voice-rap`, `voice-tune-trap`, `voice-duckecho`, `voice-megaphone` | idem |
| Percussionniste | 9 percussions qui sonnent déjà | Métronome en A, à la place de l'accordeur |
| Batterie (3 banques) | « Batterie », « Électro », « Percus » : 9 frappes chacune | idem |

---

## 4. Les sons d'un pad

« Configurer le pad » → **« Choisir un fichier son »** (WAV, AIFF, CAF, MP3, M4A) ou la **bibliothèque** de l'app. Le bouton
s'appelle « Bibliothèque de sons » sur un one-shot, « Bibliothèque de boucles » sur une boucle ; les trois onglets y sont
toujours.

- **Sons** (103) :
  - *DJ / Transitions* : cornes, risers, impacts, sub drop, cymbale inversée, arrêt bande, laser, sirène, scratch, stabs.
  - *Intro groupe* : applaudissements, ovation, foule, roulement, cymbale, gong, fanfare, suspense, décompte 3-2-1.
  - *Animation / Jeux* : buzzers, ding, bonne / mauvaise réponse, victoire, tada, sifflet, trombone triste, tic-tac.
  - *Cartoon / FX* : pop, whoosh, boing, plouf, bips, robot, téléphone, sonnette de porte, toc toc, photo.
  - *Ambiance* : pluie, orage, vent, vagues, feu, oiseaux, grillons, brouhaha, horloge, vinyle, bruits blanc / rose / brun.
- **Boucles** (101, avec leur tempo ; l'app propose de l'adopter) : House, Techno, Hip-hop, Trap, Rock / Pop, Funk / Disco,
  Latin / World, Électro / EDM, Drum & bass, Percussions.
- **Instruments MIDI** : une note, un accord ou un élément de batterie.

Choisir un son **ne change pas le type du pad** : la pluie tourne en boucle sur un « Sample boucle », et joue une fois sur un
« Sample one-shot ».

**Un fichier fabriqué ne peut pas contenir ces sons** : l'app les crée quand on les choisit. Le pad arrive vide, avec son nom,
et le script imprime le chemin à suivre. Noms exacts pour `"library"` : `--list samples`, `--list loops`
(ex. `"Ambiance › Pluie"`, `"Animation / Jeux › Jingle victoire"`).

---

## 5. Recettes toutes faites

**FX boucle** (`loopFX`, 67 recettes, `--list loopfx`). `d-` : pensées pour la batterie ; `s-` : pour le synthé ; toutes vont
partout.

| Effet voulu | `preset` |
|---|---|
| Roulement | `d-roll-end` (fin de boucle), `d-roll-bar` (chaque mesure), `d-roll-accel` (qui accélère) |
| Demi-vitesse, à l'envers | `d-half`, `s-half`, `d-reverse-bar`, `s-reverse-loop` |
| Arrêt de bande | `d-tape-stop`, `s-tape-stop` |
| Filtre qui monte / descend | `d-filter-rise`, `d-filter-fall`, `s-filter-rise`, `s-filter-fall` |
| Pompage, hachoir | `d-pump`, `s-pump`, `d-gate-16`, `s-gate-16` |
| Échos, espace | `d-dub-echo`, `s-echo-dotted`, `d-room`, `s-cathedral`, `s-shimmer` |
| Vieux son | `d-vinyl`, `d-radio`, `s-old-tape`, `d-crush` |

**FX rythme** (`rhythmFX`, 120 recettes, `--list rhythmfx`) : l'id va dans `"preset"`. Liste par style : [grooves.md](grooves.md)
§ 4. Sans recette, le pad ne fait rien. Pour un effet toujours présent sur **un** rythme : `"drumFX"` sur ce pad.

**Pédale d'expression** (`pedalPreset`, `pedalCycle`, 87 réglages, `--list pedals`) : `cryBaby` wah classique, `funkWah` wah
funk, `volumeSwell` volume, `whammyOctUp` / `whammyOctDown` pitch à l'octave, `diveBomb` plongée, `rotarySpeed` cabine
rotative, `delaySwell` delay, `driveFoot` saturation, `djSweep` filtre, `freeze` nappe, `morph` fondu entre deux sons.

**Guitare → instrument** (`fxMidi`, et `looper` en `"lane": "midi"`) :
- `instrument` : `piano`, `epiano`, `organ`, `church`, `strings`, `synstrings`, `choir`, `pad`, `leadsaw`, `leadsquare`,
  `vibes`, `brass`, `trumpet`, `trombone`, `tuba`, `sax`, `tenorsax`, `flute`, `bass`, `pluck`, `drums`, `perc`
- `chord` : `single`, `octave`, `power`, `major`, `minor`, `dom7`, `min7`, `maj7`, `sus4`, `sus2`, `add9`… (`--list instruments`)

**Auto solo** (`"solo"`) : `style` `simple`, `melodic`, `riffs`, `blues`, `rock`, `hardRock`, `metal`, `punk`, `hero`,
`arpEighth`… ; `scale` `penta`, `blues`, `minor`, `major`, `dorian`, `mixolydian`… (`--list gestures`)

---

## 6. Sons d'effet et grooves par usage

La banque compte **1032 sons**. `--list presets guitar` (ou `voice`, `synth`, `drums`) les donne tous. Un son ne va que sur un
pad de **sa voie**.

| Usage | Voie | `preset` |
|---|---|---|
| Guitare claire, blues | guitare | `bbking`, `clapton-clean`, `srv`, `knopfler`, `hendrix-clean`, `country`, `soundpilot-blues` |
| Guitare saturée, solo | guitare | `acdc`, `slash`, `gnr-sweetchild`, `metallica`, `petrucci`, `garymoore`, `bonamassa` |
| Jazz | guitare | `rolandjazz`, `wes`, `larrycarlton`, `jr-joepass` |
| Acoustique | guitare | `acoustic-folk-sim`, `acoustic-nylon-sim` |
| Nappes à la guitare | guitare | `poly-pad`, `poly-shimmer`, `poly-strings`, `poly-freeze-drone`, `poly-organ` |
| Basse | guitare | `jpj`, `cliffwilliams`, `lemmy`, `motown`, `duckdunn`, `jackbruce` |
| Synthé, électro | synthé | `retrowave-pad`, `synthwave-lead`, `techno-acid`, `dp-around`, `trance-uplift`, `dubstep-wobble` |
| Chant | voix | `voice-clear`, `voice-warm`, `voice-pop`, `voice-rock`, `voice-intimate`, `voice-sublime`, `voice-live-pro` |
| Grande salle, chorale | voix | `voice-hall`, `voice-gospel`, `voice-choir-gospel`, `voice-harm-gospel`, `voice-stadium` |
| Harmonies | voix | `voice-harm-third-up`, `voice-harm-third-down`, `voice-harm-duo`, `voice-harm-trio`, `voice-choir-stack`, `voice-harm-octaves` |
| Duos (deux voix, une de chaque côté) | voix | `voice-duo-octdown`, `voice-duo-octup`, `voice-duo-fifth`, `voice-duo-twosingers`, `voice-duo-megaphone` |
| Parole, podcast, radio | voix | `voice-broadcast`, `voice-clear`, `voice-deess`, `voice-eq-presence`, `voice-lowcut` |
| Personnages, théâtre | voix | `voice-telephone`, `voice-oldphone`, `voice-radio1930`, `voice-megaphone`, `voice-intercom`, `voice-robot`, `voice-monster`, `voice-giant`, `voice-godvoice`, `voice-chipmunk`, `voice-elf`, `voice-alien`, `voice-spectre`, `voice-underwater`, `voice-gramophone` |
| Rap, effets | voix | `voice-rap`, `voice-tune-trap`, `voice-tune-hard`, `voice-duckecho`, `voice-stutter`, `voice-lofi` |
| Batterie au micro | batterie | `drum-kick-punch`, `drum-snare-crack`, `drum-hh-crisp`, `drum-toms-rock`, `drum-oh-air`, `drum-kit-live-pa` |

**Grooves** : 316 (`--list grooves`, détail dans [grooves.md](grooves.md)). Valeurs sûres : `rock_basic`, `rock_halftime`,
`pop_basic`, `pop_ballad`, `funk_basic`, `funk_disco`, `hiphop_boom`, `hiphop_lofi`, `house_classic`, `bossa`, `samba`,
`reggae_onedrop`, `jazz_swing`, `shuffle`, `country_train`, `punk`, `blues_128` (12/8), `waltz` (3/4), `groove_68` (6/8),
`take_five` (5/4). La mesure du groove doit être celle du soundboard.

---

## 7. Réglages communs, LED, raccourcis

Les réglages les plus utiles d'un pad, et la clé à écrire :

| Dans l'app | Clé | Valeurs |
|---|---|---|
| « Action à faire en mode STOP (hors lecture) » | `"instant": true` = « PLAY immédiat » | D'usine, à l'arrêt : boucles, rythmes et accompagnements passent en PRÊT |
| Départ d'un son ou d'une boucle | `settings.playStart` | `immediate`, `nextBeat`, `nextBar`, `bars2`…`bars16`, `cycle` (au pattern) |
| Départ d'une prise | `settings.recordStart` | les mêmes |
| « Calage du lancement » d'un rythme | `settings.tempoLaunch` | `immediate` (d'usine ; si ça joue déjà, à la mesure suivante), `nextBar`, `bars2`, `bars4`, `bars8`, `cycle` |
| « Calage de l'arrêt » | `settings.tempoStop` | les mêmes ; un rythme se coupe net d'usine, écris `cycle` à côté de boucles |
| Longueur d'une prise | `bars`, `patterns` ou `"free": true` | 1 pattern d'usine |
| « Démarrer par un 1, 2, 3, 4 » | `settings.countInStart` | `true` : Tout arrêter, métronome/rythme, accompagnement et leurs cycles |
| « Couper les autres pads » | `exclusive` | `true` : coupe sons, boucles de son **et pistes du looper** ; pas le clic, les rythmes ni les effets |
| « Fondus » | `fadeIn`, `fadeOut` | en secondes : sons, boucles, rythmes, accompagnements |
| Retour perso (casque) | `settings.outputBus: "monitor"` | One-shot, clic, rythmes, accompagnements, fichier MIDI, tap tempo. Pas les boucles |
| « En phase (rejoint la tête de lecture) » + « Calé sur » | `settings.inPhase`, `inPhaseLink: "@3"` | Entre là où en est l'autre boucle |
| Pense-bête du pad | `notes` | texte libre |

Tous les réglages : `--list settings [filtre]`. Quand choisir quel calage : [soundboard-live.md](soundboard-live.md) § 4.

**LED** (« Couleur du pad & LED du pédalier ») : une couleur allumé, une couleur éteint, un clignotement. Couleurs : `off`,
`red`, `green`, `blue`, `amber`, `cyan`, `magenta`, `white`, `orange`, `purple`, `yellow`. D'usine, laisse-les : elles disent
déjà la famille.

| Couleur d'usine | Famille |
|---|---|
| Cyan | Sons, FX boucle |
| Jaune | Boucle et effets guitare / basse |
| Violet | Boucle et effets voix, effets synthé |
| Bleu | Clic, rythmes, décompte, variations de rythme |
| Magenta | Accompagnement, fichier MIDI, Loop partition |
| Orange | Batterie, pédale, freeze, boost, auto solo, bypass |
| Vert | Commandes, volumes, tempo, fonctions de boucle |
| Rouge / vert / violet / jaune | Tout arrêter : ça joue / à l'arrêt / à l'arrêt, programme allumé / à l'arrêt, aucune entrée allumée |
| Couleur du rang | Cycles : bleu, vert, rouge, ambre, cyan, magenta, violet, jaune, orange, blanc |

**Raccourcis** : une touche du clavier par pad et par face (`key`) ; un contrôle MIDI appris (« Contrôleur MIDI » →
« Apprendre », `midi`). Sans réglage, le pad répond au bouton du pédalier de même numéro.

**Cadenas** : tenu 1,5 s, il verrouille le pad. Le pad se joue toujours, mais ne se règle plus et ne se vide plus.
