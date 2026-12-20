# SoundSetGo — les modules : le groupe, le soundboard, les commandes communes

Pour **expliquer** un module : à quoi il sert, comment faire, les pièges. Noms de boutons : ceux de l'app en français.

| Fichier | Contenu |
|---|---|
| **modules.md** (ici) | Le menu complet · Différences Mac / iPad / PC · Navigation · **1. Le groupe** · **2. Soundboard** · **7. Commandes communes** : barre du haut, branchement, calibrage, mode Concert, panneaux flottants, raccourcis, annuler, pédalier, Réglages, formats de fichiers |
| [modules-2.md](modules-2.md) | **3. Les instruments** · **4. Outils** · **5. Conseils** · **6. Aide** · **8. Quel module pour quel besoin ?** |
| [soundboard-live.md](soundboard-live.md), [rack-live.md](rack-live.md) | jouer avec le soundboard ; jouer avec les racks d'effets |
| [getting-started.md](getting-started.md) | installer, affichage facile / expert, comptes, sauvegardes, transferts, plugins |

## Le menu complet

Le même sur Mac, iPad et PC. *(G)* = gratuit sur Mac et iPad ; le reste demande SoundSetGo Pro. Le PC n'a pas d'abonnement.

| Rubrique | Section | Outils |
|---|---|---|
| **Le groupe** (The band) | Groupe & répertoire | Gestion groupe *(G)*, Setlist *(G)*, Enregistrements |
| | Scène & plans | Plan du local répétition, Plan de scène |
| | Balances (Soundcheck) | Régler la table de mixage, Balance guidée pas à pas, Balance répète, Balance concert, Retrouver ma balance, Balance table de mixage |
| | Agenda & lieux | Journal de répètes, Journal de concerts, Carnet de salles, Coach de répète |
| | Docs, matos & logistique | Rider technique, Matos, Entretien du matos, Trésorerie |
| **Favoris** | | les outils marqués d'une étoile |
| **Soundboard** | | Soundboard |
| **Les instruments** | Rack FX | Effets guitare & basse, Effets voix, Effets synthé, Effets batterie |
| | Accorder | Accordeur *(G)*, Accordages alternatifs, Bourdon |
| | Régler l'instrument | Réglage guitare, Micros guitare, Accordage batterie, Micro Voix |
| | Rythme | Métronome *(G)*, Accompagnement *(G)* |
| | Entraînement / Cours | Cours de chant, Cours de batterie, Oreille musicale, Repiquage |
| | Théorie & partitions | Gammes & modes *(G)*, Accords *(G)*, Transposition, Partition & tablature |
| | Jeu live | Niveaux & effets, Mode DJ, Paroles automatiques, Jouer sur bande |
| **Outils** (Tools) | Pièce & calculs | Calcul Longueur Son *(G)*, Mesure & correction de pièce, Test salle |
| | Analyse spectrale | Mode pro, Analyseur RTA, Spectrogramme |
| | Niveau & sonie | Sonomètre (SPL) *(G)*, Dosimètre auditif, Sonie & référence |
| | Enregistrer & écouter | Enreg studio *(G)*, Découpage de répète, Lecteur audio |
| | Câbles · Divers | Testeur de câbles · Simon rythmique |
| **Conseils & problèmes** | | Base de conseils *(G)* |
| **Aide** (Help) | | Aide : quels outils pour moi ? *(G)* |

**Un outil manque dans le menu ?** L'app est en mode facile : « Plus d'outils » en bas du sous-menu, ou Réglages → « Niveau de l'app » →
Mode expert (détails : [getting-started.md](getting-started.md), § 3).

## Différences entre Mac, iPad et PC

| | Mac | iPad | PC |
|---|---|---|---|
| Plusieurs instruments joués ensemble, chacun ses effets | oui | oui | oui, un rack par famille (guitare/basse, voix, synthé, batterie) ; batterie : un micro à la fois |
| Carte son | une par module si on veut | celle de l'iPad | une principale, plus une seconde carte d'entrée ou de sortie ; pilotes ASIO |
| Enregistrer vers un DAW | oui | non | oui |
| Couper les sons du système | oui | non : allumer Ne pas déranger | oui |
| Plugins tiers dans le rack | Audio Unit | Audio Unit | VST3 |
| Compte SoundSetGo en ligne, abonnement | oui | oui | non |
| MIDI Bluetooth | non | oui | non |
| Transcrire une prise en paroles, nettoyer une prise | oui | oui | non |
| Taille du texte réglable | oui | oui | non |

Sur PC, la voix se tait d'origine quand on est sur la page guitare, et l'inverse : c'est un réglage, pas une panne.

## Navigation

- **Groupe actif** : la pastille sous le logo. Setlists, journaux, balances et plans suivent ce groupe.
- **Favoris** : l'étoile d'un outil l'y épingle ; on les range en les glissant.
- **Tuto** : « par où commencer », ouvert à la première visite d'un module. Le « ? » ouvre l'aide de la page.
- **Réglages** : en bas de la barre latérale, sous les trois boutons d'affichage (Simple, Visuel, Expert).
- **En mode Visuel**, survoler une icône donne son nom et son rôle.

---

## 1. Le groupe (The band)

Tout part du **groupe actif** et de son **effectif** (rôles, micros, amplis, retours). Le remplir avec soin : plans, rider, matos et
balances s'en déduisent.

### Groupe & répertoire

#### Gestion groupe (Band manager)
- **Créer** : « Créer un groupe », puis « Ajouter un musicien » : rôles (plusieurs possibles), micro, ampli, retours, couleur. Marquer un
  musicien absent le retire des calculs sans l'effacer. « **Sauvegarder** » après une modification.
- **Envoyer la fiche du groupe** : « **Partager la fiche** » (PDF, plan inclus si on veut).
- **Copier le groupe sur une autre machine** : « Exporter le groupe » → fichier `.soundpilot`, prises comprises ; là-bas, « Importer un
  groupe ».
- **Protéger** : carte « Compte et mot de passe », en bas.
- ⚠️ « Supprimer le groupe » efface TOUT (setlists, prises…) sans retour possible : l'exporter d'abord.

#### Setlist
- **Préparer** : « Nouvelle setlist », puis les titres : style, tempo, tonalité, capo, durée, accordage, paroles. Glisser la poignée ☰
  pour changer l'ordre.
- **Aller plus vite** : « Importer » accepte un répertoire collé, un titre par ligne (`Titre - Auteur`, ou
  `Titre | Auteur | Tonalité | BPM`). « Reprendre un titre » va en chercher dans les autres setlists.
- **Accordages** : une puce signale chaque changement d'accordage d'un morceau à l'autre.
- **Lier un soundboard** à un morceau, banque comprise : « Soundboard par défaut ». « Sélection multiple » le fait pour plusieurs titres.
- **Pendant le set** : « **Appliquer** » donne le style aux balances et le tempo au métronome ; « **Mode Concert** » enchaîne tout (section 7).
- **Comparer les versions** d'un morceau : « Versions du morceau » réunit toutes ses prises.
- **Paroles et accords** : import et export ChordPro ; « Transcrire une prise » (Mac, iPad). Imprimer : « Exporter la setlist (PDF) ».

#### Enregistrements (Recordings)
- « Ajouter » crée une **idée** (un dossier avec un nom et des notes). Une prise sans dossier va dans celui du jour.
- Glisser une prise sur un dossier pour la ranger ; la **rattacher à un morceau** l'ajoute à ses versions.
- « **Rechercher un dossier ou une prise** » filtre la liste. Une prise « disparue » est souvent seulement filtrée : « Tout afficher ».
- « Nettoyer la prise » coupe les passages sans musique (Mac, iPad).
- Prise supprimée par erreur : annuler tout de suite. Fichier audio perdu de vue : Gestion des fichiers → Prises enregistrées → « fichiers
  sans prise ».

### Scène & plans

#### Plan du local répétition · Plan de scène
Le même éditeur, pour le local et pour la scène.
1. Entrer les dimensions ; sur scène, déformer les coins si besoin.
2. Glisser et **orienter** musiciens, amplis, retours et façade : l'orientation décide qui entend quoi.
3. Lire les conseils : « Pourquoi ce placement ? », « Où je me mets ? », confort d'écoute, niveaux par musicien.
4. Exporter le plan en PDF, à joindre au rider.

À savoir : un ampli non repris dans la sono peut suffire dans un petit lieu, pas dans un grand ; le plan le signale.

### Balances (Soundcheck)

Principe : **un seul micro** au point d'écoute ; l'app dit quoi monter ou baisser. Un micro de mesure étalonné rend les dB plus justes.

#### Régler la table de mixage (Set up the mixer)
Pour que l'interface ne sature pas l'entrée de la table ou de la sono.
1. **Ta table** : « Sono avec bouton PAD, sans GAIN », « Table avec bouton GAIN » ou « Table numérique ».
2. **Le branchement** : un câble **jack** sur l'entrée **LINE**, ni XLR ni « INST » ; PAD enfoncé, gain au minimum, +48 V éteint. « Bip »
   trouve la tranche.
3. **La tranche à plat** : EQ au milieu, effets et compresseur à zéro, volumes à zéro.
4. **Le niveau d'entrée** : « Envoyer le signal ». ⚠️ Il est **très fort** : volume des tranches et volume général à zéro d'abord.
   Monter le gain jusqu'au témoin PEAK, puis revenir un peu en arrière ; −6 dB sur une table numérique.
5. **Le volume**, puis **La voix** : coupe-bas, ni compresseur ni réverb de la table.
6. **C'est réglé** : photographier la table.

**Son propre au casque mais sale dans la sono = l'entrée de la table sature.** Seule l'entrée XLR micro est libre : déclarer la sortie
en entrée « Micro », l'app la baisse de 30 dB.

#### Balance guidée pas à pas (Step-by-step guided soundcheck)
La balance du groupe de A à Z (ancien « Guide pas à pas »). Express (≈ 10 min) ou Poussé (≈ 25 min), en répète ou en concert.
1. Préparation. 2. Silence : tout le monde se tait. 3. Acoustique (peut se passer). 4. **Chaque musicien joue seul** quand l'app le
demande ; un instrument passé peut être repris. 5. Tout le groupe joue. 6. Diagnostic : commencer par « **À corriger en premier** ».

Corriger en gardant le même volume qu'à la mesure, puis « Mémoriser ».

#### Les autres balances

| Module | À quoi il sert | Comment faire |
|---|---|---|
| **Balance répète** (Rehearsal balance) | qui entend quoi dans le local | Express : micro au centre. Poussé : poser le micro à la place de chacun. Baisser ce qui est trop fort plutôt que monter le reste |
| **Balance concert** (Concert balance) | le son de façade | micro dans le public, refrain chargé, suivre les flèches. Poussé : plusieurs points, moyennés. « Ring-out (chasse au larsen) ». Remesurer salle pleine |
| **Retrouver ma balance** (Recall my balance) | revenir à un réglage qui sonnait | choisir une balance mémorisée, faire jouer, suivre « monter / baisser » |
| **Balance table de mixage** (Mixing-desk balance) | doser le mix de la console, écouté par câble | une sortie de la console vers l'entrée audio ; capturer une voie à la fois, puis le mix entier |

Balance répète et Balance concert ont besoin des instruments isolés : les enregistrer d'abord dans la Balance guidée.

### Agenda & lieux

| Module | À quoi il sert | À savoir |
|---|---|---|
| **Journal de répètes** (Rehearsal journal) | une entrée datée par répète | faire une mesure de salle avant de créer l'entrée pour en garder le score |
| **Journal de concerts** (Gig journal) | les dates : statut, lieu, contact, horaires, cachet, setlist prévue | feuille de route et dossier d'avance en PDF, facture, agenda `.ics` |
| **Carnet de salles** (Venue book) | accès, courant, sono, historique du lieu | concerts et balances se regroupent **par nom de salle** : écrire toujours le même |
| **Coach de répète** (Rehearsal coach) | le plan du soir | morceaux délaissés en tête (vert ≤ 10 jours, orange ≤ 21, rouge au-delà) ; cocher ce qui a été travaillé |

### Docs, matos & logistique

| Module | À quoi il sert | À savoir |
|---|---|---|
| **Rider technique** (Tech rider) | la fiche pour la salle : patch, micros, 48 V, retours | déduit de l'effectif ; ajouter ses demandes, exporter en PDF avec le plan de scène |
| **Matos** (Gear) | tout ce qu'il faut pour jouer | un statut par ligne : possédé, organisateur, à louer, manquant ; « Depuis les rôles » complète après un changement d'effectif |
| **Entretien du matos** (Gear maintenance) | cordes, peaux, piles, lampes | date de pose et durée de vie : orange, puis rouge |
| **Trésorerie** (Treasury) | cachets et frais, solde par membre | voir ci-dessous |

**Trésorerie** : « Ajouter » une recette ou une dépense, avec qui a avancé l'argent ; le partage se fait à parts égales entre musiciens
actifs. Un cachet promis se saisit **en attente** : il compte dans le solde prévu, pas dans les parts, jusqu'à « **Marquer réglé** ». Les
retards sont signalés. Mode expert : échéances, qui est concerné par un frais, plan de règlement, détail par catégorie.

---

## 2. Soundboard

La grille de pads : sons, boucles, rythmes, accompagnement, effets. L'outil de scène central.
- **12 pads** par banque (dix, plus A et Z), une **Face B** par banque, autant de banques et de soundboards qu'on veut.
- **Remplir un pad** : cliquer un pad vide et choisir son type (74 types, en 6 rubriques, chacun expliqué). L'engrenage sous le pad le règle.
- **Jouer** : clic, touche du clavier ou pédalier.
- **Partir d'un modèle** : menu du soundboard → « Nouveau soundboard » (21 modèles, par usage ou par musicien).
- **Partager** : même menu, « Exporter ce soundboard… » / « Importer un soundboard… » (`.sbpack`, sons compris ; Mac, iPad et PC).
- **Boucles décalées** : pastille « Latence », à l'oreille ou par la mesure. À refaire si l'interface, le pilote ASIO ou la fréquence change,
  pas pour le tampon ([détail](audio-setup.md#la-mesurer-pour-caler-les-boucles)).

Jouer, boucler, programmer un morceau, utiliser le pédalier : [soundboard-live.md](soundboard-live.md). Concevoir ou fabriquer un soundboard :
[soundboards.md](soundboards.md).

---

## 7. Commandes communes à tous les modules

### La barre du haut (Entrées / Sorties)

| Élément | Ce qu'il dit, ce qu'il fait |
|---|---|
| **Entrées / Sorties** | un seul bouton pour l'interface, l'entrée et la sortie. Menu : panneau complet, mixage, entrée, « Assistant pas à pas » ; sur Mac et iPad, aussi les configurations enregistrées (sur PC, elles sont dans le panneau) |
| **Calibrages** | orange tant que rien n'est calibré |
| **48 / 96 kHz** | la fréquence ; en mode partagé, Windows l'impose |
| **Latence** | tampon et mesure ; orange = « Latence non mesurée » |
| **Guitare coupée** | « Guitare → instrument » fait taire la guitare ; un clic la rétablit |
| Décrochages | coupures de l'interface, avec conseils |
| **Pédalier** | branché ou non ; ouvre la vue de ses boutons |
| **Anti-larsen** | un clic protège tous les sons de voix ; menu : sensibilité, profondeur, et la **guitare** (« Coupé », « Surveiller » ou « Protéger ») |
| Sons système | coupe les bips de l'ordinateur (pas sur iPad) |
| Processeur | la charge ; trop haute = craquements |

Sur iPad, la barre n'apparaît que dans les modules qui écoutent ou qui jouent. En mode facile, certains éléments sont cachés.

### Entrées & Sorties
Le panneau dit ce qui est branché sur chaque prise, et où part chaque son.
- **Trouver une prise** : jouer et regarder les vu-mètres des entrées ; « Bip » pour les sorties.
- **Baffle simulé** : une coche par sortie, posée d'office selon ce qui est branché. Cochée vers une table, un casque ou un retour ; décochée
  vers un vrai ampli. Elle remplace l'ancien choix Casque / Répète / Concert : sono et ampli en même temps = deux sorties, une coche sur deux.
  La barre du haut affiche « Ampli sans baffle » (orange) quand c'est voulu, « Sortie … sans baffle » (rouge) quand c'est sans doute une erreur.
- **Changer ce qui est branché sur une sortie** garde les coches déjà faites. Seul « D'après le branchement (entrées + sorties déclarées) » recalcule tout.
- **Garder un branchement** : « Sauver la configuration actuelle… », avec des **observations** sur ce que l'app ne règle pas (potards,
  mixeur interne de l'interface).

Assistant, matrice et baffle en détail : [audio-setup.md](audio-setup.md).

### Calibrage
Régler le gain de l'interface, puis jouer **fort** environ 8 s. La fenêtre « **Calibrer les niveaux ?** » s'ouvre d'elle-même si rien n'est
calibré, ou si le niveau a beaucoup changé. Marche à suivre : [getting-started.md](getting-started.md), § 5.

### Mode Concert (setlist)
Dans la setlist, « **Mode Concert** ». À chaque morceau, l'app rappelle le soundboard lié, le tempo et l'accordage, joue le décompte, puis ouvre
les paroles.
- **Avancer** : « Suivante », ⌘→ (Mac) ou Ctrl+→ (PC), un pad « Morceau suivant », ou le pédalier. Revenir : ⌘← / Ctrl+←.
- **Options** : décompte (aucun, 1 ou 2 mesures), charger le tempo, ouvrir les paroles.
- Accordage différent : alerte « CHANGER D'ACCORDAGE », puis « C'est fait ».

### Panneaux flottants
Un module par-dessus l'écran en cours : on s'accorde sans quitter le soundboard. On le déplace, l'agrandit, ou on le **réduit à sa barre de
titre** (il continue de jouer). Échap ferme celui du dessus.

| Module | Mac | PC |
|---|---|---|
| Accordeur · Effets guitare & basse · Métronome | ⌘⌥A · ⌘⌥F · ⌘⌥M | Ctrl+Alt+A · F · M |
| Accompagnement · Effets voix | ⌘⌥B · ⌘⌥V | Ctrl+Alt+B · V |
| Effets synthé · Effets batterie | ⌘⌥C · ⌘⌥K | Ctrl+Alt+C · K |

La lettre se change en tête du panneau ; « Apprendre pédale… » l'ouvre au pied (soundboard ouvert).

### Autres raccourcis

| Action | Mac | PC |
|---|---|---|
| Lecture / arrêt du module | Espace | Espace |
| Lancer ou arrêter un enregistrement | ⌘⌥R | Ctrl+Alt+R |
| Annuler / rétablir | ⌘Z / ⇧⌘Z | Ctrl+Z / Ctrl+Maj+Z |
| Réglages | ⌘, | Ctrl+, |
| Compte SoundSetGo / charger depuis le compte | ⇧⌘, / ⇧⌘L | — |
| Rack : MUTE / BYPASS / FX / Boost | M / P / F / B | M / P / F / B |

### Annuler
Les **10 dernières actions** : réglages, pads, soundboards et banques, boutons du rack, pédales, mixage, branchement, paroles, prises, setlists,
salles, concerts, fichiers. Mac : menu Édition. PC : « Annuler » en bas de la barre latérale. L'historique se perd en quittant l'app.

### Menu Actions
Menu du Mac, ou bouton en bas de la barre latérale sur PC : paroles dans une fenêtre séparée, mise à jour du pédalier,
« Enregistrer vers un DAW… », « Gestion des fichiers (samples / loops)… ».

### Pédalier
- **Boutons** : dix, plus A et Z, avec LED. Ils jouent les boutons du rack ou les pads, selon ce qui est ouvert.
- **Piloter un module au pied** : à l'ouverture, choisir « **Piloter ce module** » ou « **Garder tel quel** ». Possible pour : accordeur,
  métronome, accompagnement, paroles, Enreg studio, lecteur audio, repiquage, jouer sur bande, bourdon, oreille musicale, cours de
  batterie, racks et soundboard. La légende à l'écran dit ce que fait chaque bouton.
- **Voir ou simuler** : la pastille Pédalier de la barre du haut.
- **Autre pédalier MIDI** : notes 60 à 69 pour les dix boutons, 70 et 71 pour A et Z, ou « Apprendre ». Pédale d'expression : CC 11 d'origine,
  souvent CC 4 ailleurs.
- **Gestes et LED** : Réglages → Pédalier. LED au minimum = éteintes, mais le pédalier marche.

### Réglages (Settings), carte par carte

| Carte | Contenu |
|---|---|
| Niveau de l'app | Mode facile / Mode expert |
| Langue · Affichage · Apparence | 50 langues ; Simple, Visuel, Expert et options ; sombre ou clair |
| Messages à l'écran · Tutos | en haut ou en bas ; « Revoir tous les tutos » |
| Abonnement | Mac, iPad |
| Micro de mesure · Entrée audio · Sortie | les appareils communs à tous les modules |
| Latence & mode audio | tampon, mode E/S (Mac), mode exclusif (PC) ; iPad : « Prêt pour la scène… » |
| Préparation des sons | « Préparer d'avance » : départs plus vifs contre jusqu'à ~150 Mo de mémoire (Mac, iPad) |
| Canaux | mono conseillé en entrée pour la guitare ; sortie mono pour un ampli mono |
| Calibrer le niveau · Étalonnage du micro | des dB justes ; fichier `.txt` / `.cal` du micro de mesure |
| Pédalier | double clic, appui long, LED, test |
| Alertes & sécurité auditive · Acoustique | notifications d'exposition ; température de l'air |
| Importer des contenus | rythmes, effets, catalogue en ligne |
| Données & sauvegarde | dossier, « Sauvegarder maintenant », archive complète ; iPad : gestion des fichiers |

En mode facile, une partie est repliée sous « Réglages avancés ».

### Formats de fichiers

**Ouvrir un fichier reçu** : sur iPad, le toucher dans Fichiers (ou l'accepter par AirDrop) l'importe dans l'app : `.fx`, `.fxpack`, `.sbpack`,
`.spsong`, `.sprhythm`, `.spconfig`, `.nam` ; `.scpack` demande d'abord confirmation. Sur **Mac**, le double-clic fait de même. Sur **PC**, il n'importe rien : passer par le
bouton indiqué.

| Extension | Contenu | Où l'importer |
|---|---|---|
| `.fx`, `.fxpack` (ancien : `.scfx`) | effets du rack | rack → Importer |
| `.sbpack` | un soundboard avec ses sons | menu du soundboard |
| `.sprhythm` (ancien : `.scrhythm`) | un rythme de batterie | Réglages → Importer des rythmes ; pad Accompagnement |
| `.spsong` (ancien : `.scsong`) | un accompagnement (batterie et accords) | Accompagnement ; pad Accompagnement |
| `.cho` (ChordPro) | paroles et accords | Setlist, Partition & tablature, pupitre des paroles |
| `.mid`, `.musicxml`, `.mxl`, `.abc`, tablature texte | partition | Partition & tablature, pupitre des paroles |
| `.soundpilot` (ancien : `.soundcheck`) | un groupe entier, prises comprises | Gestion groupe |
| `.scpack` | toutes les données, sans les prises | Réglages → Données |
| `.spconfig` | un branchement | Entrées & Sorties (Mac, iPad) |
| `.nam`, `.json`, `.aidax` | capture d'ampli | rack |
| `.wav`, `.aiff`, `.caf` | son, ou réponse de baffle ou de salle (IR) | pad, ou réglages du baffle et de la réverbe |
| `.sf2` (Mac : aussi `.dls`) | banque d'instruments | Accords → Banque de sons |
| `.txt`, `.cal` | étalonnage du micro de mesure | Réglages → Étalonnage du micro |
