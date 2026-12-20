# Configuration audio : chaîne du son, interface, mixage, calibrage, latence

Ce fichier explique **comment le son circule et se règle**. Pour un problème concret (pas de son, craquements,
larsen, pédalier, plugin…), lire d'abord **[troubleshooting.md](troubleshooting.md)**.

Repères : **[Mac]**, **[iPad]**, **[PC]** (Windows) ; sans repère, c'est pareil partout.

**Sommaire** — 1. [Chaîne du son](#1-comprendre-la-chaîne-du-son) · 2. [Configurer l'interface](#2-configurer-son-interface-audio)
([assistant](#lassistant-de-branchement-à-conseiller-en-premier), [panneau](#le-panneau-entrées-et-sorties),
[baffle simulé](#baffle-simulé--casque-ampli-ou-les-deux), [redéclarer une sortie](#changer-ce-qui-est-branché-sur-une-sortie),
[plusieurs instruments](#plusieurs-instruments-en-même-temps-voix--guitare), [seconde carte](#une-seconde-carte-son),
[Mac / iPad / PC](#différences-par-plateforme)) · 3. [Calibrer](#3-calibrer-les-niveaux) · 4. [Latence](#4-la-latence) ·
5. [Mixage, retours, balances](#5-mixage-retours-et-balances) · 6. [Table de mixage](#6-régler-la-table-de-mixage-ou-la-sono)

---

## 1. Comprendre la chaîne du son

```
instrument → câble → ENTRÉE de l'interface (potard de gain = le vrai préampli)
  → [app] entrée déclarée (mono ou paire stéréo)
  → GAIN D'ENTRÉE du rack (numérique, posé par le calibrage)
  → RACK d'effets (ampli, baffle, effets…)      ← MUTE / BYPASS / FX
  → TRIM de sortie → limiteur → VOLUME
  → MATRICE : chaque SOURCE × chaque SORTIE (niveau + balance par case)
  → MAÎTRE (volume général, EQ 10 bandes, volume par sortie)
  → SORTIES de l'interface → (mixeur interne de l'interface !) → table / ampli / casque / retours
```

Deux points piègent tout le monde :
- **Le potard de gain de l'interface** fait le vrai travail. Le calibrage pose un gain *numérique*, après le
  convertisseur : il ne rattrape ni un potard trop bas (souffle) ni un écrêtage.
- **Le mixeur interne de l'interface** (Audient, Focusrite, MOTU, RME, UA…) décide ce que reçoit chaque prise.
  L'app peut envoyer correctement sur 3/4 et que rien n'en sorte : voir
  [Rien ne sort d'une sortie](troubleshooting.md#rien-ne-sort-dune-sortie-de-linterface).

**La barre du rack** : **MUTE** (plus rien ne sort, touche `M` d'usine), **BYPASS** (l'instrument nu, `P`), **FX** (le son
traité, `F`), **Boost** (`B`). Choisir un son en MUTE affiche « Le rack est sur MUTE : appuie sur FX pour entendre ce son. »

### La barre Entrées / Sorties, en haut des modules

- À gauche, **un seul bouton « Entrées / Sorties »** (*Inputs / Outputs*) : l'interface et le mode en cours. Son menu mène à
  « Entrées / Sorties… » (le panneau), « **Mixage & Routage…** », la liste des entrées, les configurations de
  branchement [Mac][iPad], « Assistant pas à pas » [iPad][PC].
  - **Rouge** : instrument déclaré sur aucune entrée (« aucune entrée déclarée → muet »), entrée qui renvoie la sortie de
    l'ordinateur, aucune interface, ou sortie d'écoute sans baffle simulé.
- Puis **« Calibrages »**, la **fréquence**, **« Latence »** (orange « Latence non mesurée » tant qu'elle ne l'est pas), et si
  besoin « Guitare coupée » (rouge) ou « N décrochages ».
- À droite : **Pédalier** (orange = branché), **Anti-larsen**, **Sons système** [Mac][PC], charge du processeur.

Un bouton manque ? En niveau **Facile** (Réglages → « Niveau de l'app »), latence et charge du processeur sont
masquées, d'autres n'apparaissent qu'en service. En affichage **Visuel** (celui d'usine), les boutons sont des
icônes : leur nom vient au survol.
Ce sont **deux réglages différents** : pour retrouver « Latence », c'est « **Niveau de l'app** » qu'il faut mettre sur **Expert**.
L'« Affichage » (Simple / Visuel / Expert) ne change que la présentation : icônes ou mots.

---

## 2. Configurer son interface audio

### L'assistant de branchement (à conseiller en premier)

**« Assistant pas à pas »** (*Step-by-step assistant*) : panneau Entrées & Sorties, carte « Tu débutes ? Laisse-toi guider. » ;
aussi dans le menu de la barre [iPad][PC]. Il peut s'ouvrir seul, une fois par session, au premier module qui a besoin du
branchement. S'il existe des configurations, il demande d'abord : « Reprendre la dernière configuration »,
« Charger une configuration » ou « Nouvelle configuration » (Entrée, ou un bouton du pédalier = choix par défaut).

| Étape | Ce qu'on fait | À savoir |
|---|---|---|
| **Interface** | choisir la carte son | une seule interface pour entrée ET sortie = latence la plus basse |
| **Instruments** | ajouter tout ce qui se joue : guitare, basse, voix, synthé, batterie (un ajout par micro, 8 max), platine, autre | autant de fois qu'il y en a |
| **Entrées** | donner le numéro de prise, ou « **Trouver en jouant** » / « Trouver en chantant » | se taire d'abord, puis jouer quand c'est demandé ; stéréo possible (synthé, platine…) |
| **Sorties** | dire ce qui est branché : casque, ampli guitare, ampli basse, sono / table, retours ([Mac] « Juste l'ordinateur ») | « **Bip** » vérifie chaque prise |
| **Qui entend quoi** | une grille déjà cochée : guitare dans son ampli s'il y en a un, clic au casque d'abord, le reste là où l'on écoute | « Revenir aux cases conseillées » ; avertit si le clic part dans la sono ou si une ligne ne part nulle part |
| **Calibrage** | régler puis mesurer chaque instrument | voir [§3](#3-calibrer-les-niveaux) |
| **Résumé** | latence (facultatif), **Observations**, **enregistrer la configuration**, « Régler la table de mixage » | noter dans les observations ce qui se règle hors de l'app (mixeur de l'interface, ampli, tranche) |

Bloqué en route : bouton « **Tu n'entends rien (ou pas tout) ?** »
([expliqué ici](troubleshooting.md#pas-de-son-du-tout)).

### Le panneau Entrées et Sorties

Bouton « Entrées / Sorties » de la barre → « Entrées / Sorties… ». Pour qui connaît son branchement, de haut en bas :

- **Réglages types** : « Casque (maison) », « Répète (ampli) : guitare → ampli, le reste → table », « Concert (ampli + sono) »,
  « Tout vers la table (sorties 1/2 de l'interface) ». ⚠️ Un réglage type **refait tout** le routage.
- **Configurations** : une par lieu (maison, répète, salle). Charger, « Mettre à jour « … » », « Sauver la configuration
  actuelle… », « Modifier les configurations… ». [Mac] export / import. « Configuration précédente » → « Reprendre ».
- **Instruments → entrées** (*Instruments → inputs*) : un vu-mètre et un choix par entrée. Jouer : la bonne entrée bouge.
  **Instrument stéréo** = le déclarer sur DEUX entrées voisines.
- **Assignation sorties physiques** (*Physical output assignment*) : ce qui est branché sur chaque prise. Le
  haut-parleur envoie un bip d'une seconde sur cette prise seule. Table, retour et casque prennent une paire ; un ampli, une
  prise (« Stéréo avec la N » pour deux amplis).
- **Entrée de la table : Ligne / Micro** : « Micro » baisse de 30 dB, pour une sono qui n'a que des entrées micro.
- **Routage : sources → sorties** (*Routing: sources → outputs*) : qui part où. Le menu des configurations connues contient
  « **D'après le branchement (entrées + sorties déclarées)** », qui recalcule toute la grille.
- **Modules Métronome, Accompagnement et Lecteur (hors soundboard) → sortie**.
- **Retours de l'ordinateur (loopback)** [Mac][PC] : certaines interfaces (ex. Audient iD14, entrées 11/12) ont des entrées qui
  renvoient ce que joue l'ordinateur. « **Repérer les retours de l'ordinateur** » les trouve avec quatre bips ; ne jamais y déclarer un
  instrument.

En quittant, l'app propose de sauver un branchement modifié. [Mac] Interface débranchée : une alerte le dit, les réglages sont
gardés et reviennent au rebranchement. [iPad] iOS passe alors sur le micro et le haut-parleur intégrés : attention au larsen.

### Baffle simulé : casque, ampli ou les deux

Un vrai ampli a déjà un haut-parleur ; un casque ou une sono, non. Chaque prise de sortie porte donc une coche
« **Baffle simulé** » (*Simulated cab*) :

| Branché sur la prise | Baffle simulé | Pourquoi |
|---|---|---|
| Casque, table / sono, retours | **coché** | sans lui, le son est aigre et brouillon |
| Ampli guitare ou basse (POWER AMP IN / RETURN) | **décoché** | avec lui, le son est sourd (« double baffle ») |

- L'app le pose **toute seule** d'après ce qui est déclaré ; « ↺ » revient à ce choix automatique. Les deux prises d'une paire sont
  indépendantes (ampli sur 1, sono sur 2).
- **Casque / Répète / Concert** n'est plus à choisir : le mode affiché découle de ces coches. Concert = guitare avec ET sans
  baffle en même temps (ampli de scène + sono) ; il calcule le rack deux fois (environ +18 % de charge, mesuré sur PC).
- [Mac] L'ampli peut être sur une autre carte : « Ampli branché sur une autre interface » → « Sortie ampli (2e périphérique) ».
- Monter le volume **sur l'ampli**, pas dans l'app.
- ⚠️ **Boss Katana en USB** : le retour USB ne sort que sur PHONES/REC OUT, jamais sur le haut-parleur. Sortir en analogique vers
  son POWER AMP IN.

### Changer ce qui est branché sur une sortie

Redéclarer une prise **garde les coches** du routage. Seule une colonne **vide** qui change de famille (rien, écoute, ampli) est
remplie d'office. Conséquence : une sortie passée de « table » à « ampli guitare » continue de recevoir la voix si elle la
recevait → la décocher à la main, ou tout refaire avec « D'après le branchement ».

### Plusieurs instruments en même temps (voix + guitare)

1. Déclarer **chaque** instrument sur son entrée (assistant ou panneau).
2. Vérifier que chaque ligne part là où il faut dans le routage.
3. Calibrer chacun.

- **[Mac][iPad]** Le soundboard passe en « **Multi-entrées** » dès que deux entrées sont déclarées : chaque entrée a sa chaîne
  d'effets et sa ligne de mixage. Il faut une interface qui tient entrée et sortie ensemble.
- **[PC]** Guitare / basse, voix, synthé et batterie jouent ensemble, chacun sur son entrée avec son dernier son. D'usine, la voix
  se tait quand le rack guitare est devant, et inversement : l'icône haut-parleur de sa ligne, dans « Mixage », la rend. Un second
  instrument du même genre passe en direct, sans effets. Batterie : un seul micro traité à la fois.
- Un pad d'effet qui reste éteint avec « Aucune entrée déclarée pour … » : l'instrument n'est pas déclaré.

### Une seconde carte son

- **[PC]** Panneau Entrées & Sorties : « **Seconde carte de sortie** » (ses prises s'ajoutent au routage, à cocher soi-même) et
  « **Seconde carte d'entrée** » (micro USB…). L'entrée ajoutée a quelques dizaines de ms de retard : garder l'instrument
  principal sur la carte principale. Les pilotes ASIO n'y sont pas proposés.
- **[Mac]** Chaque module peut avoir son interface ; « Sons du soundboard → autre interface audio » envoie boucles, rythme,
  accompagnement et métronome sur une deuxième carte (jamais la voix ni la guitare en direct).
- **[iPad]** Une seule interface.

### Différences par plateforme

| | **Mac** | **iPad** | **PC** |
|---|---|---|---|
| Carte | par module : « Comme Réglages » ou un choix propre | celle que donne iPadOS | la même pour tous les modules |
| Pilote | mode d'E/S dans « Latence » : Auto conseillé | — | partagé, **exclusif (WASAPI)** ou **ASIO** ([§4](#4-la-latence)) |
| Fréquence | barre | barre | en partagé, fixée par **Windows** ; en exclusif ou ASIO, au choix |
| Nombre de sorties | toutes | ⚠️ non vérifié : si la barre n'en montre que 2 sur une interface qui en a plus, iPadOS ne donne que la première paire | souvent **une seule paire** en partagé ; ASIO ouvre toute la carte |
| Sons système | déplacés sur une autre sortie | mode Concentration d'iPadOS | coupés par l'app |

**Mono / stéréo du rack** (Réglages → « Canaux entrée / sortie (effets guitare live) ») : entrée **Mono** pour une guitare ; sortie
**Mono** pour un ampli à une seule entrée, **Stéréo** sinon. Prend effet à la prochaine activation de l'effet.

---

## 3. Calibrer les niveaux

Les sons sont réglés pour une **crête d'entrée d'environ −14 dBFS**. Trop faible : souffle et son plat. Trop fort :
dynamique écrasée. À refaire après un changement de guitare, de micro ou d'interface.
Où : bouton « **Calibrages** » de la barre, « Recalibrage » dans le rack, ou l'assistant.

### Étape 0 — le gain de l'interface

1. Guitare / basse sur l'entrée **INSTRUMENT (Hi-Z)**, synthé sur **LIGNE**, micro en XLR. **48 V** seulement pour un micro à
   condensateur, jamais pour un instrument ni un micro à ruban.
2. **Couper l'écoute directe** de l'interface (sinon on entend l'instrument sec par-dessus le rack).
3. Volume de l'instrument à fond, jouer ses accords les plus forts, tourner le potard jusqu'à la zone verte :
   **crête −18 à −8 dBFS**. Le témoin rouge de l'interface ne doit jamais s'allumer.

Niveau non réglable (ampli USB, table) : « Passer et calibrer quand même ». « Valeurs par défaut » = dépannage, sans mesure.

### La mesure

| Quoi | Comment | Ce qui est posé |
|---|---|---|
| **Guitare, basse, synthé** | jouer FORT environ 8 s, effets coupés (normal) | gain d'entrée (−14 dBFS) puis trim de sortie (−7 dBFS) |
| **Voix** | chanter FORT, à la distance habituelle du micro | idem. Calibrée sur une voix douce = trop de gain = larsen |
| **Batterie** | une dizaine de frappes, environ 11 s, **micro par micro** | un gain par micro |
| **Pédale d'expression** | « Calibrer… » : talon, milieu, pointe | la course de la pédale |

| Message | Que faire |
|---|---|
| « Rien capté pendant la mesure » | jouer pendant TOUTE la mesure ; vérifier l'entrée |
| « Signal capté mais trop faible » | monter le potard de l'interface, recommencer |
| « L'entrée ÉCRÊTAIT pendant la mesure » | baisser le potard, recommencer |
| « Trim de sortie en BUTÉE (+12 dB) » | le niveau manque en amont : volume de l'instrument, micros, potard |
| « Calibrage impossible : … n'est déclarée sur aucune entrée » | déclarer l'entrée d'abord |
| Pédale : polarité inversée | mettre le sélecteur de la pédale sur « Roland », ou câble adaptateur ; « Inverser » n'y change rien |

- « **Calibrer les niveaux ?** » s'affiche quand rien n'a été calibré sur cette configuration, ou que le niveau a nettement
  changé. « Plus tard » ou « Calibrer ».
- « **Micro trop fort : gain d'entrée de la voix ramené de … à … dB** » [Mac][PC] : l'app a rabaissé seule un gain trop
  haut (« Annuler » possible). Si la voix manque ensuite, monter son **volume**, pas ce gain.

---

## 4. La latence

C'est le temps entre la corde et l'oreille : tampon de l'interface, convertisseurs, certains effets, et l'air (≈ 3 ms par
mètre). Sous 12 ms on ne la sent pas ; au-delà de 20 ms le jeu devient flottant.

### La réduire

1. **Pas de Bluetooth** pour jouer : il ajoute 100 à 300 ms à lui seul.
2. **Entrée et sortie sur la même interface.**
3. **[PC] Choisir le pilote d'abord**, dans la pastille « Latence » ou le choix de la carte :
   - **ASIO**, si l'interface a un pilote ASIO 64 bits : prendre la carte « **ASIO · …** » dans la liste. Elle donne l'entrée ET la
     sortie, **toutes les prises**, et la fréquence. La taille de bloc se règle parfois dans « **Panneau du pilote ASIO…** »
     (« le pilote ASIO impose N frames »). Un seul pilote ASIO à la fois. C'est aussi la réponse à « Windows ne me montre qu'une paire de
     sorties ».
   - Sinon **« Mode exclusif (WASAPI) »** : 256 = 5,3 ms, 128 = 2,7 ms à 48 kHz. Les autres applications n'entendent plus la carte.
     Si la carte refuse, l'app revient aux réglages d'avant.
   - En **partagé** (d'usine), Windows impose des blocs de 10 ms : changer le tampon n'y fait rien.
4. **Baisser le tampon** (pastille « Latence ») : 256 est un bon départ, puis 128. Si ça craque, remonter.
5. **[Mac] Mode d'E/S** : laisser **Auto (recommandé)**. Les autres (Full-duplex IOProc, Full-duplex 1 moteur, 2 moteurs)
   servent au dépannage et prennent effet au prochain lancement.
6. **[iPad]** Réglages → laisser « Entrée audio en temps réel » allumée.
7. **96 kHz** réduit aussi la latence mais double la charge du processeur.

Effets qui ajoutent du retard, c'est normal : capodastre (≈ 3 à 7 ms vers le bas, jusqu'à ≈ 14 ms vers le haut), changement de hauteur de la voix (≈ 23 ms, ≈ 11 en faible
latence), pitch au pied (≈ 13 ms à l'octave), « Guitare → instrument » (20 à 40 ms sur les cordes graves).

### La mesurer, pour caler les boucles

La mesure **ne réduit pas** la latence : elle sert à poser les boucles au bon endroit. Pastille « **Latence** », au choix :
- **À l'oreille** (le plus rapide si une boucle est déjà décalée) : la laisser jouer avec le rythme et bouger le curseur, ou ses
  boutons − / + de 1 ms. Boucle **en retard** : monter la valeur ; en avance : la baisser.
- « **Calibrer avec ma guitare** » (le plus simple pour partir de zéro) : jouer une note nette sur chaque temps du clic, puis déplacer la prise au
  curseur jusqu'à ce que les repères orange tombent pile sur les traits → « Appliquer ».
- « **Mesurer la latence** » : des clics sortent et sont réécoutés. Il faut un micro devant un
  haut-parleur (pas un casque sur les oreilles), ou un câble de la sortie vers l'entrée. Puis « Utiliser pour le calage ». Les
  effets sont coupés pendant la mesure.

**Les boucles déjà enregistrées** : les trois méthodes recalent aussi, sans réenregistrer, les boucles calées au tempo, et elles
gardent cette place après une relance. Seule une boucle enregistrée avec une version plus ancienne de l'app ne bouge pas : la refaire. Les prises suivantes
sont toujours calées sur la nouvelle valeur.

**Quand refaire la mesure** : une fois par couple entrée + sortie, puis seulement si l'un des deux change, ou la fréquence [Mac][PC].

| Changement | À refaire ? |
|---|---|
| Tampon, mode d'E/S [Mac] | non, la valeur est recalculée |
| [PC] partagé → **exclusif**, même carte | non si la fréquence reste la même (valeur recalculée ; vérifier à l'oreille) ; oui si elle change |
| [PC] passage à la carte « **ASIO · …** » | **oui** : pour l'app, c'est une autre carte |
| Autre interface, 48 → 96 kHz [Mac][PC] | **oui** |

Donc choisir d'abord le pilote et la fréquence, mesurer ensuite. Chaque mesure est gardée et revient avec son branchement.

---

## 5. Mixage, retours et balances

### « Mixage & Routage » (*Mixing & Routing*)

Ouvert par le bouton du rack ou du soundboard, ou par le menu « Entrées / Sorties ». Une **ligne par source** (instruments, boucles,
samples, rythme, accompagnement, métronome), une **colonne par sortie** :

| Geste sur une case | Effet |
|---|---|
| glisser verticalement / horizontalement | niveau / balance de cette source dans cette sortie |
| cliquer | couper / rétablir |
| double-cliquer | recentrer |
| « 3 » ou « 4 » sous une paire | n'envoyer qu'à une des deux prises (en mono) |

- « — » = pas envoyé : c'est la cause classique d'un son absent d'UNE sortie.
- Maître : volume, volume par sortie, EQ maître 10 bandes avec réglages tout faits. **LIGNE / MIC −30** par sortie de table.
- **Balances** : « Enregistrer la balance… », puis la rappeler d'un clic ; « (modifiée) » signale une retouche.
- « **Tout remettre par défaut** » : annulable (⌘Z / Ctrl+Z) ; les balances enregistrées restent.
- Un volume qui bouge seul : une pédale d'expression tient peut-être ce fader (c'est affiché).

### Mon retour personnel (casque, in-ears)

« Je veux m'entendre plus fort sans changer la sono » :
1. Déclarer la paire du casque ou des in-ears en « **Casque** » ou « **Retour / in-ears** », sur une **autre paire** que la table.
2. Dans le routage, y envoyer les sources à entendre.
3. Dans « Mixage & Routage », carte « **Retour casque / in-ears** ». La table n'est jamais touchée :
   - curseur **Instruments ↔ Voix** ;
   - « **Me mettre devant** » : jouer et chanter 10 s, ta voix est placée 3 dB au-dessus des instruments ;
   - « **Compresseur voix (dans ce retour seulement)** » ;
   - « **Volume de chaque piste dans ce retour** » (0 à 200 ; « pas envoyée ici » = case éteinte dans la matrice).

Si le casque de l'interface écoute la même paire que la table (souvent 1/2), le faire écouter la paire du retour dans le mixeur interne
de l'interface. In-ears qui s'amincissent quand ça joue fort : vérifier d'abord leur étanchéité dans l'oreille.

**Le clic au batteur seulement** : ligne Métronome, ne laisser allumée que la case de son casque.

---

## 6. Régler la table de mixage ou la sono

Module « **Régler la table de mixage** » (Le groupe → Balances), pas à pas : Ta table → Le branchement → La tranche à
plat → Le niveau d'entrée → Le volume → La voix → C'est réglé. Choisir d'abord « Sono avec bouton PAD, sans GAIN », « Table avec
bouton GAIN » ou « Table numérique ».

⚠️ L'app envoie un **signal très fort** pour régler l'entrée : mettre d'abord à zéro le volume des tranches ET le volume général (elle
demande de le confirmer).

L'essentiel :
- Jack sur l'entrée **LINE** (ni XLR ni INST), **48 V éteint**, PAD enfoncé ou gain au minimum au départ.
- EQ de la tranche au milieu, effets de la table à zéro : le son est déjà fait dans l'app. Pas de compresseur ni de
  réverbe de la table en plus sur la voix, et **un seul anti-larsen à la fois**.
- **Propre au casque mais sale dans la sono = l'entrée de la table sature** : PAD, puis « Entrée de la table : Micro » ou
  moins de niveau dans l'app.
- Long câble ou ronflette : boîte de direct (DI).

Autres modules du même menu : « Balance guidée pas à pas », « Balance répète » (qui entend quoi), « Balance concert » (façade),
« Balance table de mixage » et « Retrouver ma balance ».
