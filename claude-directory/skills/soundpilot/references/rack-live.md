# Jouer avec le rack d'effets

Ce fichier répond aux « comment je fais… » d'un musicien **devant son rack** : trouver un son, le ranger sur un
bouton, le rappeler au pied, brancher une pédale d'expression, tenir une nappe, jouer un autre instrument avec sa
guitare. Il vaut pour les quatre racks (guitare & basse, voix, synthé, batterie), sur Mac, iPad et PC, sauf mention.

Ailleurs : brancher et régler la carte son → [audio-setup.md](audio-setup.md) · fabriquer un fichier `.fx` →
[fx-presets.md](fx-presets.md) · « quel son pour tel ampli ? » → [gear-equivalents.md](gear-equivalents.md) · les pads
du soundboard → [soundboard-live.md](soundboard-live.md) · pannes générales →
[troubleshooting.md](troubleshooting.md).

**Sommaire** — 1. Partir en deux minutes · 2. La page · 3. La barre du haut · 4. Trouver un son · 5. Scènes : les 10
boutons · 6. Façonner le son · 7. Niveaux · 8. Pédales d'expression · 9. Pédalier · 10. Nappe et auto solo ·
11. Guitare → instrument · 12. Dans un DAW · 13. Questions fréquentes

## 1. Partir en deux minutes

1. Choisis l'entrée et la sortie dans la barre Entrée / Sortie. **Casque ou sono**, pas les haut-parleurs de
   l'ordinateur avec un micro : c'est le larsen assuré (sur Mac, l'app prévient et demande « Activer quand même »,
   *Turn on anyway*).
2. Clique **« FX »**.
3. Clique **« Recalibrage »** (*Recalibrate* ; orange tant que rien n'a été calibré). Règle d'abord le gain de ta
   carte son (crêtes entre −18 et −8 dBFS), puis **joue fort pendant les 8 secondes** de mesure ; les effets se
   taisent pendant ce temps. L'app cale l'entrée à −14 dBFS de crête, le niveau pour lequel tous les sons sont faits.
   À refaire si tu changes de guitare, de micros, de volume ou de carte son.
4. Ouvre **« Sons signature »** (*Signature tones*) et clique un son : tu l'entends tout de suite.
5. Il te plaît ? Glisse-le sur un des 10 boutons du rack.

## 2. La page

**Trois affichages** (*Simple · Visual · Expert*, rubrique « Affichage », *Display*) :

| Affichage | Ce que tu vois |
|---|---|
| **Simple** | tout en mots : l'en-tête, la barre, le rack d'effet (et les kits pour la batterie). Les fenêtres s'ouvrent en mode facile |
| **Visuel** (d'origine) | tout en icônes : le nom et l'explication viennent au survol (sur iPad, une légende sous l'icône) |
| **Expert** | tout en mots, tous les réglages |

Un réglage cité ici est introuvable ? Tu es sans doute en Simple : passe en Visuel ou Expert.

**Quatre onglets** en Visuel et Expert (grisés en MUTE et en BYPASS) :

| Onglet | Contenu |
|---|---|
| **« Jouer »** (*Play*) | le rack d'effet : tes 10 boutons, les banques |
| **« Niveaux »** (*Levels*) | gain, volume, vumètres, boost, anti-souffle, latence, renfort des saturés |
| **« Façonner le son »** (*Shape the sound*) | amplis, réglages détaillés, chaîne, 2e ampli, EQ de sortie, analyse tonale |
| **« Synthés & plug-ins »** (*Synths & plug-ins*) | Guitare → instrument, synthé poly (guitare seulement), effet d'un autre éditeur (Audio Unit sur Mac et iPad, VST3 sur PC) |

Les blocs se déplacent par leur poignée et se masquent par l'œil ; le rack d'effet, lui, ne se masque jamais. « Sons
signature », « Création guidée », « Recalibrage » et les pédales d'expression sont des **fenêtres** ouvertes par un
bouton : ne cherche pas de bloc à leur nom dans la page.

**La disquette** est grise quand tout est enregistré, **jaune clignotante** quand le son a bougé. Elle demande où
enregistrer : seulement dans ce pad, dans ses copies, partout où ce son sert, ou sur un nouveau pad.

**« Piloté par le pad « X » »** à la place de MUTE / BYPASS / FX : un pad du soundboard tient le rack. Un clic sur la
pastille ramène au soundboard.

**Plusieurs instruments ensemble** : chaque famille (guitare, voix, synthé, batterie) a son rack, sur **son entrée déclarée** dans
l'assistant de branchement. Mac et iPad : ouvre le second rack en panneau par-dessus le premier. PC : il joue derrière avec son
dernier son, mais guitare et voix y sont **muettes d'usine** ; l'icône haut-parleur de leur ligne, dans « Mixage », les rend.

## 3. La barre du haut

| Bouton | Effet | Clavier |
|---|---|---|
| **MUTE** | plus rien ne sort | M (Espace = MUTE ⇄ FX) |
| **BYPASS** | l'instrument nu | P |
| **FX** | avec les effets | F |
| **Boost** | un coup de volume pour le solo | B |

Sous FX : le nom du son, et **« Niveau du FX »** (*FX level*) pour monter ou baisser **ce son-là seulement** (puis la
disquette).

À côté, des boutons fixes : **Boost, Reverb, Modulation, Capodastre, Anti-Souffle, Delay, Compresseur, Pédale**, plus
deux places pour les effets propres au son. Cliquer un effet absent du son en ajoute un, discret. Bouton éteint et non
cliquable : le son n'a pas cet effet, et il n'en existe pas de réglage passe-partout (électro, EQ, gate, voix). Le
badge **« Raccourci »** (*Shortcut*) donne au bouton une lettre du clavier ou un bouton du pédalier.

**Bleu ou orange ?** Boost, Capodastre et Pédale ont deux portées, qu'un **appui long** échange :
- **« Global »** (*Global*, bleu) : reste en place quand tu changes de son ;
- **« Ce son seulement »** (*This sound only*, orange) : ne vaut que pour le son en cours, et revient avec lui.
  Capodastre : retenu sans enregistrer. Boost : enregistre le son. Pédale : [pas à
  pas](#une-pédale-pour-un-seul-son-pas-à-pas).

**Boost** : « Niveau » pour le volume, « Gain » pour pousser l'ampli, « Caractère » pour la couleur (Neutre, Treble
booster, Médiums, Gras). Le caractère ne s'entend qu'avec du gain. Double-clic sur un bouton du rack = le son et le
boost d'un coup.

**Capodastre** (*Capo*) : jusqu'à **12 cases** vers le haut ou vers le bas, ou « de » ton accordage « vers » un autre
(jouer un morceau en mi bémol sans désaccorder). Un son peut être marqué « Ce son se joue SANS capo ». L'ampli ou la
guitare acoustique s'entendent encore dans la pièce à la vraie hauteur : juge au casque ou fort.

**Anti-souffle** — coupé d'origine ; trois outils à ne pas confondre :
- **« Réduction du souffle (silence) »** (*Hiss reduction (when silent)*) : le souffle entre les notes ;
- **« Noise gate »** : ferme quand tu ne joues pas. Ne touche plus les cordes et clique « Régler sur ce silence »
  (*Set from this silence*) ;
- **« Réduction des bruits de gestes »** (*Finger / gesture noise reduction*) : frottements et doigts sur les cordes.

Les fins de notes sont mangées ? C'est trop fort : baisse, ou coupe le gate.

**Anti-larsen** — dans la barre Entrée / Sortie : pour la voix, marche ou arrêt ; pour la guitare, Coupé, Surveiller
ou Protéger. « Tester la marge de larsen… » (*Test the feedback margin…*) dit de combien tu peux encore monter ;
« Effacer les filtres » (*Clear filters*) repart de zéro quand tu changes de place ou de salle. Un larsen se règle
d'abord par la **position** : micro derrière les enceintes.

## 4. Trouver un son

La banque compte **plus de 1 000 sons**. Ils sont « dans le style de » : des recréations, pas des produits des marques
ni des artistes cités.

- **Je sais ce que je cherche** : tape-le dans la recherche, un artiste, un effet ou un style (« wah », « high
  gain »).
- **Je connais le genre** : les rubriques. Guitare : clair (blues, rock, jazz-rock), funk / soul / reggae, classic
  rock, metal, grunge, pop / punk, lead, ambiances, basse, **basse depuis guitare**, électro, guitare → instrument,
  synthé poly. Voix : chant, EQ, vocodeur, harmoniseur, fun, lo-fi… Batterie : un son par micro, ou le kit entier.
- **Je veux voir d'un coup d'œil** : l'étiquette du pad, CLEAN, CRUNCH, DISTO, FX ou INSTRUMENT.
- **Je ne sais pas** : **« Essayer »** (*Try one*) tire un son au hasard en changeant de style, sans resservir les
  derniers.
- **Je garde l'ampli, je veux une surprise** : le trèfle **« J'ai de la chance ? »** (*I'm feeling lucky?*) tire un
  style et des réglages cohérents. L'ampli, le baffle et les captures ne bougent pas ; « Revenir » (*Go back*) annule.
- **Je veux le fabriquer** : **« Création guidée »** (*Guided creation*) pose les questions une à une : type de son,
  égalisation, attaque & dynamique, modulation, espace, valider. Compare en route avec « Sans effet » et « Avant ce
  panneau ».

**Garder un son** : l'étoile le met dans « Favoris » (*Favorites*). « Sauvegarder » (*Save*) le range dans « Mes
effets » (*My effects*), ou retouche le son signature lui-même ; l'original se retrouve par **clic droit → « Reprendre
le réglage d'origine »** (*Restore the original settings*). « Exporter » et « Importer » (*Export, Import*) échangent
des fichiers `.fx`. Ces trois boutons sont dans l'en-tête en affichage Visuel ou Expert ; en Simple, un fichier
s'importe par un bouton vide du rack → « Un fichier « .fx » ».

**« Ressources absentes »** (*Missing resources*) : le son utilise une capture ou un baffle que cette machine n'a pas.
« Résoudre… » (*Fix…*) aide à le retrouver ou à le remplacer.

## 5. Scènes : les 10 boutons

Chaque bouton du « Rack d'effet » (*Effect rack*) garde un **son complet** : effets, ampli et captures, niveaux,
boost, capodastre, instrument, pédales propres au son. Le rappel : un clic, les touches **1 à 9 puis 0**, ou le
pédalier.

| Je veux… | Je fais |
|---|---|
| remplir un bouton vide | je le clique : l'effet en cours, un son de la banque, une simulation d'ampli, un fichier `.fx`, ou une **action** (accordeur, freeze…) |
| ranger autrement | je tire la poignée : les deux s'échangent (Maj = copie sur Mac ; l'iPad demande) |
| plus de 10 sons | les **banques** A à H, « + » pour aller jusqu'à Z. Clic droit ou appui long : renommer, dupliquer, charger une démo, vider |
| 10 sons de plus, même banque | **« Face B »**. Elle naît copie de la face normale ; ⚙ à côté lui donne une touche ou un bouton au pied |
| garder une retouche | le bouton pulse et montre une disquette orange : clique-la |
| revenir en arrière | le menu d'historique du bouton : « Original (dernier enregistré) » ou une des 10 dernières retouches |
| choisir ce qui se passe quand je réappuie | ⚙ → « En désactivant, passer sur » (*When deactivated, switch to*) : État d'avant (d'origine), MUTE, BYPASS ou Rien |

**Préparer un concert** : une banque par morceau ou par set, dans l'ordre où tu les joues. Puis calibre, passe les
sons un par un **en jouant**, et finis par les niveaux (section 7).

**Supprimer une action** posée sur un bouton : la corbeille. Le son qu'il y avait dessous revient.

## 6. Façonner le son

- **« Réglages détaillés »** (*Detailed settings*) : tout, par familles (Niveaux, Saturation, Ampli, Baffle & micros,
  Dynamique, Tonalité, Modulation, Temps & espace, Création, Routage). Le plus rapide : la recherche par usage (« wah,
  écho, sustain »).
- **La chaîne** : l'ordre des effets. Glisse un bloc ou utilise ▲▼ ; ⏻ le coupe ; « Réinitialiser » remet l'ordre.
- **« 2e ampli (parallèle / stéréo) »** (*2nd amp (parallel / stereo)*) : un autre ampli sur la voie B, dosé par
  « Mélange A ↔ B » et élargi par « Largeur stéréo ». Un clair et un saturé mélangés gardent l'attaque de l'un et la
  tenue de l'autre.
- **Amplis et baffles capturés** : « Ajouter (NAM, LSTM ou IR)… » (*Add (NAM, LSTM or IR)…*) charge tes fichiers
  (plusieurs à la fois, zip compris).
  - **« Niveau vers la capture »** (*Level into the capture*) décide si elle sonne clair ou saturé : le gain du son,
    lui, n'agit plus dessus.
  - Une capture qui contient **déjà son baffle** plus un baffle simulé = son sourd : coupe l'un des deux.
  - Au premier chargement, le niveau bouge quelques secondes : l'app étalonne la capture. C'est normal.
  - « Capture B (morph) » : fondu d'une capture à l'autre, au pied si tu veux.
  - « Capturer mon baffle (sweep) » : fabriquer l'empreinte de ton propre baffle au micro.
- **EQ de sortie** : 10 bandes, coupe-bas et coupe-haut, en bout de chaîne : la retouche finale, selon le style ou la
  salle.
- **« Modulateurs (LFO / séquenceur) »** (*Modulators (LFO / sequencer)*) : faire bouger un réglage tout seul (filtre,
  gain, delay, réverbe, hauteur…), par une onde, un séquenceur ou **ton jeu** (« Enveloppe (jeu) »), avec un mini, un
  maxi et une vitesse.
- **Une réverbe qui remplit** : « Swell (derrière le jeu) » ou « Nappe tenue (suit les accords) ».

## 7. Niveaux

Dans l'ordre, et pas autrement :
1. **Calibre** (section 1). Sans ça, tout le reste est faux.
2. **Un seul son** trop fort ou trop faible : « Niveau du FX », puis la disquette.
3. **Toute une banque** inégale : **« Égaliser les niveaux »** (*Even out levels* ; guitare & basse) compare chaque
   effet à son modèle d'usine ; décoche ceux que tu veux garder tels quels. L'opération s'annule.
4. **Mes distos passent derrière mes clairs** : **« Renfort des saturés »** (*Saturated boost*), onglet « Niveaux ».
   Une disto reçoit tout, un crunch une partie, un clair rien. Essaie +3 dB **en jouant avec le groupe**, pas seul au
   casque. Rien n'est écrit dans tes effets.
5. **Le volume général** : le « Volume » du rack ou la table, jamais le gain d'entrée, qui changerait la saturation.

## 8. Pédales d'expression

### Brancher et reconnaître

Deux pédales au plus. Sur le pédalier Chevron, la première envoie le CC 11, la seconde le CC 4 : rien à régler. Pour
une autre : clique **« Pédale »** (*Pedal*) dans la barre, puis le numéro de CC affiché, et bouge-la. Deux pédales sur
le même CC font la même chose ; l'app prévient.

**« Calibrer… »** (*Calibrate…*) — une fois pour toutes : talon, milieu, pointe. Si la pédale marche à l'envers ou ne
couvre qu'un bout de course, sa polarité est autre (fréquent chez Yamaha et certains Korg) : mets son sélecteur sur la
position Roland, ou prends un câble adaptateur. « Inverser le sens » n'arrange pas ce cas-là.

### Choisir ce qu'elle fait

1. « Pédale » (*Pedal*) dans la barre ouvre la fenêtre. Coche **« Active pédale expression 1 »** (*Enable expression
   pedal 1* ; ou 2) : sans la coche, les réglages restent gris et **la pédale ne fait rien**.
2. **« Mode facile »** (*Easy mode*) : neuf cartes, « Volume », « Wah », « Pitch au pied +1 octave » (*Pitch pedal +1
   octave*), « Vibrato », « Dive bomb », « Gamme blues (4 notes) » (*Blues scale*), « Freeze », « Slicer », « Gamme
   penta mineure (4 notes) » (*Minor pentatonic*).
3. **« Mode expert »** (*Expert mode*) : « La pédale fait » (*The pedal does*) donne tous les types, plus **87
   réglages prêts à jouer** avec recherche. ▶ les essaie au pied ; la disquette garde les tiens.

| Famille | Ce que la pédale peut faire | À savoir |
|---|---|---|
| Classiques | volume de sortie, volume guitare virtuel, wah, barre de vibrato, vibrato, pitch au pied, gammes et notes, auto solo | le **volume guitare** nettoie la saturation, le **volume de sortie** non |
| Son et saturation | gain de l'ampli, tonalité, filtre | le filtre doit être dans le son |
| Guitare → instrument | accords, arpège, octave, volume de l'instrument | l'instrument doit être allumé |
| DJ et tempo | filtre DJ, passe-haut, coupe des basses, hachure, filtre auto, écho de sortie | marche sur n'importe quel son |
| Modulation | profondeur, vitesse, slicer, chorus et flanger au tempo | profondeur et vitesse demandent une modulation dans le son ; les trois autres se montent seuls |
| Delay, réverbe | mix, répétitions, temps, mix de la réverbe, freeze au pied | le delay doit être dans le son |
| Avancé | gain d'entrée, niveau vers la capture, morph A ↔ B, mix de l'harmoniseur | l'harmoniseur doit être dans le son ; le morph demande une capture B |

### Les grands classiques

- **Wah** : « La pédale joue » (*The pedal plays*) « Wah du preset » (*Preset's wah*), celle réglée dans le son, ou
  « Wah globale » (*Global wah*), **celle de la pédale**, qui marche même si le son n'a pas de wah. Rien à voir
  avec la portée « Global » : une pédale en « Ce son seulement » peut la jouer. Sept types, dont
  classique, funk, voyelles et wah basse. Tant que ton pied la tient, la fréquence et le balayage réglés dans le son
  ne font rien.
- **Pitch au pied** : l'intervalle du son, ou ta course en demi-tons (de −24 à +24).
- **« Gammes et notes »** (*Scales & notes*) : la note que tu tiens est la **tonique**, et le pied monte dans la gamme
  choisie, note par note. Retire une note d'un clic ; choisis le parcours, avec ou sans glissé. Tiens **une seule
  note**, pas un accord.
- **Spéciaux** : désaccord, grains, octave analogique, anneau, grain vocodeur…
- **Barre de vibrato** : plongée, tirée ou flottante. En **flottante, le repos est au milieu de la course** : si tu es
  faux au repos, ta pédale est au talon.

### Régler la réponse

« Mini » et « Maxi » bornent l'effet. **Zones mortes** au talon et à la pointe : pour une pédale qui n'arrive jamais
tout à fait à zéro. **« Courbe »** (*Curve*) : Linéaire, Progressive, Rapide, En S. **« Inertie »** (*Inertia*)
adoucit les à-coups. Le graphique suit ton pied ; « Neutre » remet tout à plat.

### Sur quoi elle agit

Rubrique « Entrées et sons impactés par la pédale » (*Inputs and sounds affected by the pedal*) :
- **rien de coché = automatique** : elle agit sur ce qui est à l'écran, rack ou soundboard ;
- **coché = toujours sur ces entrées**, quel que soit l'écran. La bonne façon de mettre la wah sur la guitare avec la
  pédale 1 et de régler la voix avec la pédale 2 ;
- les lignes du soundboard (boucles, rythme, métronome…) ne reçoivent que le **volume** ; un pad de son ou de boucle
  coché seul peut aussi suivre le pied en hauteur ou en vitesse ;
- la nappe cochée **seule** : le pied façonne la nappe sans toucher à ton jeu.

Quand rien ne bouge, un message dans cette fenêtre dit pourquoi.

### Une pédale pour un seul son, pas à pas

Exemple : la wah sur ton son funk, et rien de changé sur les autres. **Choisis la portée avant l'effet.**

1. Appelle le son comme tu le joueras : par son bouton du rack s'il y est, sinon dans « Sons signature ».
2. Ouvre « Pédale » et choisis **« Ce son seulement »** (*This sound only*). L'appui long sur « Pédale »
   fait pareil : le bouton passe à l'orange.
3. **Ensuite seulement**, coche « Active pédale expression 1 » (*Enable expression pedal 1*) et, en « Mode facile »,
   prends la carte « Wah ».
4. Vérifie : change de son, la pédale refait ce qu'elle faisait avant ; reviens, la wah est là.

**Rien à enregistrer** (Mac, iPad, PC) : c'est retenu tout de suite, coche comprise, même sur un son d'usine.

**La wah reste sur tous les sons ?** Tu l'avais réglée en « Global » avant de changer la portée. Appelle un son resté
en « Global » (bleu) et remets-y la pédale sur autre chose ; tu peux aussi la décocher. Le son funk
garde sa wah.

### Changer d'effet de pédale en concert

Au soundboard :
- un pad **« Cycle de pédale d'expression »** (*Expression pedal cycle*) passe d'un réglage au suivant (après le
  dernier, le premier) ;
- un pad **« Réglage de pédale d'expression »** (*Expression pedal setting*) en pose un seul ;
- un pad **« Pédale d'expression on / off »** (*Expression pedal on / off*) la coupe et la remet.

Un pad d'effet peut aussi porter **ses** pédales (« Propre à ce pad », *Own to this pad*) : tant qu'il est engagé, la
carte du rack est grisée et un bouton ouvre les réglages du pad.

**« Configurations de pédale »** (*Pedal setups*) garde tout d'un coup (type, réponse, entrées cochées) : une par
groupe ou par salle.

## 9. Pédalier

Avec le Chevron (12 boutons), rien à régler : quand le rack est à l'écran, **1 à 10 appellent les boutons du rack**,
et **A / Z** jouent l'action que tu leur donnes. Avec un autre pédalier MIDI : ⚙ d'un bouton → « Learn MIDI… » (*MIDI learn…*), puis appuie au pied. Modes du Chevron (DAW, clavier) : section « Pédalier MIDI » de
[modules.md](modules.md).

**⚙ d'un bouton** règle le déclencheur, le geste qui l'allume et celui qui l'éteint (appui simple, double clic, appui
long), la couleur de la LED allumée ou éteinte, l'icône et l'action.

**Les actions** :

| Rubrique | Actions |
|---|---|
| Écouter & comparer | MUTE → BYPASS → FX, MUTE ⇄ FX, BYPASS ⇄ FX, boost solo |
| Sons & banques | banque ou effet suivant / précédent, face B, FX au hasard, tenter un réglage |
| Effets de jeu | freeze, tape stop (bascule ou tant qu'appuyé), auto solo |
| Interrupteurs d'effet | reverb, delay, modulation, compresseur, électro, EQ, gate, voix, anti-souffle, capodastre, pédale 1, 2 ou les deux |
| Tempo & rythme | tap tempo, métronome, accompagnement |
| Écrans & panneaux | accordeur, soundboard, paroles, accompagnement |
| Enregistrement | REC : démarrer / arrêter une prise |

**Un départ qui marche** : 1-5 tes sons du morceau, 6-10 la suite ; A = boost, Z = accordeur ou « MUTE ⇄ FX » ; « Face
B » pour le rappel.

**Lire les LED** : allumée = son en service, dans sa couleur ; éteinte = au repos. Jaune clignotant = l'app te propose
quelque chose : sur un bouton vide, **réappuie pour y mettre le son en cours**.

**Ranger un son sans la souris** : appuie sur un bouton vide, puis encore une fois pour valider. Sur un bouton
retouché, l'**appui long** enregistre la retouche.

Gestes trop nerveux ou trop lents : Réglages → Pédalier (intervalle du double clic, durée de l'appui long, luminosité
des LED, zone de test).

## 10. Nappe et auto solo

**Freeze (nappe tenue)** : joue un accord, **laisse-le sonner**, appuie. L'app capte environ deux dixièmes de seconde
et les tient sous ton jeu ; appuie encore pour relâcher. Un **appui long** ne tient que le temps de l'appui. Existe en
bouton du rack, en cible de pédale (dose le niveau) et en pad du soundboard (guitare ou voix).

- « La nappe suit les pédales d'expression » (*The pad follows the expression pedals*) : ta wah ou ton pitch la font
  varier avec ton jeu. Effet au **prochain** gel.
- « Gelé au rappel de la scène » : le son démarre avec sa nappe.
- Au soundboard, quand tu coupes tous tes pads d'effet, la nappe reste et **la guitare jouée se tait** (version
  récente).

**Auto solo** : tiens une note, l'app improvise à partir d'elle, **au tempo** du rack ou du soundboard. Choisis :
- un type : simpliste, mélodique, solo pro, guitar hero, blues, rock, hard rock, metal, punk, riffs, mini arpèges… ;
- une gamme (le style en propose une), l'énergie, les bends, le vibrato, l'octave, le shuffle ;
- ce que fait l'appui long : passer au niveau suivant (1 → 2 → 3), ou jouer le solo le temps de l'appui.

Le solo sonne faux ? La note tenue est la tonique : tiens celle du **ton du morceau**. La pédale « Auto solo » dose un
solo déjà lancé, elle ne le démarre pas.

## 11. Guitare → instrument (*Guitar → instrument*)

Deux familles à ne pas confondre :

| | **Guitare → instrument** | **Synthé poly (son direct)** |
|---|---|---|
| Principe | ta note est reconnue, puis rejouée par un instrument | ton son lui-même est transformé |
| Accords | non : **une note à la fois** (l'app peut ajouter l'accord) | oui |
| Retard | un peu, surtout dans le grave (20 à 40 ms) | aucun |
| Sons | 22 instruments : piano, orgue, cordes, cuivres, saxo, flûte, basse, batterie… | couleurs de synthé, pas de vrais instruments |

**Démarrer** : onglet « Synthés & plug-ins », allume « Jouer la note synthétisée » (*Play the synthesized note*),
choisis l'instrument puis sa « Variante ». Ou prends un son tout fait dans la rubrique « Guitare → instrument » de la
banque.

- **Remplacer la guitare** : « Synthé seul (couper la guitare) » (*Synth only*). Sinon les deux se mélangent.
- **Un accord par note** : 20 types d'accords. **Un arpège** : l'arpégiateur, calé sur le soundboard ; « Maintien » le
  laisse tourner jusqu'à la note suivante.
- **Un instrument par corde** (basse sur les graves, piano sur les aiguës) : le mode « Sur mesure », après « Calibrer
  mes cordes » (*Calibrate my strings*). Chaque corde garde, ou non, le son de la guitare.
- **Jouer de la batterie** : instrument batterie ; chaque corde et chaque zone du manche déclenche un élément.
- **Ça déclenche mal** : joue net, une note à la fois, du La à vide (110 Hz) vers l'aigu ; ajuste la sensibilité.

**Voix → instrument** : chante « ou », « o » ou bouche fermée, sans paroles ; « ta-ta » pour répéter une note. Tu
chantes à peu près juste ? La gamme ramène tes notes dans le ton.

**Ton propre instrument** : « Jouer un instrument en plugin » (*Play a plugin instrument*) remplace la banque par un
**Audio Unit** (Mac, iPad) ou un **VST3** (PC) déjà installé. Un plugin par rack ; chaque son retient s'il s'en sert.
Son volume et son preset se règlent **dans sa fenêtre**. S'il manque, l'instrument de la banque joue à sa place.
Fonction récente : essaie ton plugin en répétition avant de compter dessus en concert.

N'existe ni dans le rack synthé ni dans le rack batterie.

## 12. Dans un DAW

Tes sons s'ouvrent aussi dans un logiciel de musique : **Audio Unit « SoundSetGo FX »** sur Mac et iPad, **CLAP** et
**VST3** sur PC (installation et DAW compatibles : [getting-started.md](getting-started.md)). Sur Mac et iPad, ouvre
SoundSetGo une fois pour que le plug-in trouve ta banque, puis « Recharger » (*Reload*). Enregistre de préférence la
guitare **nue** dans le DAW, et mets le plug-in sur la piste : tu pourras changer de son après coup.

À l'inverse, l'onglet « Synthés & plug-ins » peut ajouter **un effet d'un autre éditeur** dans ton rack, après
l'ampli : Audio Unit sur Mac et iPad, VST3 sur PC.

## 13. Questions fréquentes

**Aucun son.** MUTE est allumé (touche F pour repasser en FX) ; ou l'entrée n'est pas la bonne ; ou le rack est
« Piloté par le pad ». La suite dans [troubleshooting.md](troubleshooting.md).

**Le niveau change d'un son à l'autre.** Recalibre d'abord, puis section 7. Un clair suit ton attaque, une disto non :
l'écart dépend de la force de ton jeu, d'où « Renfort des saturés ».

**Le niveau bouge tout seul quelques secondes.** L'app étalonne une capture d'ampli au premier chargement. Passe tous
tes sons à capture une fois **avant** le concert.

**Un bouton du rack a perdu ma retouche.** Elle n'était pas enregistrée (disquette). Cherche-la dans l'historique du
bouton.

**Le son est sourd dans mon ampli.** Deux baffles l'un sur l'autre : pour la sortie qui va dans un vrai ampli, coupe
le baffle simulé ([audio-setup.md](audio-setup.md)).

**Ma pédale ne fait rien.** Dans l'ordre :
1. Le graphique de sa fenêtre (mode expert) suit-il ton pied ? Sinon, elle n'est pas reçue : câble, CC, branchement.
2. « Active pédale expression 1 » (ou 2) est-elle cochée **pour ce son** ? En « Ce son seulement », chaque son a son
   réglage.
3. L'effet visé est-il **dans le son** (delay, modulation, filtre, harmoniseur) ? Guitare → instrument allumé ?
4. Les entrées cochées sont-elles les bonnes ? Dans le doute, décoche tout : c'est l'automatique.
5. Un pad du soundboard la tient-il ? La carte est alors grisée.
6. Le message affiché dans la fenêtre donne souvent la réponse.

**Ma pédale bouge toute seule.** Mauvais contact : jack mal enfoncé, câble, ou pédale mal supportée. Essaie un autre
câble **stéréo**, puis « Calibrer… ».

**La note saute ou accroche avec le pitch au pied.** Joue **une note à la fois** et étouffe les autres cordes : un
accord trompe le suivi. Calibre : une entrée trop faible rate les attaques douces. Dans « Gammes et notes », passer
d'une note à l'autre par paliers est voulu ; choisis « Glissé » pour lier.

**La nappe chevrote.** Elle a été prise pendant un bend, un vibrato ou l'attaque. Laisse la note **se poser**, puis
gèle. Un chorus ou un trémolo continue d'agir sur la nappe : coupe la modulation pour la calmer. Les versions récentes
attendent d'elles-mêmes que la hauteur soit stable.

**L'instrument joue une octave à côté ou des notes en trop.** Cordes qui sonnent par sympathie : étouffe-les, baisse
la « Sensibilité » (*Sensitivity*) ou monte « Attaque minimum » (*Minimum attack*), refais « Calibrer mes cordes » si
tu es en « Sur mesure ».

**Le capodastre me semble en retard.** Transposer prend quelques millisecondes, qui s'ajoutent au tampon de la carte
son : réduis celui-ci d'abord ([audio-setup.md](audio-setup.md)).

**Ça souffle beaucoup sur les distos.** C'est le gain. Calibre, éloigne la guitare de l'écran et des alimentations,
puis « Régler sur ce silence » dans l'anti-souffle.

**Les boutons du pédalier déclenchent le soundboard.** Ils suivent l'écran : ouvre le rack pour qu'ils appellent tes
sons.
