# Soundboard — concevoir et fabriquer

Le **Soundboard** est une grille de **pads** joués à la souris, au doigt, au clavier ou au pied : un son, une boucle, un rythme,
un effet, un enregistrement. Il sert au live looping, aux bruitages de théâtre, au pédalier d'un guitariste, à une animation.

Ce document aide à **construire** un soundboard. Pour en **jouer** (looper, calage, programme, prises, questions fréquentes) :
[soundboard-live.md](soundboard-live.md). Pour les **listes** (types de pad, outils, modèles, sons) :
[soundboard-ids.md](soundboard-ids.md).

**Sommaire** — 1. Les notions · 2. Par où commencer · 3. Construire dans l'app · 4. Recettes par usage · 5. Ranger, partager,
importer · 6. Fabriquer un fichier (pour l'IA) · 7. Pièges

---

## 1. Les notions

| Notion | Ce que c'est |
|---|---|
| **Soundboard** | Des banques de pads, un tempo, des réglages. Tu en as autant que tu veux. On en change par le **menu du soundboard** : son nom, en jaune, en haut |
| **Banque** | Une page de **12 pads**, au nom libre (« Couplet », « Acte 1 »). Elle se change **à l'écran**, pas au pied. Chaque banque retrouve son dernier tempo, sa mesure et la longueur de son pattern |
| **Les 12 pads** | **1 à 10**, plus **A** et **Z**. Le **Chevron** est le pédalier SoundSetGo à 12 boutons : 1 à 10 jouent les mêmes pads, le 11 joue A, le 12 joue Z |
| **Face B** | 12 pads de plus dans la même banque, sous les mêmes boutons. Elle part d'une copie de la face normale, puis tu la changes. Les deux faces sont indépendantes : la copie d'un pad de boucle est **une autre boucle**, avec sa propre prise |
| **Pattern** | Un nombre de mesures (4 d'usine) qui tourne sans fin. Boucles, rythmes et départs se calent dessus |
| **Calage** | Le moment où un pad part : au clic, au temps, à la mesure, au pattern |
| **PRÊT** | Quand **rien ne joue**, un appui sur une boucle, un rythme ou un accompagnement le met en attente. Il part avec « Tout relancer », ou au deuxième appui |
| **Voie** | Ce qu'un pad écoute ou traite : Guitare/Basse, Voix, Synthé, Batterie |
| **Instantané** | La photo des pads qui jouent et de leurs réglages : un par partie du morceau |
| **Retour perso** | Une sortie à part, pour ton casque : le clic dedans, pas dans la sono |

**La disposition de l'app** : **1** = Tout arrêter, **A** = Accordeur, **Z** = Face B. Garde-la d'un soundboard à l'autre : ton
pied s'y habitue. Pas besoin de face B ? Mets en **Z** ce qui te manque : Enregistrer, Tap tempo, Morceau suivant ou
Volume looper.

**Pour t'entendre et pour boucler : allume d'abord un pad de son.** C'est un pad d'effet, ou un pad **BYPASS** pour jouer sans
effet ; un pour la guitare, un pour la voix.
- **Mac, iPad** : sans lui, l'instrument est muet dans le soundboard. Sur Mac, la boucle de guitare s'enregistre alors **vide**.
- **PC** : l'instrument garde l'état du rack (FX, BYPASS ou MUTE) jusqu'au premier pad d'effet ; couper le dernier pad d'effet
  guitare met le rack en MUTE. Un seul pad de son reste allumé à la fois : allumer la voix éteint
  celui de la guitare. Pour garder les deux, déclare les deux entrées et rends l'autre instrument audible dans « Mixage »
  (icône haut-parleur de sa ligne).

Donc, sur tout soundboard avec des boucles, pose ces pads **sur la même face** que les boucles. Si « Tout relancer » est
**jaune** avec « Aucune entrée activée », c'est qu'aucun n'est allumé.

---

## 2. Par où commencer

| Ta situation | Le plus simple |
|---|---|
| Un usage courant | Un **modèle** de l'app : 21 au choix, voir [soundboard-ids.md](soundboard-ids.md) § 3 |
| Tu as déjà un soundboard proche | « Copier un soundboard », dans la même fenêtre |
| Tu as un dossier de sons | « Créer des pads depuis des sons… » |
| Tu as des boucles au même tempo | « Créer depuis des loops en phase (DJ)… » |
| Un besoin précis, beaucoup de pads | Un fichier fabriqué (§ 6), puis importé (§ 5) |

**Pour l'IA, avant de concevoir** : s'il veut être guidé pas à pas, ou prépare un morceau complet, suis l'entretien de
[guided-creation.md](guided-creation.md) § 3. Sinon demande au plus trois choses :
1. Quel usage, et qui appuie : au pied, au clavier, au doigt ?
2. Que faut-il boucler ou traiter : guitare, basse, voix, clavier ?
3. Y a-t-il un clic, et qui doit l'entendre ?

---

## 3. Construire dans l'app

**Créer.** Menu du soundboard → « Nouveau soundboard » → un nom → « D'où part ce soundboard ? » :
- **Vierge** : deux banques, avec Tout arrêter, Accordeur et Face B déjà posés ;
- **Copier un soundboard** : les sons sont partagés avec l'original ;
- **un modèle**, par usage ou par musicien.

« Ajouter ces outils » complète les cases libres. En mode d'affichage **Simple**, tu coches plutôt tes besoins (chanter, jouer
de la guitare, des boucles…) et l'app compose le soundboard.

**Régler un pad.** La roue ⚙ sous le pad, ou un clic sur un pad vide, ouvre « Configurer le pad » :
1. « Type de pad » ;
2. son contenu : un fichier son, un effet, un rythme ;
3. son nom, sa touche, sa couleur, et au besoin des « Notes ».

**Partir de tes sons.** « Créer des pads depuis des sons… » prend plusieurs fichiers ou un ZIP. Chaque son devient un pad, rangé
par catégorie, dans les cases 2 à 10, puis sur la face B, puis dans les banques suivantes. Sur PC, cette commande n'existe que
dans l'application, pas dans un navigateur.

**Écrire le mode d'emploi.** Bouton « Infos soundboard » → « Modifier ». « Décrire les pads » rédige une première version.
Le texte s'ouvre à la première ouverture du soundboard, jusqu'à « Ne plus afficher » ; jamais pendant que ça joue, ni
en mode Concert.

**Avant la scène** :
- essaie chaque pad, puis « Égaliser les niveaux » ;
- mesure la latence une fois par interface, si tu fais des boucles ;
- verrouille les pads finis : cadenas tenu 1,5 s. Pas avant : un pad verrouillé ne se règle plus.

---

## 4. Recettes par usage

Sauf mention contraire : **1** Tout arrêter, **A** Accordeur, **Z** Face B. Les recettes donnent le reste. Les identifiants sont
des sons et des rythmes de l'app.

### 4.1 Live looping solo, guitare et voix

| Pad | Contenu |
|---|---|
| 1 | Tout arrêter, avec « Démarrer par un 1, 2, 3, 4 » |
| 2, 3 | Loop Audio Guitare/Basse ; double appui = ajouter une couche |
| 4 | Loop Audio Voix |
| 5 | Cycle d'effets guitare : clair, crunch, solo |
| 6 | FX voix au choix `voice-warm` |
| 7 | Métronome, en retour perso |
| 8 | Rythme `pop_basic`, lancement et arrêt au pattern |
| 9, 10 | Annuler, Enregistrer |
| Face B | FX BONUS (delay + réverb), Boost, Gestion du rythme, BYPASS, harmonie, Tap tempo, Effet au hasard |

Règle « Synchro » entre les boucles : le pad 2 donne la longueur. Pour démarrer : **5 et 6** (tes sons), 7 (PRÊT),
2 (REC EN ATTENTE), puis 1. Déclare la guitare **et** le micro dans « Entrées & Sorties ».
Description complète : `looper-solo.json` ([examples.md](examples.md)).

### 4.2 Guitariste de groupe

| Pad | Contenu |
|---|---|
| 2 à 5 | 4 sons : couplet, refrain, solo, ambiance |
| 6 | Boost (solo) |
| 7 | FX BONUS : delay + réverb |
| 8 | Freeze (nappe tenue) |
| 9 | MUTE / BYPASS / FX, pour changer de guitare |
| 10 | Morceau suivant |

Un soundboard ou une banque par morceau, lié à la setlist : en mode Concert, le bon revient tout seul.

### 4.3 Couplet, refrain, pont en un seul pad

Prépare chaque partie : lance ses pads, puis « Instantanés » → « Prendre l'instantané ». Pose un **Cycle d'instantanés** :
chaque appui passe à la partie suivante. Si seul le son de guitare change, un **Cycle d'effets** (jusqu'à 10 sons) suffit. Pour
que le morceau se déroule sans toi, c'est le **programme** : [soundboard-live.md](soundboard-live.md) § 9.

### 4.4 Groupe avec un batteur au clic

| Pad | Contenu |
|---|---|
| 2 | Décompte, puis « Tout lancer » |
| 3 | Métronome, en retour perso : le casque du batteur |
| 4 à 7 | Sample boucle : séquences et nappes, départ au pattern |
| 8 | Accompagnement |
| 9 | Allonger le pattern : un solo qui dure |
| 10 | Enregistrer |

Mets 3 à 7 en PRÊT, puis appuie sur 2 : ils partent ensemble après le décompte. Vérifie avant le concert que le clic
**ne sort pas** dans la sono.

### 4.5 Rythmes au pied, sans batteur

| Pad | Contenu |
|---|---|
| 2 | Cycle de tempo/rythme : couplet, refrain, pont |
| 3 | Gestion du rythme : court = break, double = pause, long = fin |
| 4 | Allonger le pattern |
| 5 | FX rythme (ex. `studio-54`) |
| 6 | Cycle d'effets guitare : à allumer avant de boucler |
| 7 | Loop Audio Guitare/Basse |
| 8 | FX boucle, filtre qui monte (`d-filter-rise`) |
| 9, 10 | Ajuster le tempo, Enregistrer |

### 4.6 DJ, transitions, soirée

- **2 à 10** : Corne de brume, Riser long, Impact profond, Cymbale inversée, Arrêt bande, Sub drop, Laser, Scratch combo,
  Sirène. **A** : Volume looper.
- **Face B** : des **Sample boucle** de la bibliothèque, départ au pattern. « Couper les autres pads » sur celles qui se remplacent.
- Avec tes propres boucles : « Créer depuis des loops en phase (DJ)… ».

### 4.7 Théâtre, bruitages, régie

- **Une banque par acte**, les pads **dans l'ordre des tops**, touches 1 à 9 et 0.
- Bruitages : **Sample one-shot**. Ambiances (pluie, vent, horloge) : **Sample boucle**, en « PLAY immédiat » et départ au clic.
- **Le noir** : un pad de son muet avec « Couper les autres pads », pas « Tout arrêter » (voir § 7).
- Voix de personnage : FX voix au choix, `voice-telephone`, `voice-godvoice`, `voice-monster`.
- Fin d'ambiance en douceur : un fondu de fin sur le pad, et un deuxième appui pour l'arrêter.

Ici les tops occupent tous les pads, sans Tout arrêter ni Accordeur. Description complète : `theatre-regie.json` ([examples.md](examples.md)).

### 4.8 Animation, quiz, jeu

- **1 à 4** : Bonne réponse, Faux, Top départ, Fin du temps. **5 à 8** : Applaudissements, Roulement, Victoire, Trombone triste.
- **9** : tic-tac en boucle, « PLAY immédiat ». **10** : Silence, comme le noir du théâtre.
- **A** : voix d'annonce `voice-broadcast`. **Z** : Volume looper.
- « Couper les autres pads » sur les réponses : elles arrêtent le tic-tac.

Description complète : `animation-quiz.json` ([examples.md](examples.md)).

### 4.9 Podcast, radio

- **1 à 5** : jingle d'intro, jingle de rubrique, virgule, applaudissements, jingle de fin.
- **6** : tapis musical, Sample boucle en « PLAY immédiat », avec des fondus. **7** : Volume looper, pour le baisser sous la voix.
- **8** : `voice-broadcast`. **9** : `voice-telephone`, l'auditeur au bout du fil. **10** : Enregistrer.
- « Couper les autres pads » sur les jingles : ils arrêtent le tapis.

### 4.10 Cours de musique

- **2** : Métronome. **3** : Cycle de tempo/rythme, du plus simple au plus dense. **4** : Ajuster le tempo.
- **5** : BYPASS ou un son, pour entendre l'élève. **6** : Loop Audio, l'élève joue sur la grille du prof. **7** : Fonction de boucle « Vitesse ÷2 », pour travailler un passage.
- **8** : Annuler. **9** : Décompte. **10** : Enregistrer, pour réécouter.

### 4.11 Chorale, culte

- **2 à 5** : `voice-clear`, `voice-hall`, `voice-harm-third-up`, `voice-choir-gospel`. **6** : nappe à la guitare `poly-pad`.
- **7** : Métronome en retour perso. **8** : Afficher les paroles. **9** : Enregistrer. **10** : Morceau suivant.

### 4.12 Karaoké, soirée chant

- **2 à 6** : `voice-pop`, `voice-hall`, `voice-tune-soft`, `voice-harm-third-up`, `voice-double`. **7** : Afficher les paroles.
- **8, 9** : Applaudissements, Ovation. **10** : Enregistrer. **Face B** : voix drôles, `voice-chipmunk`, `voice-monster`,
  `voice-robot`.

### 4.13 Musicien de rue

- **2, 3** : Loop Audio Guitare/Basse. **4** : Loop Audio Voix. **5** : Annuler. **6** : Rythme `hiphop_lofi` ou `bossa`.
- **7** : `voice-warm`. **8** : `acoustic-folk-sim`. Allume-les avant de boucler. **9** : Volume looper. **10** : Menu de fonctions, 12 actions de boucle au pied.

### 4.14 Mariage, cérémonie

- **1 à 4** : tes musiques en Sample one-shot (entrée, sortie, bal, gâteau), avec « Couper les autres pads » et un fondu de fin.
- **5, 6** : Applaudissements, Roulement + cymbale. **7** : ambiance en boucle, « PLAY immédiat ».
- **8** : `voice-broadcast`. **9** : Volume looper. **10** : Silence, comme le noir du théâtre.

### 4.15 Batteur, percussionniste, clavier

Pars des modèles **Batterie (3 banques)**, **Percussionniste** ou **Clavier / synthé** : ils sonnent déjà. Ajoute un Décompte
et un Métronome en retour perso.

---

## 5. Ranger, partager, importer

**Ranger.** Menu du soundboard → « Classer / éditer les soundboards… » : crée des catégories, glisse les soundboards dedans.
Sur chaque ligne, renomme, duplique ou supprime **sans ouvrir** le soundboard.

**Exporter.** Menu du soundboard → « Exporter ce soundboard… » : un fichier `.sbpack`, **avec les sons** des pads.
Fais-le avant un grand changement, et avant un concert : c'est ta copie de sécurité.

**Importer**, sur Mac, iPad et PC :
1. menu du soundboard → « Importer un soundboard… » ;
2. choisis le `.sbpack` (ou le `.zip`) ;
3. il s'ajoute **à côté** des autres. L'importer deux fois en fait deux.

Sur iPad, tu peux aussi ouvrir le fichier depuis Fichiers ou AirDrop. « Ce fichier n'est pas un paquet de soundboard. » :
ce n'est pas le bon fichier, ou il est abîmé.

**Ne voyagent pas** : tes accompagnements, tes effets et scènes créés par toi, tes fichiers MIDI, tes paroles, le
branchement de ton interface. À re-choisir sur l'autre appareil.

**Vider.** « Vider le soundboard » garde Tout arrêter, l'accordeur, la Face B et les pads verrouillés. **Supprimer** propose
d'abord « Exporter d'abord… ».

---

## 6. Fabriquer un fichier (pour l'IA)

`scripts/make_sbpack.py` (Python 3.8 ou plus, rien à installer) change une description JSON en `.sbpack`. Il vérifie tout,
donne **toutes** les erreurs en une fois et refuse un type, une recette ou un son de bibliothèque inconnu, ou un son d'usine
posé sur la mauvaise voie. Pour un son d'effet ou
un groove inconnu, il **prévient** seulement (ce peut être une création de l'utilisateur) : lis les lignes « attention ».

```
python scripts/make_sbpack.py description.json "Mon soundboard.sbpack"
python scripts/make_sbpack.py --check "Mon soundboard.sbpack"
python scripts/make_sbpack.py --list QUOI [FILTRE]
python scripts/make_sbpack.py --help                      tout le format, clé par clé
```

`QUOI` : `types`, `tools`, `leds`, `settings`, `presets`, `grooves`, `rhythmfx`, `loopfx`, `pedals`, `instruments`,
`gestures`, `samples`, `loops`. La 1ʳᵉ colonne est ce qu'on écrit. **N'ouvre pas `catalog.json`** (plus de 150 Ko) : `--list` avec
un filtre donne la même chose en quelques lignes, par exemple `--list grooves shuffle`.

```json
{"name": "Duo du samedi", "bpm": 96, "signature": "4/4", "cycleBars": 4, "looperMode": "free",
 "info": "Deux boucles, un rythme et deux parties de morceau.\n\n1 · Départ / Arrêt — décompte, puis tout part…",
 "banks": [{"name": "Live",
   "pads": {
     "1": {"type": "stopAll", "label": "Départ / Arrêt", "settings": {"countInStart": true}},
     "2": {"type": "loopGuitar", "label": "Boucle guitare", "gestures": {"double": "overdub"}},
     "3": {"type": "loopVoice", "label": "Chœurs", "patterns": 2},
     "4": {"type": "rhythm", "label": "Batterie", "groove": "pop_basic",
           "settings": {"tempoLaunch": "cycle", "tempoStop": "cycle"}},
     "5": {"type": "rhythmControl", "label": "Break / pause / fin"},
     "6": {"type": "fxCycle", "label": "Mes sons", "cycle": ["clapton-clean", "acdc", "gnr-sweetchild"]},
     "7": {"type": "loopFX", "label": "Filtre", "preset": "d-filter-rise", "targets": ["@2", "@3"]},
     "8": {"type": "loop", "label": "Pluie", "library": "Ambiance › Pluie", "instant": true},
     "9": {"type": "configCycle", "label": "Couplet / Refrain", "cycle": ["Couplet", "Refrain"]},
     "10": {"type": "voicePick", "label": "Voix chaude", "preset": "voice-warm"},
     "A": {"type": "tuner", "label": "Accordeur"},
     "Z": {"type": "faceB", "label": "Sons / Boucles"}},
   "faceB": {"2": {"type": "fxBonus", "label": "Delay + réverb", "bonus": ["delay", "reverb"]}, "3": null}}],
 "snapshots": [{"name": "Couplet", "pads": ["@2", "@4", "@6", "@10"]},
               {"name": "Refrain", "pads": ["@2", "@3", "@4", {"pad": "@6", "slot": 2}, "@10"]}]}
```

**À toujours faire**
- **`info`** : le mode d'emploi que l'utilisateur lira en premier. Deux phrases sur l'usage, comment démarrer, puis une ligne
  par pad avec son geste.
- **Les noms** (`label`) dans la langue de l'utilisateur, courts.
- **Recopier la liste « À faire dans l'app après l'import »** que le script imprime : sons de bibliothèque à choisir, retour
  perso à régler, accompagnement à poser.

**Les clés utiles**

| Besoin | À écrire |
|---|---|
| Désigner un autre pad | `"@3"` même face, `"@3b"` face B, `"@B:3"` banque B |
| Case de la face B vide | `null`. Case **absente** de `faceB` = copie de la face normale ; pour un pad de boucle, une autre boucle, vide |
| S'entendre, sans effet | `"fxBypass"` pour la guitare, `"effectBypassVoice"` pour la voix |
| Rythme qui part et s'arrête au pattern | `"settings": {"tempoLaunch": "cycle", "tempoStop": "cycle"}`. Sans cela : départ à la mesure suivante si ça joue déjà, arrêt net à l'appui |
| Tout arrêter coupe aussi guitare et voix | `"settings": {"stopAllCutsInputs": true}` sur le pad `stopAll` |
| Mesure du morceau | `"signature": "6/8"` : celle du rythme, sinon il se décale (le script prévient) |
| Son fourni par l'utilisateur | `"file": "jingle.wav"`, chemin relatif à la description |
| Petit bip fabriqué | `"tone": {"wave": "sine", "freq": 880, "seconds": 0.3, "repeat": 3, "gap": 0.2}` |
| Son de la bibliothèque | `"library": "Rubrique › Nom"` : le pad arrive vide et nommé |
| Noir, silence | `{"type": "oneShot", "label": "Noir", "silence": true}` |
| Partir dès l'appui | `"instant": true`, sur toute ambiance ou tapis |
| Longueur d'une prise | `"bars": 4`, `"patterns": 2` ou `"free": true` |
| Boucle jouée par un instrument | `"type": "looper", "lane": "midi", "instrument": "piano"` (Mac et PC) |
| Le morceau entier joué tout seul (intro, couplet, refrain…) | `"program"` : ses parties, leur longueur, ce qui joue ([guided-creation.md](guided-creation.md) § 5) |
| Doublage (seconde guitare) | `"type": "doubleGuitar"` |
| Guirlande lumineuse sur le pédalier | `"type": "lightShow"` : arc-en-ciel d'usine, le reste se règle dans l'app |
| Décompte qui lance tout | `"type": "countIn", "then": "launchAll"` |
| Rythme sans grosse caisse, plus swing | `"mute": ["kick"]`, `"swing": 0.3` |
| Clic | `"click"` : `classic`, `woodblock`, `digital`, `hihat`, `sticks`, `crossStick`, `clave` |
| Kit | `"kit"` : `gs`, `tr808`, `tr909`, `analog`, `acoustic`, `percussion` |

Un cycle prend **1 à 10** éléments ; `"none"` y ajoute une étape « Aucun ». Les instantanés se citent par leur nom.

**Ce qui ne s'écrit pas** : accompagnements, fichiers MIDI, paroles, scènes et effets de l'utilisateur. Le pad arrive réglé
mais vide.

**Exemples à copier** : `looper-solo.json`, `theatre-regie.json`, `animation-quiz.json`, `morceau-programme.json` (avec un programme), dans [examples.md](examples.md).

**Si tu ne peux pas lancer le script** : donne un tableau pad par pad (numéro, type, nom, réglage, son) et la marche à suivre
du § 3. N'écris jamais un `.sbpack` à la main.

**PC dont l'app est trop ancienne** pour avoir « Importer un soundboard… » : la mettre à jour. En dernier recours,
`--install-pc` ajoute le soundboard aux données de l'app, **application fermée**, avec une copie de sauvegarde.

---

## 7. Pièges

- **« Mon ambiance ne part pas au premier appui »** : rien ne jouait, le pad est en PRÊT. Choisis « PLAY immédiat » dans
  « Action à faire en mode STOP (hors lecture) ».
- **« Le pad part plusieurs secondes après »** : il attend la fin du pattern. Mets son départ au clic.
- **« Tout arrêter a tout relancé »** : rien ne jouait, il fait alors l'inverse.
- **« Tout arrêter n'a pas coupé mon jingle »** : quand seuls des sons one-shot jouent, il lance le pattern et les laisse finir.
  Pour un vrai noir, il faut un son muet avec « Couper les autres pads ». Il coupe sons et boucles, pas le clic, les
  rythmes ni les effets.
- **« On ne m'entend pas », « ma boucle est vide »** : aucun pad de son n'est allumé. Allume un pad d'effet ou BYPASS, puis
  recommence la prise (§ 1).
- **« L'effet reste allumé après Tout arrêter »** : c'est voulu pour la guitare et la voix. Sinon, coche « Couper aussi les
  pads d'entrée » dans le pad (`stopAllCutsInputs`) ; « Tout relancer » rallume alors ceux qui étaient allumés.
- **« Ma boucle a disparu sur la face B »** : c'est un autre pad, avec sa propre prise. Reviens sur la face normale.
- **« Un jingle a coupé mes boucles »** : il est réglé sur « Couper les autres pads ».
- **« On entend le clic dans la sono »** : le retour perso n'est pas réglé. Bouton « Monitor », en haut. Sur Mac : un deuxième
  appareil ou les sorties 3/4. Sur iPad et PC : une paire 3/4 ou plus ; le bouton n'apparaît que si l'interface a plus de deux
  sorties.
- **« Un pad d'effet ne fait rien »** : pas de son choisi, mauvaise voie, ou rack sur MUTE.
- **« Ma touche ne marche plus »** : une touche ne sert qu'à un pad par face. La donner à un autre la retire au premier.
- **« Les boucles sont décalées »** : mesure la latence, puis vérifie le calage ([soundboard-live.md](soundboard-live.md) § 13).
