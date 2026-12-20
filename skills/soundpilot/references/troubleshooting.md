# Dépannage audio — quand ça ne marche pas

Lire ce fichier **en premier** quand quelque chose ne va pas. Les réglages de fond (branchement, mixage, calibrage, latence) sont
dans **[audio-setup.md](audio-setup.md)**. Pour le jeu : boucles, pads, programme → **[soundboard-live.md](soundboard-live.md)** ;
pédales, scènes, nappes → **[rack-live.md](rack-live.md)**.

Repères : **[Mac]**, **[iPad]**, **[PC]** (Windows) ; sans repère, c'est pareil partout.

**Méthode** : du plus probable au plus rare, **une action à la fois**, en disant ce que l'utilisateur doit voir ou entendre si c'est
réglé. Première question : **les vu-mètres d'entrée bougent-ils ?** Oui → le problème est en aval (rack, routage,
sortie). Non → en amont (câble, entrée, gain, autorisation du micro).

**Sommaire** — [Pas de son](#pas-de-son-du-tout) · [Une sortie muette](#rien-ne-sort-dune-sortie-de-linterface) ·
[Son doublé, aigre, sourd](#le-son-nest-pas-le-bon) · [Larsen](#larsen) · [Souffle, ronflette, niveau](#niveau-souffle-ronflette) ·
[Craquements, coupures](#craquements-et-coupures) · [Retards](#ça-joue-en-retard) · [Pédalier](#pédalier) ·
[Pédale d'expression](#pédale-dexpression) · [Son ou capture absents](#un-élément-du-son-est-absent) ·
[Enregistrements](#enregistrements) · [Plugins et DAW](#plugins-et-daw) · [Windows](#windows) · [iPad](#ipad) ·
[Données, disque](#données-sauvegarde-espace-disque) · [Checklist concert](#checklist-avant-concert)

---

## Pas de son du tout

### 1. Ouvrir « Tu n'entends rien (ou pas tout) ? »

L'app a un assistant pour ça (*Can't hear anything (or not everything)?*) : bouton du panneau **Entrées & Sorties** (barre du haut →
« Entrées / Sorties » → « Entrées / Sorties… », sous le routage) et de l'assistant de branchement.

Son principe : il envoie un **bip directement sur une sortie, sans passer par le routage**.

| Le bip… | Conclusion | Suite |
|---|---|---|
| **s'entend** | interface, câble et casque sont bons | le réglage est dans SoundSetGo : [point 2](#2-le-bip-sentend-mais-pas-linstrument) |
| **ne s'entend pas** | SoundSetGo n'y est pour rien | interface ou système : [point 3](#3-le-bip-ne-sentend-pas) |

Faire « Bip » sur chaque sortie (ou « Bip sur toutes les sorties ») et répondre à « Entendu ? ». La fenêtre signale aussi ce
qu'elle repère : interface débranchée, son coupé, volume à zéro, module branché sur une autre carte, accordeur qui coupe le rack…

**« Demander à une IA »** : la même fenêtre prépare un texte qui décrit l'interface, le routage et le résultat des bips.

> **Si l'utilisateur te colle ce texte** : réponds pas à pas, puis termine par **un seul** bloc de code balisé `soundpilot`, au format donné
> dans le texte. N'utilise que les identifiants et les numéros de prise qui y sont listés, et n'y mets que ce qui doit
> changer. Il colle ta réponse dans l'app (« Coller et lire »), voit les changements, puis « Appliquer » ; « Annuler ces
> réglages » revient en arrière. Le bloc ne règle ni l'interface, ni le système, ni les effets : donne cela en texte.

```soundpilot
{ "soundpilot": 1, "outputs": {"3": "headphones", "4": "headphones"}, "inputs": {"1": "guitar"},
  "routing": {"guitar": ["1/2", "3/4"]}, "masterVolume": 100 }
```

### 2. Le bip s'entend, mais pas l'instrument

1. **La barre du rack est sur FX** (ni MUTE ni BYPASS).
2. **Le bouton « Entrées / Sorties » est-il rouge ?** « Aucune entrée déclarée → muet » : déclarer l'instrument sur son entrée.
3. **Le vu-mètre d'entrée bouge-t-il ?** Sinon : câble, bonne prise, potard de gain, 48 V pour un micro à condensateur.
4. **Aucune entrée ne bouge nulle part** : autorisation du micro. [Mac] Réglages Système → Confidentialité et sécurité →
   Micro ; [iPad] Réglages → SoundSetGo → Micro ; [PC] voir [Windows](#windows).
5. **La case de l'instrument** est allumée dans la bonne colonne de « Mixage & Routage », et son volume n'est pas à zéro.
6. **Dans le soundboard, engager un pad d'effet** (ou un pad BYPASS pour le son nu) :
   - [Mac][iPad] sans lui, l'instrument y est muet, même si le rack était sur FX ;
   - [PC] l'instrument garde l'état du rack (FX, BYPASS, MUTE) tant qu'aucun pad d'effet n'a servi ; couper le dernier pad d'effet
     met le rack en MUTE.

   Une boucle se lance quand même, mais **sans pad d'effet la guitare peut donner une prise muette** : voir
   [Enregistrements](#enregistrements).
7. **L'accordeur est ouvert** : il coupe le rack. Cocher « Entendre l'instrument » ou le fermer.
8. **Une pédale d'expression réglée sur le volume** est au talon.
9. **« Guitare coupée »** (rouge dans la barre) : « Guitare → instrument » joue seul. Cliquer la pastille.

[Mac] **L'accordeur réagit mais le rack est muet** : chaque module peut écouter une interface différente. Choisir la même
dans la barre des deux modules.

### 3. Le bip ne s'entend pas

1. Volume du casque, des enceintes, de l'interface ; boutons CUT / DIM / ALT.
2. Interface branchée, allumée, choisie dans l'app.
3. Mixeur interne de l'interface : section suivante.
4. Un autre logiciel tient la carte (DAW) : le fermer.
5. Débrancher tout, rebrancher l'interface seule, rouvrir SoundSetGo. Essayer le casque sur la prise de l'ordinateur : muet là
   aussi, c'est le casque.

## Rien ne sort d'une sortie de l'interface

Piège n° 1 des interfaces à plusieurs sorties : leur **mixeur interne** (logiciel du constructeur) décide ce que reçoit
chaque prise. SoundSetGo ne peut pas le régler. Ce que l'app envoie y porte le nom « DAW 1+2 », « DAW 3+4 », « Playback » ou « USB ».

- **Casque muet** : mettre la prise casque sur **MAIN MIX**, ou monter « DAW 1+2 » dans le **CUE** qu'elle écoute (les Cue A / B
  partent vides) ; enlever les MUTE.
- **Sortie 3 et plus muette** : la mettre sur **DAW THRU** / « DAW 3+4 ». Baisser d'abord le volume de l'ampli : ça sort à plein niveau.
- **Ampli à peine audible sur POWER AMP IN** : le bouton de volume de l'interface ne pilote parfois que 1/2, et cette prise n'a pas de
  préampli.
- Où chercher : Audient → System Panel ; Focusrite → Focusrite Control ; MOTU → CueMix ; RME → TotalMix ; Universal Audio → Console. La
  fenêtre « Tu n'entends rien… » détaille par marque.
- **Le bip sort mais pas une source précise** : sa case est sur « — » dans « Mixage & Routage ».
- **Voix et guitare mélangées sur toutes les sorties** : corriger les cases. Redéclarer une sortie garde ses coches
  ([pourquoi](audio-setup.md#changer-ce-qui-est-branché-sur-une-sortie)).

## Le son n'est pas le bon

| Symptôme | Cause probable | Que faire |
|---|---|---|
| **Un son clair en plus de l'effet** | écoute directe de l'interface | test : quitter SoundSetGo et jouer. On s'entend encore → couper l'écoute directe ([PC] et « Écouter ce périphérique » de Windows). Sinon : instrument déclaré sur deux entrées, ou entrée en stéréo |
| **Aigre, brouillon** au casque ou dans la sono | « Baffle simulé » décoché sur cette prise (bouton rouge) | le recocher, ou « ↺ » |
| **Sourd, étouffé** dans un vrai ampli | « Baffle simulé » resté coché | déclarer la prise « Ampli guitare » |
| **Propre au casque, sale dans la sono** | l'entrée de la table sature | PAD, ou « Entrée de la table : Micro » ([table](audio-setup.md#6-régler-la-table-de-mixage-ou-la-sono)) |
| **Bips de notification dans la sono** | sons du système | pastille « Sons système » [Mac][PC] ; [iPad] mode Concentration |

## Larsen

**Tout de suite** : baisser le retour ou le volume de la voix, éloigner le micro des enceintes. Puis, dans l'ordre :

1. **Placement** : façade devant les micros, dos du micro vers le retour, chanter près du micro.
2. **Le gain du micro n'est pas trop haut** : recalibrer en chantant **fort**. Si la voix manque, monter son volume, pas son gain d'entrée.
3. **Pastille « Anti-larsen »** (*Anti-feedback*) de la barre allumée. Orange « Micro sans protection » = elle est éteinte. Elle pose des
   filtres étroits sur ce qui siffle, puis réduit le micro si ça continue.
4. **Avant de jouer** : menu de la pastille → « **Tester la marge de larsen…** ». Ça siffle brièvement, c'est voulu ; les filtres trouvés
   restent en place.

| Réglage du menu | Quand y toucher |
|---|---|
| Sensibilité (Prudente / Normale / Réactive) | Réactive si ça part trop vite ; Prudente si des notes tenues sont filtrées |
| Profondeur des filtres (−12 / −22 / −30 dB) | plus profond si la même note revient |
| Réduction du micro (Jamais à −24 dB) | baisser si la voix est coupée quand on chante fort |
| Porte du micro (−12 dB dans les silences) | micro ouvert qui traîne entre les phrases |
| Guitare : Coupé (larsen libre) / Surveiller / Protéger | « Protéger » pour une guitare qui accroche ; « Coupé » garde le larsen musical |
| « Qui siffle » | savoir si c'est la voix ou la guitare |

« Débordé » : les filtres ne suffisent plus, baisser le retour ou le gain. Ne pas cumuler avec l'anti-larsen de la table.

**Mégaphone, talkie et autres voix saturées** sifflent plus vite : la saturation remonte tout ce qui est faible. L'app les protège à part ;
si ça siffle encore, se rapprocher du micro, baisser le retour, ou prendre une voix claire.

**« Micro et haut-parleurs du Mac : attention au larsen »** ([PC] « … de l'ordinateur ») : le micro irait dans les haut-parleurs
intégrés. Mettre un casque, ou « Activer quand même ». La question revient à chaque session, c'est voulu.

## Niveau, souffle, ronflette

| Symptôme | Que faire |
|---|---|
| Trop faible, plat | potard de l'interface puis recalibrer ([audio-setup §3](audio-setup.md#3-calibrer-les-niveaux)) |
| Distorsion, témoin rouge sur l'interface | baisser le **potard** : rien ne le rattrape dans l'app |
| « Micro trop fort : gain d'entrée de la voix ramené… » | normal : l'app a corrigé un gain trop haut ; « Annuler » possible |
| **Souffle** sur les sons saturés | potard plus haut puis recalibrer ; bouton « **Anti-Souffle** » du rack. Un peu de souffle en grosse saturation est normal |
| L'anti-souffle mange les fins de notes | baisser sa dose |

**Ronflette ou buzz quand tu ne joues pas** — le test : débrancher le chargeur du portable et jouer sur batterie.
1. Elle tombe → c'est le **chargeur** : cordon à trois broches (avec terre), ou batterie.
2. Sinon l'**USB** : interface directement sur l'ordinateur, sans hub.
3. Les **autres alimentations** (pédales, ampli, écran) : les débrancher une à une ; tout sur la même multiprise ; boîte de direct avec
   « ground lift ». **Ne jamais supprimer la terre d'une prise.**
4. Elle change en tournant la guitare → les micros captent : s'éloigner de l'ordinateur. Elle cesse en touchant les cordes → masse ou
   blindage de la guitare.

Le module **Testeur de câbles** (onglet « Ronflette ») aide à trancher, et repère un câble mort ou un faux contact.

## Craquements et coupures

**Craquements** (le calcul ne tient pas) :
1. **[PC]** passer en **ASIO** ou en **Mode exclusif** d'abord : en partagé, changer le tampon ne fait rien.
2. **Monter le tampon** (pastille « Latence ») : 256, puis 512.
3. Ordinateur **sur secteur**, sans économie d'énergie ; fermer les autres applications.
4. Son plus léger, 48 kHz plutôt que 96, une seule version de la guitare (avec OU sans baffle).
5. [Mac] Mode d'E/S remis sur **Auto**, puis relancer l'app.

Charge du processeur dans la barre : verte sous 80 %, ambre jusqu'à 150 %, rouge au-delà (100 % = un cœur).

**Coupures nettes, « N décrochages », « L'interface décroche »** : l'ordinateur perd l'interface, toutes les apps se taisent en même temps. Ce
n'est pas un réglage de l'app. Dans l'ordre : **changer le câble USB** (cause n° 1, et de loin) ; brancher le bloc secteur de
l'interface ; autre port, sans hub. Puis « Repartir de zéro » et surveiller le compteur.

**Craquement quand le câble bouge** : câble ou jack.

## Ça joue en retard

| Symptôme | Que faire |
|---|---|
| Retard entre la corde et le son | [réduire la latence](audio-setup.md#4-la-latence) : pas de Bluetooth, même interface en entrée et sortie, tampon plus petit, [PC] ASIO ou exclusif |
| Retard avec **un** effet seulement | normal pour le capodastre, le changement de hauteur et « Guitare → instrument » sur les graves |
| **Boucle** toujours un poil en retard (ou en avance) | pastille « Latence » : pendant qu'elle joue, monter la valeur si elle est en retard, la baisser si elle est en avance. Ou « Calibrer avec ma guitare ». Les boucles déjà enregistrées se recalent aussi et gardent leur place après une relance (sauf celles d'une version plus ancienne de l'app, à refaire) ([détail](audio-setup.md#la-mesurer-pour-caler-les-boucles)). Pastille absente : Réglages → « Niveau de l'app » → Expert |
| Seconde carte en retard | normal (quelques dizaines de ms) : garder l'instrument principal sur la première |

## Pédalier

| Symptôme | Que faire |
|---|---|
| Absent (pastille « Pédalier » pas orange) | câble USB de **données**, pas de charge seule ; autre port. [PC] le fermer dans tout autre logiciel : sous Windows, un port MIDI = un seul programme |
| Les boutons ne font pas ce qu'on attend | vue « **Pédalier** » : qui le tient, ce que fait chaque bouton, « Derniers appuis », « Simuler l'appui » |
| Un bouton répond en retard | il attend un double clic ou un appui long : Réglages → « Pédalier — gestes au pied et LED » |
| LED éteintes environ 4 s après avoir quitté l'app | normal |
| Figé, LED allumées | [Mac] relancé tout seul ; sinon débrancher, rebrancher |

**Modes, choisis au branchement** (couleur du chenillard) :

| Chenillard | Mode | Geste |
|---|---|---|
| **bleu** | SoundSetGo | aucun |
| **orange** | DAW (commandes CC 102 à 113) | tenir **SW12** en branchant |
| **violet** | clavier, pour GarageBand (qui doit être au premier plan) | tenir **SW11** en branchant |

Refaire le même geste pour revenir au bleu. Un DAW qui joue une note à chaque appui = pédalier en bleu, le passer en orange. SoundSetGo
ouvert reprend toujours son mode à lui.

**Mettre à jour le firmware** (version actuelle **2026.12.02**) — menu **Actions** [Mac][PC], ou Réglages → Pédalier →
« Pédalier : mettre à jour le firmware… » :
1. Débrancher, **tenir SW1**, rebrancher : un disque « CHEVRON » apparaît (« CIRCUITPY » sur un ancien firmware).
   [iPad] le montrer à l'app avec « Désigner le disque… ».
2. « **Mettre à jour le firmware** ».
3. « **Éjecter le disque** », puis rebrancher **sans** SW1. [iPad] pas d'éjection : attendre 5 secondes avant de débrancher.

## Pédale d'expression

| Symptôme | Que faire |
|---|---|
| Aucun effet | cocher « **Active pédale expression 1** » (ou 2) ; puis la bouger : elle s'active au premier mouvement |
| Bouge sans effet | mauvais numéro de CC (le pédalier envoie 11 et 4) ; pédale débranchée |
| **Bouge toute seule, « flotte »** | mauvais contact : enfoncer la fiche à fond, nettoyer ou changer le jack. Le firmware 2026.12.02 la reconnaît et l'éteint le temps du défaut (⚠️ non vérifié sur le matériel) |
| Bloquée à 100 % | polarité inversée (Yamaha, certaines Korg) : sélecteur sur « Roland » ou câble adaptateur |
| N'atteint pas le minimum ou le maximum | « Calibrer… » : talon, milieu, pointe |

Réglages de jeu (wah, volume, pitch au pied) : [rack-live.md](rack-live.md).

## Un élément du son est absent

- « **Effet chargé sans : …** » : la capture d'ampli ou la réponse de baffle n'est pas sur cet appareil (un son partagé n'emporte que
  leur nom). « **Résoudre…** » → « Utiliser « … » », « Importer le fichier… » ou « Où le télécharger ».
- **L'ampli change quand on charge un son** : « Vraie capture de l'ampli » → Toujours, Jamais ou Demander.
- **Instrument en plugin muet ou remplacé** (« Jouer un instrument en plugin », dans « Guitare → instrument ») : s'il manque, échoue ou refuse
  la fréquence, la banque de sons de l'app joue à sa place. « Rechercher à nouveau », ou revenir à 48 kHz. ⚠️ non vérifié
  avec de vrais plugins du commerce.

## Enregistrements

| Symptôme | Que faire |
|---|---|
| Prise **muette** | vérifier la source choisie et sa barre de niveau avant d'enregistrer |
| **Boucle de guitare muette** | engager un pad d'effet (ou BYPASS) **avant** d'enregistrer : la boucle prend la guitare telle qu'elle sort du rack. [PC] rack en MUTE = silence. [Mac] interface qui tient entrée et sortie ensemble : silence aussi ; sinon, et sur [iPad], la boucle prend l'entrée sans effet |
| « Rien n'a été capté : la capture s'est arrêtée avant toi » | interface perdue ou rack arrêté pendant la prise : câble USB, puis refaire |
| Clic entendu dans la sono | éteindre la case Métronome de la table |
| Prise disparue de la liste | [« Gestion des fichiers »](#données-sauvegarde-espace-disque) → « Prises enregistrées » : « Fichiers sans prise » → « **Remettre dans les prises** » |
| Fenêtre du studio fermée par erreur | la prise est enregistrée quand même ; seule la poubelle la supprime |

## Plugins et DAW

**Enregistrer SoundSetGo dans un DAW** [Mac][PC] : menu Actions → « **Enregistrer vers un DAW…** ». Il faut un câble audio virtuel : [Mac]
BlackHole 2ch, [PC] VB-CABLE (choisir « CABLE Output » en entrée du DAW). Rien n'arrive : même fréquence des deux côtés, puis
« Bip de test vers le DAW ». Son doublé : couper l'écoute de la piste dans le DAW. Pas sur iPad.

**Utiliser SoundSetGo dans le DAW** (« SoundSetGo FX », « SoundSetGo Pads ») :

| Symptôme | Que faire |
|---|---|
| [Mac] plugin (Audio Unit) invisible | ouvrir SoundSetGo une fois, puis relancer la recherche de plugins du DAW |
| [Mac] « Banque de sons absente », « Aucun soundboard exporté » | ouvrir SoundSetGo une fois, puis « Recharger » |
| Pads gris dans SoundSetGo Pads | ils demandent l'application complète |
| [PC] VST3 invisible (FL Studio surtout) | installé « pour ce compte » : réinstaller en administrateur, ou ajouter `%LOCALAPPDATA%\Programs\Common\VST3` aux dossiers du DAW ; rescanner |
| [PC] CLAP invisible | lu par REAPER ≥ 6.71, Bitwig, Studio One, FL récent ; ailleurs, prendre le VST3 |

**Effets d'autres marques dans le rack** : rubrique « Plugins (AUv3) » ou [PC] « Plugins (VST3) ». [PC] un plugin qui plante arrête le son ;
l'app l'écarte ensuite.

## Windows

| Symptôme | Que faire |
|---|---|
| Aucune entrée ne bouge | Paramètres → Confidentialité et sécurité → Microphone : autoriser l'accès, y compris aux **applications de bureau** |
| « La carte s'est ARRÊTÉE » | débranchée, ou prise par une autre application : rebrancher ou fermer celle-ci, puis « **Reprendre la carte** » (fenêtre « Tu n'entends rien… ») |
| Plus de son dans les autres applications | normal en mode exclusif : le décocher pour les réentendre |
| SoundSetGo muet quand un DAW est ouvert | le DAW tient la carte : le passer en WASAPI partagé ou le fermer |
| Une seule paire de sorties | choisir la carte « **ASIO · …** » |
| Pas de carte « ASIO · … » | installer le pilote du constructeur (64 bits) |
| Fréquence impossible à changer | fixée par Windows en partagé : exclusif ou ASIO |
| « Windows a protégé votre ordinateur » | « Informations complémentaires » → « Exécuter quand même » |
| Fenêtre vide | installer ou réparer **WebView2** de Microsoft Edge |
| « Le moteur audio s'est arrêté » | souvent aucune carte n'a pu s'ouvrir ; le détail est dans `%LOCALAPPDATA%\SoundPilot\moteur.log` |

## iPad

- **Avant de jouer** : Réglages → « Latence & mode audio (effets live) » → « **Prêt pour la scène…** » contrôle interface, nombre de sorties, tampon, pédalier,
  batterie, économie d'énergie et température.
- Pastille en bas d'écran (batterie, « Économie d'énergie », « iPad trop chaud ») : brancher sur un hub USB-C alimenté, couper l'économie
  d'énergie, sortir l'iPad du soleil et de sa housse.
- **Trous dans le son** : laisser « Entrée audio en temps réel » allumée.
- **Appel ou notification qui coupe le son** : allumer « Ne pas déranger ».
- **Tout sort sur 1/2** : iPadOS ne donne peut-être que deux sorties. ⚠️ non vérifié sur iPad réel.

## Données, sauvegarde, espace disque

« **Gestion des fichiers (samples / loops)…** » s'ouvre par le menu **Actions** [Mac][PC], ou par Réglages → « Données &
sauvegarde » [iPad].

| Besoin | Où |
|---|---|
| **Annuler** une action | ⌘Z / Ctrl+Z ; liste des 10 dernières dans le menu Édition [Mac] ou en bas à gauche [PC] |
| **Sauvegarder** | Réglages → « Données & sauvegarde » → « Sauvegarder maintenant ». L'app fait aussi une copie par jour, gardée 7 jours |
| **Changer d'ordinateur** | même endroit : « **Exporter un SoundSetGo…** » puis, sur l'autre, « **Importer un SoundSetGo…** » et redémarrer. ⚠️ **Sans les prises enregistrées** ; l'import remplace le contenu, l'ancien est gardé dans un dossier daté |
| **Disque plein** | « Gestion des fichiers » → « **Espace disque** » : vider corbeilles, caches, anciennes sauvegardes. Vider une corbeille empêche d'annuler les dernières actions |
| Sons dans aucun pad | même fenêtre, « **Faire de la place…** » |
| Dossier des données | [Mac] Réglages → « Révéler dans le Finder » ; [PC] `%LOCALAPPDATA%\SoundPilot` (reste après une désinstallation) |
| Mot de passe de compte oublié | pas de récupération possible dans l'app pour l'instant |

---

## Checklist avant concert

**La veille**
1. Enregistrer une **configuration de branchement** pour la salle, avec ses observations (mixeur de l'interface, ampli, table).
2. Firmware du pédalier à jour, chenillard **bleu** au branchement.
3. « Sauvegarder maintenant » ou « Exporter un SoundSetGo… ».
4. Garder un tampon **éprouvé** en répète ; ne rien mettre à jour le jour même.

**Sur place**
5. Ordinateur et interface **sur secteur**, câble USB direct, un câble de rechange. [iPad] « Prêt pour la scène… ».
6. Bouton « Entrées / Sorties » ni rouge ni sur la mauvaise interface.
7. **Bip** sur chaque sortie.
8. « Baffle simulé » : coché vers la sono et les casques, décoché vers un ampli.
9. Régler l'entrée de la **table**, volumes à zéro ([comment](audio-setup.md#6-régler-la-table-de-mixage-ou-la-sono)).
10. **Calibrer** en jouant et en chantant au niveau du concert.
11. **Clic** au seul casque du batteur ; retours réglés, puis balance enregistrée.
12. **Anti-larsen** allumé et marge testée ; **Sons système** coupés, autres applications fermées.
13. Au pied : essayer chaque scène, chaque pad et la pédale d'expression.
