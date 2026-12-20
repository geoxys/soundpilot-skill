# Jouer avec le soundboard (*Soundboard — live use*)

« Comment je fais pour… » une fois le soundboard ouvert : lancer, caler, boucler, enchaîner, automatiser, régler les
niveaux. Pour **concevoir ou fabriquer** un soundboard : [soundboards.md](soundboards.md) ; pour la **liste des types de
pad** : [soundboard-ids.md](soundboard-ids.md) ; pour les effets du rack en jeu : [rack-live.md](rack-live.md).

Sans repère, c'est pareil sur Mac, iPad et PC. « Pattern » = N mesures qui tournent ; c'est l'unité de tout le soundboard.

**Sommaire** — 1. [La page](#1-la-page) · 2. [Lancer, arrêter, relancer](#2-lancer-arrêter-relancer) · 3. [Tempo, pattern, décompte](#3-tempo-pattern-décompte) · 4. [Calage](#4-calage--quand-ça-part-quand-ça-sarrête) · 5. [Looper](#5-looper--boucler-en-direct) · 6. [Agir sur les boucles](#6-agir-sur-les-boucles) · 7. [Rythmes et accompagnements au pied](#7-rythmes-et-accompagnements-au-pied) · 8. [Cycles, faces, banques, instantanés, contrôleur](#8-cycles-faces-banques-instantanés-contrôleur) · 9. [Programme](#9-programme--le-morceau-joué-tout-seul) · 10. [Paroles et Concert](#10-paroles-et-concert) · 11. [Enregistrer une prise](#11-enregistrer-une-prise) · 12. [Niveaux et sorties](#12-niveaux-et-sorties) · 13. [Questions fréquentes](#13-questions-fréquentes) · 14. [Noms anglais](#14-noms-anglais-des-boutons)

---

## 1. La page

- **En haut** : le nom du soundboard (en jaune, c'est un menu), la **banque**, la **Face B** ; puis **PROGRAMME**, **REC**,
  **« Mixage »**, et le gros bouton **« Tout arrêter » / « Tout relancer »**. Le bouton du **looper** n'apparaît que si la
  banque a des pads de boucle.
- **La barre** : morceau et paroles, Concert, Instantanés, MIDI, horloge, et les outils en panneau flottant (accordeur,
  métronome, accompagnement, effets).
- **La grille** : pad **A**, **bandeau tempo**, pad **Z**, puis les **10 pads**, dans l'ordre du pédalier.

**Trois affichages** (« Affichage ») :

| Mode | Ce que tu vois |
|---|---|
| **Simple** | L'essentiel, tout en lettres. Instantanés, MIDI, horloge, retour perso, multi-entrées et « Égaliser les niveaux » sont retirés de la barre. |
| **Visuel** (d'usine) | Des icônes ; le nom vient au survol, ou en légende sur iPad. Les explications sont derrière ⓘ. |
| **Expert** | Tous les réglages, tout en lettres. |

Un bouton cité ici manque chez toi ? Passe en **Expert**. La fenêtre d'un pad a aussi son **« Mode facile »**
(configurations prêtes) et son **« Mode expert »** (tout, avec une recherche de réglage).

**Raccourcis** : **Espace** = « Tout arrêter » / « Tout relancer » (clic droit sur le bouton pour changer la touche ; inactif
en mode Concert) · **M** = métronome · **⌘Z** (Ctrl+Z sur PC) = annuler un réglage · une touche au choix par pad.

**Déplacer un pad** : glisse-le sur un autre, ils échangent leur place. Sur Mac et PC, tiens **Maj (⇧)** pour dupliquer ; sur iPad,
l'app demande « Échanger les places » ou « Dupliquer ici ». Lâché sur le pad **Face B**, il passe sur l'autre face.

**Cadenas** : tiens-le environ 1,5 s. Le pad se joue toujours, mais on ne peut plus le régler ni le vider par accident.

---

## 2. Lancer, arrêter, relancer

**Quand tout est à l'arrêt, un clic ne joue pas forcément tout de suite.** Réglage « Action à faire en mode STOP (hors lecture) » :

- **« PLAY au lancement »** (d'usine pour boucles, rythmes, accompagnements) : le pad devient **PRÊT**. Mets-en plusieurs,
  puis **« Tout relancer »** : ils partent ensemble, sur le même « 1 ».
- **« PLAY immédiat »** (d'usine pour les sons joués une fois) : le pad part seul, sans attendre.

Pour une **boucle vide**, même idée : **« REC au lancement »** (d'usine, le pad affiche **REC EN ATTENTE** et la prise part au
« Tout relancer ») ou **« REC immédiat »**.

**« Tout arrêter »** coupe ce qui tourne et **s'en souvient** (un son joué une fois, lancé seul, va à son bout) ;
**« Tout relancer »** remet le pattern et ces pads en route. Les pads d'entrée (guitare, voix, effets) restent allumés, sauf si tu coches « Couper aussi les pads d'entrée » dans le pad.

| Couleur du pad « Tout arrêter » | Sens |
|---|---|
| Rouge | Ça joue : un appui arrête tout |
| Vert | À l'arrêt : un appui relance |
| Violet | À l'arrêt, **programme** allumé : un appui lance le programme |
| Jaune | À l'arrêt, « Aucune entrée activée » : aucun pad d'effet ni BYPASS n'est allumé, on ne t'entendra pas |

**Faux départ sur une boucle ?** « Tout arrêter » puis « Tout relancer » : une prise qui n'est pas finie est jetée et le pad
repasse en REC EN ATTENTE. Une prise **libre** de plus d'un pattern est gardée.

**Ce que dit un pad** : **PRÊT** (partira au lancement), **ATTENTE** (attend son calage), **REC**, **VIDE**. Sur le
pédalier : **bleu** = départ en attente, **rouge** = arrêt en attente. Re-taper un pad qui attend son départ l'annule.

---

## 3. Tempo, pattern, décompte

**Le bandeau tempo** (au milieu, en haut de la grille) :

- **BPM** : clique pour saisir tempo, mesure et longueur du pattern ; glisse vers le haut ou le bas pour ajuster.
- **PATTERN n/N** : où tu en es. Clique pour changer sa longueur, de 1 à 256 mesures (**4** d'usine).
- **Icône métronome** : le clic, pour 1 mesure, 2 mesures ou sans fin.
- **▶ / ■** : à l'arrêt, fait tourner la grille **sans son**, pour partir calé sur un pattern muet.

**Au pied** :

| Je veux… | Pad |
|---|---|
| Taper le tempo | « Définir le tempo (BPM) » : 4 frappes d'usine, posé à la dernière ; 2 s sans frappe = on recommence. Ou 1 à 4 tempos fixes, parcourus à chaque appui. |
| Accélérer, ralentir un peu | « Ajuster le tempo (BPM ±) » : appui court = plus vite, appui long = plus lent, par pas de 5 BPM d'usine |
| Glisser d'un tempo à l'autre | « Transition progressive », dans « Définir le tempo (BPM) » et dans les cycles de tempo ou de rythme : durée, courbe, changement continu, par temps ou par mesure |
| Compter avant de partir | « Décompte » : 1 mesure, 2 mesures ou « 1 · 2 · 1 2 3 4 », puis rien, tout lancer, ou les pads choisis |
| Prolonger un passage | « Allonger le pattern (+mesures) » : voir § 7 |

Les **boucles suivent le tempo** d'usine.

**Avec une autre machine** : l'horloge MIDI se règle en « Suivre une horloge extérieure » ou « Envoyer notre horloge ».

---

## 4. Calage : quand ça part, quand ça s'arrête

Dès que le pattern tourne, un appui ne fait que **demander** le départ : le pad attend sa frontière. Dans la fenêtre du pad :

- **Départ** : tout de suite au clic, prochain temps, prochaine mesure, prochain bloc de mesures, ou prochain **pattern**.
- **« Calage de l'arrêt »** : au clic, « Fin de la boucle », ou à la frontière de 1, 2, 4, 8 mesures ou patterns. Pendant
  l'attente le pad clignote ; un **deuxième appui** l'arrête net.
- **Fondus** : « Fondu au début » et « Fondu de fin (à l'arrêt) ». Un appui pendant le fondu coupe.

| Besoin | Réglage conseillé |
|---|---|
| Couplet → refrain sans trou | Départ et arrêt au pattern |
| Réagir vite, rester en rythme | Départ à la mesure, arrêt à la mesure |
| Bruitage, jingle | Départ au clic |

Un pad tapé **pendant le décompte** d'un « Tout relancer » rejoint le même « 1 ». Tapé juste **après** le « 1 », il
rattrape le pattern en cours au lieu d'attendre le suivant.

---

## 5. Looper : boucler en direct

### Ta première boucle

1. Pose un pad **Loop Audio** (guitare / basse, voix, synthé, batterie, guitare + voix).
2. **Allume un pad d'effet** de ton instrument (« FX Guitare/Basse au choix », « FX du rack voix au choix »…) : sans lui,
   l'instrument est **muet** dans le soundboard, et sa boucle aussi (sur PC, il garde l'état du rack jusqu'au premier pad
   d'effet). Pour un son nu : « Guitare/Basse : BYPASS » ou « Voix : BYPASS ». Joue, tu dois t'entendre.
3. Lance un rythme, ou le métronome, puis tape le pad de boucle : il attend le prochain pattern et enregistre.
4. À la fin du pattern la prise s'arrête **seule** et la boucle tourne.
5. Un appui l'arrête (au calage d'arrêt), un autre la relance.

C'est le réglage d'usine : départ, lecture et arrêt **au pattern**, longueur **1 pattern**. Le métronome ne s'ajoute que
si aucun rythme ne joue.

### Choisir la longueur

| Réglage | Ce que fait ton pied |
|---|---|
| En patterns, en mesures | Un seul appui. La prise finit seule. |
| « Arrondi à la mesure », « à 2 mesures », « au pattern » | 2ᵉ appui = fin, posée sur la frontière la plus proche |
| « Libre » | Le 2ᵉ appui fixe la longueur |

- **Prise programmée en cours** : un appui ne fait **rien** (l'écran le dit) ; un **appui long l'annule**. Pendant le décompte,
  rien n'est encore pris : un simple appui l'annule.
- **Prise libre quand rien ne tourne**, au clic et sans décompte : c'est elle qui **pose le tempo**. Si une grille tourne
  déjà, elle attend le « 1 » suivant.
- **Loop maître** : un seul par soundboard. Tu joues librement, tu dis combien de mesures il représente (4 d'usine), et l'app
  en déduit le BPM.
- **Deux prises en même temps** au plus, si la configuration audio le permet ; sinon la nouvelle est refusée, jamais
  celle en cours.

### Les gestes d'un pad de boucle

| Geste | D'usine | Au choix |
|---|---|---|
| Appui court | Enregistre la 1ʳᵉ fois, puis lance / arrête | — |
| Double appui | Rien | Cocher « Double clic = empiler une couche (overdub) » |
| Appui long | Vider la piste | Empiler une couche, retirer la dernière, annuler |

**Ajouter une couche (overdub)** : coche « Double clic = empiler une couche (overdub) » (= « Double clic » sur « Empiler une
couche » dans « Gestes du pad » ; sans lui, le double appui ne lance rien). Pendant la couche, un appui simple la **garde** et
la boucle continue ; sans rien toucher, elle s'empile au bout d'un tour. Un nouveau double appui l'**annule**, la boucle
continue ; un de plus en relance une. Le court attend alors un instant pour savoir s'il y aura un deuxième appui. Autre voie, à une seule pédale : « Enchaînement de la pédale » →
« Enreg → Overdub → Lecture ».

**Annuler** : le pad « Annuler » défait la dernière opération de boucle ; l'appui long refait. ⌘Z, lui, sert aux
**réglages**, pas aux prises.

**J'ai vidé ou écrasé une boucle par erreur** : fenêtre du pad, onglet « Ce qu'il joue » → « Recharger l'ancienne boucle »,
une des « Prises de ce pad » (« Recharger »), ou l'historique « Recharger une boucle précédente ». Vider un pad remet aussi son volume à 100 %.

### Après la prise

- **Relance** : « Relance à la fin du REC » (d'usine), ou « Pas de relance » pour enregistrer maintenant et lancer plus tard.
- **La levée** (les notes jouées juste avant le « 1 ») est toujours captée sur un départ calé. « Jouer la levée (intro
  pré-mesure) » : « Ne jamais jouer » (d'usine), « Au 1er tour seulement », « Avant chaque tour ». Tu peux changer d'avis après.
- **« Couper la prise »** : ôte une mesure ou un pattern au début ou à la fin, ou déplace les poignées. « Écouter », puis
  « Appliquer la coupe » ; « Annuler la coupe » revient en arrière. Le loop maître ne se coupe pas.
- **Boucle liée à une autre** : « En phase (rejoint la tête de lecture) », puis « Calé sur » le pad voulu. Elle entre là où en
  est l'autre. Utile pour un orgue de 4 patterns qui doit suivre une guitare de 4 patterns.

### Jouer un instrument à la guitare dans une boucle [Mac, PC]

Type **Loop partition (instrument au choix)** : tu joues à la guitare, la boucle sonne en piano, basse, cordes… et tu peux **changer
d'instrument après coup** sans rejouer. Pendant la prise le rack passe en BYPASS, c'est normal. Une **note à la fois**, pas
d'accords ; incompatible avec « Hauteur constante ». Si aucune note n'est reconnue, joue plus franc ou monte la
sensibilité. Absent de l'iPad. Pour jouer un instrument **en direct**, c'est le pad « Guitare → instrument ».

---

## 6. Agir sur les boucles

**La page du looper** (bouton rond, en haut) : une ligne par boucle de la banque, avec **M** (couper), **S** (solo), volume et
actions. « Remettre le mix à plat » annule volumes et coupures.

**« Entre les boucles »** : la règle du jeu, à choisir **avant** d'enregistrer.

| Règle | Pour |
|---|---|
| **Libre** (d'usine) | Aucune règle : chaque boucle suit les réglages de son pad |
| **Multi** | Empiler : toutes ont la longueur de la première enregistrée |
| **Synchro** | Une boucle chef (couronne) ; les autres en ÷2, ×2, ×4 |
| **Morceau** | Couplet / refrain : en lancer une arrête l'autre, à la mesure |
| **Groupe** | Un fond qui tourne toujours, des parties qui se relaient par-dessus |

Pas sûr ? Garde **Libre**. Changer de règle ne retaille pas les boucles déjà enregistrées.

**Au pied** :

- **Fonction de boucle** : à l'envers, longueur ou vitesse ×2 / ÷2, ± 1 demi-ton, fondu, couper, solo, jouer une fois,
  fusionner, retirer une couche, vider, boucle précédente / suivante. Elle vise la piste active, une piste désignée ou toutes.
  Pour longueur et vitesse, ré-appuyer revient à la normale.
- **Menu de fonctions** : la grille devient 12 fonctions de boucle.
- **FX boucle** : roulement, demi-vitesse, arrêt de bande, filtre, pompage, échos… Un appui
  l'engage tout de suite, un autre rend la boucle normale, sans perdre sa place. Choisis les boucles visées, ou toutes.

---

## 7. Rythmes et accompagnements au pied

Les pads « Lancer métronome/rythme », « Jouer l'accompagnement » et « Jouer un fichier MIDI » se superposent ou coupent les
autres, au choix. Ils ont intro, cymbale au lancement et décompte ; le décompte est sauté si quelque chose joue déjà, sauf
« Décompte même en lecture ».

| Je veux… | Pad et geste |
|---|---|
| Un break | « Gestion du rythme (break / pause / fin) », appui court : break en fin de pattern, puis cymbale |
| Une pause, puis reprendre | Le même, double appui : à la prochaine mesure |
| Finir proprement | Le même, appui long : break et coup final |
| Annuler ce que je viens de demander | Refaire le même geste avant qu'il parte |
| Tout faire d'un seul appui répété | « Variation rythme » : 1 = break, 2 = fin, 3 = annule |
| Passer au refrain, à une version plus légère | Une action de version, dans l'un de ces deux pads |
| Une mesure de plus avant le refrain | « Allonger le pattern (+mesures) » |
| Repartir du début du pattern | « Aller à la mesure » : à la prochaine mesure d'usine |
| Colorer la batterie | « FX rythme » : entre à la mesure suivante, un seul à la fois |

- **« Allonger le pattern »** ajoute 4 mesures d'usine. Double appui = deux fois plus ; appui long = tant que tu tiens ;
  ré-appuyer avant le passage annule. Pendant ce temps boucles et rythme rejouent leurs dernières mesures, les
  premières, ou se taisent.
- Un **accompagnement** joué en boîte à rythmes ne répond qu'à la fin et à l'arrêt, pas aux breaks ni aux versions.
- L'app prévient si le rythme n'a pas la même mesure que le soundboard (un 3/4 sur un pattern en 4/4 se décale).

Écrire ses propres rythmes : [rhythms-accompaniments.md](rhythms-accompaniments.md).

---

## 8. Cycles, faces, banques, instantanés, contrôleur

**Cycle** : un seul pad parcourt jusqu'à **10** éléments (sons d'effet, rythmes, accompagnements, tempos…). **Court** = suivant,
**double** = précédent, **long** = couper. Après le dernier, on revient au premier ; pour un « rien » dans le tour, ajoute
l'élément « Aucun ». La couleur de la LED dit où tu en es : bleu, vert, rouge, ambre, cyan…

**Face B** : 12 pads de plus sous les mêmes boutons. Sa roue ⚙ règle ce qui se passe au changement : laisser jouer (le bouton
clignote), tout arrêter, ou passer au pad jumeau. Elle règle aussi ce que fait un appui sur un bouton qui clignote.

**Banques** : elles se changent à l'écran ; un ● signale celle qui joue.

**Instantanés** : la photo des pads actifs et de leurs réglages. Bouton « Instantanés » → « Prendre l'instantané » ; puis
« Rappeler », « Remplacer par ce qui joue », renommer ou supprimer. Au pied : un pad « Instantané », ou un « Cycle
d'instantanés » qui change à la mesure suivante. Pose ce dernier sur les **deux faces** si tes
instantanés en changent. Un instantané **vide** fait un break. Seuls les pads de la banque
affichée sont relancés.

**Contrôleur** : un pad qui transforme le pédalier en 12 commandes : accordeur, morceau ou soundboard précédent / suivant,
enregistrement, paroles, tout arrêter, fermer. Si la commande ouvre quelque chose, le pad devient son bouton de fermeture.

**Accordeur au pied** : il ne coupe que l'instrument qu'on accorde ; boucles et rythme continuent.

---

## 9. Programme : le morceau joué tout seul

Le programme appuie sur les pads à ta place, pattern après pattern. Tout ce qui le concerne est **violet**.

**Démarrer** : clique sur la capsule **PROGRAMME** → fenêtre **« Programmation »**. L'interrupteur à droite l'arme ; « Tout
relancer » lance alors le programme. « Comment ça marche » donne le mode d'emploi complet.

### La grille

- **Une ligne = un pattern**, comme les paroles (une ligne de texte par pattern). **Une colonne = un pad** ou un réglage : face,
  version du rythme, capo, pédales, réverbe…
- **Une case vide ne change rien** : ce qui joue continue. Pour arrêter, mets **■**.
- Clic sur la case d'un pad : ▶, puis ■, puis rien. Sur un pad de boucle : REC, lecture, overdub, stop, vider. Une case peut
  aussi porter un volume, un fondu ou une mesure de départ.
- Glisse une case pour la déplacer ; clic droit sur une ligne pour insérer, dupliquer, copier ou supprimer.
- Clic sur un **numéro de ligne** : la lecture repart de là. ⏸ garde la ligne, ■ revient à la première.
- Après la **dernière ligne**, tout s'arrête et on revient au début (sauf en mode Concert, où rien ne se coupe).

Sur les pads, **▶ ou ● avec 4, 3, 2, 1** annonce une lecture ou un REC dans ce nombre de patterns.

### Programmer en jouant : « Saisie en direct »

Bouton **●** à côté de PROGRAMME. Trois façons :

| Choix | Effet |
|---|---|
| « Commencer la saisie » (ou la continuer) | Tu joues, tes appuis s'écrivent, à partir du pattern choisi |
| « Ajouter une couche (refaire une passe) » | Le programme joue, tu ajoutes par-dessus. Rien n'est effacé ; couper un pad du programme le corrige. |
| « Recommencer à zéro » | Le programme est vidé ; une case met l'ancien de côté, une autre vide aussi les boucles |

- « Tout relancer » démarre. « Tout arrêter » met en **pause** ; seul **« Terminer »** finit la saisie.
- Arrêté avant la fin du premier pattern : c'est un faux départ, rien n'est écrit.
- Un appui dans la **deuxième moitié** d'un pattern compte pour le **suivant**.
- **⌘Z** annule toute la saisie d'un coup.

### Les boucles : rejouer mes prises ou les refaire ?

Menu **« Prises »** de la barre du programme :

- **« REC en direct »** : chaque REC programmé réenregistre sa boucle.
- **« Garder et rejouer »** : les prises déjà faites se rejouent ; **seuls les pads vides** sont enregistrés.

**Sur scène, pour tout refaire** : dans le même menu, à l'arrêt, **« Jouer en concert : refaire les loops… »** → « Vider et lancer ».

| | « REC en direct » | « Jouer en concert : refaire les loops… » |
|---|---|---|
| C'est | un **réglage**, gardé pour les lancements suivants | une **action**, pour cette fois : vide les boucles et lance |
| Avant son REC | l'ancienne boucle est encore là : un ▶ placé avant, ou un départ en cours de morceau, la fait entendre | le pad est vide : rien d'ancien ne peut sortir |
| Pour revenir | « Rendre les prises d'avant ce passage » | « Recharger l'ancienne boucle », pad par pad |

Inutile de choisir « REC en direct » avant : les pads étant vides, leurs REC enregistrent quel que soit le réglage, qui ne change
pas. Les pads verrouillés gardent et rejouent leur boucle. Ce « concert » n'est **pas** le **mode Concert** de la setlist (§ 10).

Autres cas :

- **Garder une boucle précise** : mets le **cadenas** sur son pad ; le programme la rejoue et ne la réenregistre jamais.
- **Le passage est raté**, en « REC en direct » : « Rendre les prises d'avant ce passage », dans le même menu.
- **Prise silencieuse** : elle n'est pas gardée, et l'écran le dit.

Les programmes se sauvent avec leurs boucles, par soundboard, dans le menu « Actions » de la fenêtre.

---

## 10. Paroles et Concert

**Paroles** : menu du morceau, ou pad « Afficher les paroles ». Au pied : court = ouvrir / fermer, double = pattern suivant,
long = retour au début. Elles défilent :

- **« Aux patterns »** : une ligne = un pattern. « / » coupe la ligne en parties, « // » écrit un vrai « / », et une ligne
  « (intro) » tient la place d'un pattern sans chant.
- **« Au temps »** : défilement régulier.

« Reprendre lecture ici » relance le morceau depuis une ligne.

**Relier un morceau** : menu du morceau → lier ce soundboard ou cette banque. L'app retient **soundboard + banque + face** ; ouvrir le
morceau les rappelle.

**Mode Concert** : suis la setlist, chaque morceau ramène son soundboard. Au pied : pads « Morceau suivant » et « Morceau
précédent ». La barre Espace n'y arrête plus tout. Préparer la setlist : [modules.md](modules.md) et
[modules-2.md](modules-2.md).

---

## 11. Enregistrer une prise

**REC**, en haut : un clic part tout de suite, avec les réglages de la dernière fois ; la roue ⚙ les change. Un nouveau clic
arrête et propose la réécoute. C'est l'enregistrement du **concert ou de la répète**, pas celui d'une boucle.

À la réécoute, **« Ce qui se passait pendant la prise »** montre l'état des pads et des effets à chaque instant : vert = joue,
rouge = REC, bleu = effet, jaune = PRÊT, orange = en attente. Pendant la prise, pose des repères **« Bon moment »** ou
**« À revoir »** pour les retrouver. Sur PC, le relevé ne couvre que le rack affiché, et pas les réglages de l'app.

---

## 12. Niveaux et sorties

| Je veux… | Où |
|---|---|
| Régler un pad | Son volume, dans sa fenêtre |
| Régler au pied | Pads de volume (instrument, looper, métronome) : court = plus fort, long = moins fort |
| Mettre tous les sons au même niveau | « Égaliser les niveaux » : effets guitare, sons et boucles, toutes banques et faces. ⌘Z revient. |
| Envoyer une source vers une sortie | « Mixage » → « Mixage & Routage ». Sur une case : glisser vertical = niveau, horizontal = balance, clic = couper. |
| Sortir un seul pad ailleurs | Fenêtre du pad → « Où part le son de ce pad ». « Suivre la matrice » le ramène au cas général. |
| Mieux m'entendre | « Retour casque / in-ears » |

- Une **boucle suit la sortie de l'entrée** qui l'a enregistrée ; elle se règle aussi à part.
- **« Retour casque / in-ears »** ne concerne que les sorties déclarées casque ou retour : la façade ne bouge pas. Curseur
  Instruments ↔ Voix, « Me mettre devant », volume de chaque piste.
- **Le clic pour le batteur seulement** : dans la matrice, envoie le métronome vers sa sortie et coupe-le vers la façade.
- Le bouton **« Monitor »** du soundboard est autre chose : une deuxième destination, coupée d'usine : d'autres
  sorties de l'interface (3/4…), ou, sur Mac seulement, un 2ᵉ périphérique.

Déclarer ses sorties, calibrer ses entrées : [audio-setup.md](audio-setup.md).

---

## 13. Questions fréquentes

**Mon pad part en retard.** Presque toujours le **calage** : réglé au pattern, il attend le prochain pattern (jusqu'à 4 mesures
d'usine). Mets le départ à la mesure, au temps ou au clic. Si le retard est minuscule mais constant : c'est la latence.

**Le pad clignote, ou affiche ATTENTE.** Il a compris et attend sa frontière. Re-tape pour annuler un départ, ou pour
arrêter net s'il attendait son arrêt.

**Il affiche PRÊT et rien ne joue.** Tout est à l'arrêt : appuie sur « Tout relancer ». Pour qu'il parte seul, choisis « PLAY
immédiat » dans sa fenêtre.

**Ma boucle est décalée.**
1. Toujours en retard ou en avance de la même petite durée : règle la **latence** (pastille « Latence » de la barre des entrées
   et sorties), avec « Calibrer avec ma guitare », ou au curseur pendant qu'une boucle joue avec le rythme. Au relâché
   du curseur, ou à « Appliquer », **les boucles déjà enregistrées se recalent aussi**, sans réenregistrer,
   et gardent cette place après une relance. Seule une boucle enregistrée avec une version plus ancienne de l'app ne bouge
   pas : refais-la. Détail
   des mesures : [audio-setup.md](audio-setup.md#4-la-latence).
2. Décalée d'une mesure ou plus : vérifie « En phase » et « Calé sur ».
3. Trop longue ou trop courte : « Couper la prise », et la prochaine fois « Arrondi à la mesure » plutôt que « Libre ».
4. Elle dérive contre un rythme : compare la mesure du rythme et celle du soundboard.

**Je ne m'entends pas dans le soundboard.** Aucun pad d'effet n'est allumé pour ton instrument : allume-en un, ou un pad BYPASS.

**Rien ne s'enregistre dans ma boucle.**
1. Le pad affiche REC EN ATTENTE : la prise partira au « Tout relancer ».
2. La bonne source : un pad « voix » n'enregistre pas la guitare. Regarde « Pistes enregistrées ».
3. Le pad est grisé, câble barré : son entrée n'est pas déclarée. Déclare-la dans « Entrées & Sorties ».
4. Le vu-mètre d'entrée ne bouge pas : [troubleshooting.md](troubleshooting.md).
5. La prise se fait, mais elle est muette : aucun pad d'effet (ou BYPASS) n'était allumé pour ton instrument.
6. Programme allumé, « Prises » est sur « Garder et rejouer » et le pad a déjà une boucle, ou il est verrouillé.

**J'appuie pour finir la prise et rien ne se passe.** Sa longueur est programmée : elle finira seule. Appui long pour
l'annuler ; « Libre » ou un arrondi si tu veux la fermer toi-même.

**Le programme a réenregistré ma boucle.** « Prises » était sur « REC en direct ». Dans ce menu, « Rendre les
prises d'avant ce passage », puis choisis « Garder et rejouer », ou verrouille le pad.

**Le programme enregistre un pad que je voulais entendre.** Ce pad était vide. Recharge son ancienne boucle avant de lancer.

**Ma boucle joue mais je ne l'entends pas.** Regarde M et S sur la page du looper (un solo fait taire les autres), le volume du
pad, puis sa colonne dans « Mixage & Routage ».

**« Tout arrêter » laisse passer ma guitare.** C'est voulu : les pads d'entrée restent allumés. Coche « Couper aussi les pads
d'entrée » dans le pad.

**Mon double appui ne fait rien.** D'usine, il n'a pas d'action sur une boucle (sauf dans les modèles « Créa / composition » et
« Mega looper ») : coche « Double clic = empiler une couche (overdub) ».

---

## 14. Noms anglais des boutons

| | Français → *English* |
|---|---|
| **Lancer, caler** | Tout arrêter → *Stop all* · Tout relancer → *Restart all* · PRÊT → *READY* · REC EN ATTENTE → *REC ON LAUNCH* · ATTENTE → *WAIT* · PLAY au lancement → *PLAY on launch* · PLAY immédiat → *Immediate PLAY* · REC au lancement → *REC on launch* · REC immédiat → *Immediate REC* · Calage de l'arrêt → *Stop timing* · Définir le tempo (BPM) → *Set tempo (BPM)* |
| **Boucles** | Loop Audio Guitare/Basse → *Audio Loop Guitar/Bass* · Loop maître → *Master loop* · Double clic = empiler une couche (overdub) → *Double tap = stack a layer (overdub)* · Couper la prise → *Trim the take* · Appliquer la coupe → *Apply the cut* · Annuler la coupe → *Undo the cut* · Recharger l'ancienne boucle → *Reload the previous loop* · Jouer la levée (intro pré-mesure) → *Play the pickup (pre-bar intro)* · En phase (rejoint la tête de lecture) → *In phase (joins the playhead)* · Calé sur → *Locked to* · Entre les boucles → *Between loops* · Latence → *Latency* · Calibrer avec ma guitare → *Calibrate with my guitar* |
| **Effets, rythme** | FX Guitare/Basse au choix → *Guitar/Bass FX (your pick)* · FX du rack voix au choix → *Voice rack FX (your pick)* · Guitare/Basse : BYPASS → *Guitar/Bass: BYPASS* · Gestion du rythme (break / pause / fin) → *Rhythm control (fill / pause / ending)* · Variation rythme → *Rhythm variation* · Allonger le pattern (+mesures) → *Extend pattern (+bars)* · Aller à la mesure → *Go to bar* |
| **Programme** | PROGRAMME → *PROGRAM* · Programmation → *Programming* · Saisie en direct → *Live capture* · Commencer la saisie → *Start the capture* · Ajouter une couche (refaire une passe) → *Add a layer (play another pass)* · Recommencer à zéro → *Start over from scratch* · Terminer → *End* · Prises → *Takes* · REC en direct → *REC live* · Garder et rejouer → *Keep and play back* · Jouer en concert : refaire les loops… → *Play live: redo the loops…* · Vider et lancer → *Clear and start* · Rendre les prises d'avant ce passage → *Restore the takes from before this run* |
| **Faces, concert, son** | Face B → *Face B* · Instantanés → *Snapshots* · Prendre l'instantané → *Take snapshot* · Contrôleur → *Controller* · Mode Concert → *Concert mode* · Mixage & Routage → *Mixing & Routing* · Retour casque / in-ears → *Headphone / in-ear monitor* · Égaliser les niveaux → *Even out levels* · Ce qui se passait pendant la prise → *What was going on during the take* |
