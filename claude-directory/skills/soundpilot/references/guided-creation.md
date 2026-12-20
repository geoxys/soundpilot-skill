# Créer pas à pas (entretien guidé)

L'utilisateur veut être guidé : tu poses les questions, il répond, tu fabriques le son ou le soundboard à la fin. Sers-t'en quand il
demande un « pas à pas », un « mode guidé », ou quand sa demande est vague (« fais-moi un soundboard », « il me faut un bon son »).

**Sommaire** — §1 Mener l'entretien · §2 Un son · §3 Un soundboard · §4 De la réponse au pad · §5 La structure du morceau

## 1. Mener l'entretien

- **Une question à la fois**, courte, dans sa langue, avec 2 à 5 choix numérotés et toujours « choisis pour moi ». Une réponse libre vaut mieux
  que les choix : prends-la.
- **Regarde avant de demander** : avec les outils de l'app, `get_status`, `get_audio_setup` et `get_soundboard` disent déjà l'interface, les entrées
  déclarées, le son en cours, le tempo. Ne redemande pas ce que tu sais, confirme-le en une phrase.
- **Saute** une question qui n'a plus de sens (pas de micro : pas de voix ; pas de pédale : pas de wah) ou à laquelle il a déjà répondu. Il peut dire
  « retour », « passe » ou « fabrique maintenant » à tout moment.
- **Donne un avis** quand il hésite : une recommandation et sa raison en une ligne.
- **Termine par un récapitulatif** de 5 à 15 lignes, demande « je fabrique ? », puis `propose_file`. Sans cet outil, livre le fichier.
- Après l'import, demande ce qu'il entend et propose **une** retouche à la fois. Tu n'entends rien : c'est son oreille qui décide.

## 2. Un son

| # | Question | Choix à proposer | Ce que ça règle |
|---|---|---|---|
| 1 | Pour quel instrument ? | guitare, basse, voix, clavier / synthé, batterie | le rack (`search_sounds`, `rack`) |
| 2 | Un modèle en tête ? | un artiste, un morceau, un style ; « non » | les mots de `search_sounds` |
| 3 | Propre ou saturé ? | clair, léger grain (crunch), saturé, très saturé | le son de départ, puis `drive` |
| 4 | Quelle couleur ? | chaud et rond, équilibré, brillant et mordant | timbre de l'ampli, égaliseur |
| 5 | Quel espace ? | sec, petite pièce, grande salle, immense | réverbe |
| 6 | Un écho ? | non, court (slap), au tempo, long et planant | delay |
| 7 | Du mouvement ? | non, chorus, phaser / flanger, trémolo | modulation |
| 8 | Quelque chose de spécial ? | non, harmonie, octave, wah automatique, tranche au tempo | choisir une base qui l'a déjà |
| 9 | Où l'entendras-tu ? | casque / enceintes, sono, devant un vrai ampli | avec ou sans baffle simulé |

Voix : remplace 3 et 4 par « naturelle, chaude, radio, saturée, robot » et « plus de présence, moins de sifflantes ? ».

Ce qui n'est **pas** dans un son et se met sur un pad ou dans le rack : la **pédale d'expression**, le **boost**, le **Doublage** (seconde guitare), le
Freeze. S'il en parle, dis-le et propose de finir par un soundboard (§ 3).

**Finir** : cherche 2 ou 3 sons d'usine proches, cite-les. Si l'un suffit, dis-le : pas besoin de fichier. Sinon pars du plus proche avec `"base"`,
n'écris que l'écart ([fx-presets.md](fx-presets.md) § 2), nomme-le avec des mots à lui, et propose-le.

## 3. Un soundboard

Pose-les dans cet ordre ; les réponses donnent les pads (§ 4).

1. **Pour quoi faire ?** Un morceau précis du début à la fin · improviser et empiler des boucles · un concert (plusieurs sons sous le pied) · théâtre, animation, jeu.
2. **Qui joue, avec quoi ?** Guitare, basse, voix, clavier, batterie ; et qui appuie : pédalier, clavier de l'ordinateur, doigt.
3. **Le tempo et la mesure ?** Un chiffre, « comme tel morceau », ou à taper sur le moment. 4/4, 3/4, 6/8…
4. **Besoin d'un rythme ?** Non · un simple clic · une batterie (quel style ?) · **plusieurs** rythmes. Faut-il des breaks, une fin ? Le tempo **change-t-il** pendant
   le morceau ?
5. **Quels effets ?** Pour chaque instrument branché : un seul son, ou clair + crunch + solo… Pour la voix : naturelle, écho, harmonies.
6. **Des boucles en direct (looper) ?** Sur la guitare, la basse, la voix, le clavier ; combien ; de quelle longueur.
7. **Des sons tout prêts (samples) ?** Ambiance, jingle, applaudissements, ses propres fichiers.
8. **Une pédale d'expression ?** Si oui, quoi dessus : volume, wah, hauteur (whammy), écho qui enfle, ouverture d'un filtre… ; une ou deux pédales.
9. **Doubler la guitare ?** Le Doublage fait jouer une seconde guitare avec lui. Et un **boost** pour le solo ?
10. **D'autres pads utiles ?** Propose ceux qui vont avec ses réponses, pas toute la liste : accordeur · Face B (12 pads de plus) · tap tempo · annuler la
    dernière boucle · enregistrer la prestation · Freeze (tenir une nappe) · auto solo · break / pause / fin du rythme · MUTE · effet au hasard ·
    Guitare → instrument · FX sur les boucles · instantanés · paroles · morceau suivant · volume des boucles au pied.
11. **Un programme ?** « Veux-tu que les sons, le rythme et les boucles changent tout seuls pendant que tu joues ? » Si oui, demande la **structure** : « donne-moi les
    parties dans l'ordre, leur nombre de mesures, et ce qui change à chacune », avec un exemple : « intro 2 mesures ; couplet 4 mesures, guitare claire et voix ;
    refrain 2 mesures, disto, wah et boost ». Redis-la en tableau avant de fabriquer (§ 5).

**Récapitulatif** : un tableau des pads (numéro, nom, ce qu'il fait), puis la structure s'il y en a une. Demande s'il change quelque chose.

**Finir** : `get_file_format` (`kind` = `soundboard`) pour la forme exacte et les listes, puis `propose_file`. Transmets ce qui reste à choisir dans l'app
(`to_do_after_import`) et comment démarrer.

## 4. De la réponse au pad

| Il dit | Pad ou clé |
|---|---|
| un clic, une batterie | `metronome` · `rhythm` avec `groove`, et `"settings": {"tempoLaunch": "cycle", "tempoStop": "cycle"}` à côté de boucles |
| plusieurs rythmes | `rhythmCycle` avec `cycle` (un pad, jusqu'à 10 rythmes), ou un pad `rhythm` par partie |
| le tempo change | `rhythmCycle` avec `tempos`, un `rhythm` avec `bpm`, ou un pad `setTempo` avec `bpm` |
| break, pause, fin au pied | `rhythmControl` |
| un son de guitare ou de basse ; plusieurs | `fxPick` avec `preset` ; `fxCycle` avec `cycle`, ou un `fxPick` par son |
| effet de voix ; de clavier | `voicePick`, `voiceCycle` ; `synthPick` |
| boucles | `loopGuitar`, `loopVoice`, ou `looper` avec `lane` (`both`, `synth`, `drums`, `midi`) ; `undoLoop` à côté |
| un sample ; une ambiance qui tourne | `sample` ; `loop` avec `"instant": true`. `library` = un son de l'app, sinon un fichier à lui, à poser après l'import |
| pédale d'expression | `pedalPreset` ou `pedalCycle` avec `preset` / `cycle` (`cryBaby`, `volumeSwell`, `whammyOctUp`, `delaySwell`…), ou `pedal` dans le programme |
| Doublage ; boost | `doubleGuitar` ; `boost`. Dans un programme : `"doubling": true`, `"boost": true` |
| accordeur, Face B, tap tempo, enregistrer | `tuner` en A, `faceB` en Z, `tapTempo`, `record` |
| tenir une nappe ; solo tout seul | `freeze` ; `autoSolo` |
| tout lancer, tout couper | `stopAll` en 1, toujours |

Garde **1** = Tout arrêter, **A** = Accordeur, **Z** = Face B. Mets sur la même face les
pads qui servent ensemble. Une guitare ou une voix **branchée** a toujours au moins un pad de son, sinon on ne l'entend pas et ses boucles sont vides.

## 5. La structure du morceau

Elle s'écrit dans `program`. Chaque partie dit **tout** ce qui joue ; ce qui n'y est plus s'arrête. « Intro 2 mesures, couplet 4 mesures son clair et voix, refrain
2 mesures avec disto, wah et boost » devient :

```json
"program": {"countIn": "bar", "sections": [
  {"name": "Intro", "bars": 2, "play": ["@4"]},
  {"name": "Couplet", "bars": 4, "play": ["@4", "@5", "@7"]},
  {"name": "Refrain", "bars": 2, "play": ["@4", "@6", "@7"], "pedal": "cryBaby", "boost": true, "ending": "end"}]}
```

avec ici `@4` = batterie, `@5` = son clair, `@6` = disto, `@7` = voix.

- Les pads cités doivent exister dans la **première banque** (face normale ou face B : `"@3b"`). Un morceau sans batterie marche aussi.
- **Un seul son de guitare à la fois** par partie ; la disto remplace le clair toute seule.
- **Guitare et voix ensemble** : déclare les deux entrées (guitare ET micro), sur Mac, iPad et PC. Sans elles, un seul pad de son reste allumé : la voix éteindrait la guitare.
  Là, laisse la voix hors de `play`, déclare les deux entrées et rends la voix audible dans « Mixage » (haut-parleur de sa ligne) ; elle garde un seul son.
- Une partie qui revient s'écrit **autant de fois** qu'elle est jouée. Les longueurs libres marchent (5 mesures, 2 mesures) : l'app choisit la longueur du pattern.
- Boucle du soir : `"record": ["@2"]` dans la partie où elle s'enregistre, puis `"@2"` dans le `play` des suivantes. Le son de la guitare (ou la voix) doit être dans
  le `play` de la partie enregistrée.
- Rythme plus fourni au refrain : `"version": "refrain"`. Break avant la partie suivante : `"ending": "fill"`. Fin du morceau : `"ending": "end"`.
- `boost`, `doubling` et `version` se coupent tout seuls à la partie d'après ; la **pédale** garde son réglage jusqu'au suivant : pour la rendre au volume,
  `"pedal": "volumeSwell"`.
- Après la dernière partie, le boost et le Doublage restent **comme elle les a laissés** : un appui sur leur pad les coupe, et le prochain lancement les remet
  en place. Préviens-le si le morceau finit avec le boost.
- Les noms des parties s'ajoutent tout seuls à la fin de `info`, avec leurs lignes.

Dis-lui comment ça se joue : **« Tout relancer » (pad 1)** compte 1, 2, 3, 4 et lance le morceau ; après la dernière partie, tout s'arrête. Un clic sur la capsule
**« PROGRAMME »** (*PROGRAM*) ouvre la fenêtre **« Programmation »** (*Programming*) : chaque ligne s'y corrige. Son
bouton **ON / OFF** l'éteint pour jouer à la main.

Exemple complet : `morceau-programme.json`, dans [examples.md](examples.md).
