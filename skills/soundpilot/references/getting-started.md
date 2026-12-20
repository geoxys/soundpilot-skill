# SoundSetGo — premiers pas

**Sommaire** : 1. Installer · 2. Premier lancement · 3. Choisir l'affichage et le niveau de l'app · 4. Brancher sa carte son ·
5. Calibrer le niveau d'entrée · 6. Premier son de guitare · 7. Comptes et synchronisation · 8. Données, fichiers, espace disque ·
9. Sauvegardes · 10. Passer d'une machine à l'autre · 11. Plugins et DAW · 12. Pédalier

## 1. Installer

| Plateforme | Comment | Il faut |
|---|---|---|
| **Mac** | l'application SoundSetGo | macOS 13 ou plus ; une interface audio USB pour l'instrument ; un micro de mesure USB pour des mesures justes |
| **iPad** | la même application (pas de version iPhone) | iPadOS 16 ou plus ; une interface USB-C **alimentée** ; plus de 2 sorties pour des casques et retours séparés |
| **PC** | installateur `SoundSetGo-<version>-windows-x64-setup.exe`, ou **zip** autonome | Windows 10 (1809 ou plus récent) ou 11, 64 bits ; WebView2 (déjà là sur un Windows à jour) |

**Gratuit et Pro (Mac, iPad)**
- *Gratuit* : accordeur, métronome, accompagnement, accords, gammes, sonomètre, Enreg studio, calcul de sono, base de conseils,
  aide, gestion groupe, setlist.
- *SoundSetGo Pro* : tout le reste (racks d'effets, soundboard, balances, mesures avancées, plans, rider, cours, prompteur…).
  Abonnement mensuel ou annuel, 7 jours d'essai, partage familial. Le prix est affiché dans l'app : Réglages → « Abonnement ».
  Nouvel appareil : « Restaurer les achats ».
- **PC : pas d'abonnement.**

### L'installateur Windows
- « Windows a protégé votre ordinateur » (SmartScreen) : « Informations complémentaires » → « Exécuter quand même ».
- Composants : l'application, et au choix les plugins **CLAP** et **VST3** pour un DAW.
- **Pour moi** (défaut, sans droits administrateur) : plugins dans `%LOCALAPPDATA%\Programs\Common\CLAP` et `…\VST3`, que tous les DAW
  ne balaient pas. **Pour tous** (administrateur) : dossiers communs, que tous les DAW balaient.
- Mettre à jour = lancer un installateur plus récent. Désinstaller : Paramètres → Applications. Les données restent ; pour repartir
  de zéro, supprimer `%LOCALAPPDATA%\SoundPilot`.

### La version zip (Windows)
- Décompresser le dossier n'importe où (clé USB comprise), le garder **entier**, lancer `SoundPilot.exe`.
- Plugins : dossier `SoundSetGo FX\`, DAW fermés, double-clic sur `Installer.cmd` (ou clic droit « Exécuter en tant
  qu'administrateur » pour tous les comptes).

## 2. Premier lancement

L'accueil a 5 pages. « Passer » est possible ; Échap le ferme, mais il revient au lancement suivant.

1. **Bienvenue dans SoundSetGo**.
2. **« Quel musicien es-tu ? »** : coche ce que tu joues (voix, guitare, basse, batterie, claviers…), puis choisis
   « **Je débute sur SoundSetGo** » (mode facile partout, choisi d'avance) ou « **Je connais déjà SoundSetGo** » (mode expert).
3. **Choisis ton micro** : l'entrée à utiliser ; un vu-mètre confirme qu'un signal arrive. Sur Mac et PC, aussi la sortie.
   Rien dans la liste : brancher, puis rafraîchir (certains appareils USB demandent d'abord leur pilote).
4. **Autorise le micro**. Refusé par erreur :
   - Mac / iPad : réglages du système → Confidentialité → Microphone ;
   - PC : Paramètres → Confidentialité et sécurité → Microphone, y compris pour les applications de bureau.
5. **Calibre le niveau (conseillé)** : utile pour des décibels justes (sonomètre, dosimètre, mode DJ). Peut attendre.

Ensuite :
- créer son **groupe** (Le groupe → Gestion groupe) : plans, rider et balances s'en déduisent ;
- épingler ses outils en **Favoris** avec l'étoile ;
- lire le **tuto** qui s'ouvre à la première visite de chaque module (à revoir : Réglages → « Revoir tous les tutos »).

## 3. Choisir l'affichage et le niveau de l'app

Deux réglages différents, qu'on confond facilement.

### « Affichage » : des mots ou des icônes
Trois boutons en bas de la barre latérale, au-dessus de « Réglages » (aussi dans Réglages → « Affichage »). On peut en changer en jouant.

| Mode | Ce qu'on voit |
|---|---|
| **Simple** | tout en mots, chaque fenêtre en mode facile : l'essentiel, guidé |
| **Visuel** (d'origine) | des icônes ; nom et explication au survol, conseils derrière ⓘ ; petites légendes sous les icônes sur iPad |
| **Expert** | tout en mots, chaque fenêtre en mode expert : tous les réglages |

Juste en dessous :
- « **Éléments masqués** » : montre, grisé, ce que tu as masqué ; un clic sur l'œil le ré-affiche.
- « **Explications** » : les textes d'aide. À couper quand on connaît l'app.
- « **Taille du texte** » : Normale, Moyenne, Grande ; un clic passe à la suivante. Pads et icônes ne grandissent pas. *Mac et iPad
  seulement.*

### « Niveau de l'app » : combien d'outils
Première carte des Réglages : « Mode facile » ou « Mode expert ».
- **Facile** : le menu ne garde que les outils de base et ceux de tes instruments ; les barres et les Réglages sont allégés.
  « **Plus d'outils** » en bas d'un menu montre le reste jusqu'à la fermeture de l'app.
- Les instruments cochés à l'accueil se changent dans **Aide : quels outils pour moi ?**

### Fenêtres à deux modes
Pad, pédale, capo, accordeur, métronome, accompagnement, gammes, cours, partition, trésorerie et racks ont un mode facile
(cartes « Configurations » toutes faites) et un mode expert. Une fenêtre changée à la main garde son choix. Choisir à nouveau
Simple ou Expert remet toutes les fenêtres d'un coup.

Les onglets « Mode facile » / « Mode expert » d'une fenêtre ne se voient qu'en affichage **Visuel** sur Mac et iPad ; en Simple ou
Expert, c'est l'Affichage qui décide.

**« Je ne trouve plus un réglage »** : passer l'Affichage sur Expert (ou l'onglet « Mode expert » en Visuel), puis vérifier « Éléments masqués » et « Plus d'outils ».

## 4. Brancher sa carte son

1. Brancher l'interface, et un **casque** : avec un micro ou un son saturé, une enceinte ouverte part en larsen.
2. Ouvrir un module qui joue (rack, soundboard). L'**assistant** s'ouvre une fois par session ; sinon : bouton « Entrées / Sorties »
   en haut → « **Assistant pas à pas** ».
3. « Nouvelle configuration », puis répondre aux questions :
   **Interface** → **Instruments** → **Entrées** (« Trouver en jouant » repère la prise) → **Sorties** (« Bip » pour vérifier) →
   **Qui entend quoi** (cases déjà cochées comme d'habitude) → **Calibrage** → **Résumé**.
4. Enregistrer la configuration. La fois suivante : « **Reprendre la dernière configuration** », touche Entrée ou n'importe quel
   bouton du pédalier.

| Plateforme | À savoir |
|---|---|
| **Mac** | chaque module peut avoir sa propre entrée et sa propre sortie (« Comme Réglages » sinon). Latence : Réglages → « Latence & mode audio » ; un changement de mode ne vaut qu'au prochain lancement |
| **iPad** | Réglages → Latence → « **Prêt pour la scène…** » vérifie interface, entrées et sorties vues, tampon, pédalier, batterie, économie d'énergie, température. Allumer « Ne pas déranger » à la main |
| **PC** | une carte principale pour tous les modules, plus une seconde carte d'entrée ou de sortie au besoin. Le plus sûr pour jouer : la carte « **ASIO · …** » de l'interface. Sinon « **Mode exclusif (WASAPI)** » dans la pastille Latence, tampon 128 (256 si ça craque) |

PC : si une autre application prend la carte, fermer celle-ci puis « **Reprendre la carte** ».
Pas de son : « **Tu n'entends rien (ou pas tout) ?** » guide pas à pas. Détails : [audio-setup.md](audio-setup.md) et
[troubleshooting.md](troubleshooting.md).

## 5. Calibrer le niveau d'entrée

Tous les sons du rack sont réglés pour une crête d'entrée d'environ **−14 dBFS**. Sans calibrage, ils paraissent faibles ou saturent.

1. Bouton « **Calibrages** » de la barre du haut (orange tant que rien n'est calibré), ou « Calibrer » dans le rack.
2. Régler le **potard de gain de l'interface** quand l'app le demande. Pas de potard : passer l'étape.
3. **Jouer fort jusqu'au bout** (environ 8 s ; 11 s par micro de batterie). Les effets sont coupés pendant la mesure, c'est normal.
   L'app règle l'entrée, puis la sortie.

- Voix : chanter **fort**, à sa distance habituelle du micro. Calibré sur une voix douce, le micro est trop fort et siffle.
- Un calibrage par instrument. À refaire après un changement de guitare, de micro ou d'interface.
- « Rien capté » = mauvaise entrée. « Trop faible » = monter le gain de l'interface.

## 6. Premier son de guitare

1. Les instruments → **Effets guitare & basse**.
2. Appuyer sur **FX** (MUTE = rien ne sort, BYPASS = guitare nue, FX = avec effets).
3. Choisir un des « **Sons signature** » (recherche par style ou par nom), ou « **Création guidée** » (quelques questions), ou
   « **Importer** » un fichier `.fx` reçu.
4. Le garder : étoile ★, « **Sauvegarder** », ou le poser sur un bouton du rack ou un pad du soundboard.

Muet ? Vérifier dans l'ordre : le rack n'est pas en MUTE, l'accordeur n'est pas ouvert (il coupe l'instrument), la bonne entrée est
déclarée, la sortie du casque est cochée. La suite : [rack-live.md](rack-live.md) ; jouer avec des pads : [soundboard-live.md](soundboard-live.md).

## 7. Comptes et synchronisation

Deux choses différentes portent le nom de compte.

**Comptes de l'appareil** (Mac · iPad · PC) : plusieurs personnes sur la même machine, chacune avec ses groupes, prises, sons,
soundboards, effets et réglages.
- Carte « **Compte et mot de passe** », en bas de Gestion groupe : « Protéger par un mot de passe… », « Créer un nouveau compte… »,
  « Gérer les comptes… », « Verrouiller maintenant », déplacer un groupe vers un autre compte.
- Changer de compte redémarre l'app ; sur iPad, la fermer puis la rouvrir.
- ⚠️ C'est un verrou de l'app, pas un chiffrement : les fichiers restent lisibles sur le disque. Noter son mot de passe : ne pas compter sur une récupération.

**Compte SoundSetGo en ligne** (Mac · iPad) : menu SoundSetGo → « Compte SoundSetGo… » sur Mac, bouton « Compte » sur iPad, puis
« **Synchroniser maintenant** ».
- Synchronisés : effets sauvegardés, soundboards, presets de rythme, salles et fiches de concert. **Pas** les prises ni tout le reste :
  pour tout transporter, utiliser l'archive (§ 10).
- La sauvegarde dans le cloud fait partie des offres payantes du compte.
- « **Télécharger** » ouvre le catalogue du site ; avec un compte connecté, ce qu'on y envoie dans SoundSetGo s'installe au retour
  dans l'app. Sur PC, « Télécharger » ouvre aussi le catalogue, mais il n'y a pas de compte en ligne : importer le fichier à la main.

## 8. Données, fichiers, espace disque

| Plateforme | Où sont les données |
|---|---|
| Mac | Réglages → « Données & sauvegarde » → « **Révéler dans le Finder** » |
| PC | `%LOCALAPPDATA%\SoundPilot\`, ou Réglages → Données → « **Ouvrir le dossier** » |
| iPad | dans l'app ; les prises se voient dans Fichiers → Sur mon iPad → SoundSetGo |

**Retrouver un son ou faire de la place** : « **Gestion des fichiers (samples / loops)…** », dans le menu Actions (Mac), le bouton
Actions en bas de la barre latérale (PC) ou Réglages → Données (iPad). Sept onglets :
- **Sons des pads** : écouter, renommer, remettre sur un pad, supprimer ;
- **Prises enregistrées**, avec les « fichiers sans prise » à écouter et à « Remettre dans les prises » ;
- **Soundboards et banques**, **Effets**, **Amplis et IR**, **Contenus** ;
- **Espace disque** : la place prise par catégorie, et le nettoyage.

Les doublons exacts sont signalés et se fusionnent sans rien changer à l'écoute. ⚠️ Certains nettoyages sont définitifs : lire le message.

## 9. Sauvegardes

- **Automatique** : chaque jour, une copie des données **sans l'audio**, gardée 7 jours, dans le dossier `Backups`.
- **À la main** : Réglages → Données → « **Sauvegarder maintenant** ». À faire avant une mise à jour ou un concert.
- **Archive complète** `.scpack` : « **Exporter un SoundSetGo…** » (menu Fichier sur Mac, ou Réglages → Données). Un seul fichier avec
  réglages, groupes, effets et soundboards, sons compris. **Les prises n'y sont pas.**
- **Erreur récente** : ⌘Z (Mac) ou Ctrl+Z (PC), jusqu'à 10 actions.

## 10. Passer d'une machine à l'autre

| Je veux transférer | Fichier | Comment |
|---|---|---|
| **un groupe**, prises comprises | `.soundpilot` | Gestion groupe → « Exporter le groupe », puis « Importer un groupe » ; un nouveau groupe s'ajoute, rien n'est écrasé |
| **tout** sauf les prises | `.scpack` | « Exporter un SoundSetGo… », puis « Importer un SoundSetGo… » → « Importer et remplacer » |
| **un soundboard** avec ses sons | `.sbpack` | menu du soundboard → « Exporter ce soundboard… » / « Importer un soundboard… » |
| **des effets** | `.fx`, `.fxpack` | rack → « Exporter » / « Importer » |
| **un accompagnement**, un rythme | `.spsong`, `.sprhythm` | Accompagnement ou pad Accompagnement → Importer / Exporter ; rythme : Réglages → « Importer des rythmes… » |
| **un branchement** | `.spconfig` | panneau Entrées & Sorties → Configurations ; *Mac et iPad seulement* |

Tous les autres formats valent dans les deux sens entre Mac, iPad et PC. Sur iPad, toucher le fichier dans Fichiers suffit à l'importer ; sur Mac,
le double-clic l'ouvre dans l'app ; sur PC, il ne l'importe pas.

⚠️ À savoir :
- l'archive **remplace** les données de la machine ; les anciennes sont gardées dans un dossier daté à côté. Redémarrer l'app après
  l'import (le PC recharge seul) ;
- le matériel (carte son, pédalier, calibrages) ne voyage pas dans l'archive : refaire le branchement et le calibrage ;
- un `.fx` ne contient pas la capture d'ampli ni l'IR qu'il utilise. Copier aussi ces fichiers ; « Ressources absentes » aide à les
  retrouver.

## 11. Plugins et DAW

| Plateforme | Format | Dans le DAW |
|---|---|---|
| Mac, iPad | **AUv3**, installé avec l'app | effets Audio Unit → SoundSetGo. Absent : ouvrir l'app une fois, puis relancer le DAW |
| PC | **CLAP** et **VST3** | les DAW récents lisent au moins l'un des deux |

- **SoundSetGo FX** : le rack et sa banque d'un millier de sons. Sur PC, on peut automatiser le son, le niveau, le volume guitare, le
  boost, la réverb, le delay, la modulation, le compresseur, le bypass, le capodastre (±12 cases) et la barre de vibrato (pédale en CC 11).
- **SoundSetGo Pads** : le rack plus 12 pads joués par les notes MIDI **60 à 71** ; Program Change = banque.
  Mac / iPad : il joue les soundboards de l'app (l'ouvrir une fois d'abord). PC : il joue un dossier de sons WAV / AIFF.
- Plugin invisible sur PC : ajouter son dossier dans les réglages du DAW, ou réinstaller « pour tous », DAW fermé.

**Enregistrer l'application dans un DAW** : menu Actions → « **Enregistrer vers un DAW…** ». Il faut un câble audio virtuel :
BlackHole sur Mac, VB-CABLE sur PC. Pas sur iPad. Dans le DAW, couper l'écoute d'entrée de la piste, sinon on s'entend deux fois.

**L'inverse, des plugins dans SoundSetGo** : le rack peut héberger un effet tiers, Audio Unit sur Mac et iPad, VST3 sur PC.

## 12. Pédalier (facultatif)

- Le pédalier SoundSetGo (10 boutons, plus A et Z) se branche en USB. Un autre pédalier MIDI marche aussi : apprendre ses boutons dans
  l'app. MIDI **Bluetooth** : iPad seulement.
- Réglages → **Pédalier** : double clic, appui long, luminosité des LED, zone de test.
- Mettre à jour son programme (Mac, iPad, PC) : « **Pédalier : mettre à jour le firmware…** », puis rebrancher en maintenant le
  **premier bouton** enfoncé, et suivre la fenêtre.
- Avec un DAW : maintenir **Z** en branchant = mode DAW ; maintenir **A** = mode clavier pour GarageBand. Le mode est retenu ; SoundSetGo
  remet le pédalier en mode normal.
- Usage au pied, module par module : [modules.md](modules.md), section 7.
