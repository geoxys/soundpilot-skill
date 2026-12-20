# Exemples de fichiers SoundSetGo valides
Chaque bloc est le contenu exact du fichier nommé au-dessus.

## accomp-blues-12-mesures-la.spsong

```json
{
  "name": "Blues 12 mesures en La (shuffle)",
  "bpm": 96,
  "patternID": "shuffle",
  "kit": "acoustic",
  "soundFont": "GeneralUser-GS",
  "variant": "base",
  "swing": 0.12,
  "autoBreakBars": null,
  "loopProgram": true,
  "endProgramWithFill": false,
  "program": [
    { "patternID": "shuffle", "variant": "base", "bars": 8, "playBreakAtEnd": false, "bpm": 96 },
    { "patternID": "shuffle", "variant": "base", "bars": 4, "playBreakAtEnd": false, "bpm": 96 },
    { "patternID": "shuffle", "variant": "refrain", "bars": 8, "playBreakAtEnd": false, "bpm": 96 },
    { "patternID": "shuffle", "variant": "refrain", "bars": 4, "playBreakAtEnd": true, "bpm": 96 }
  ],
  "accompEnabled": true,
  "accompInstrument": "organ",
  "accompVariation": 0,
  "accompPhrasing": "chuckBerry",
  "accompProgression": {
    "loopBars": 24,
    "chords": [
      { "root": 9, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 4, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 4, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 4, "quality": "dom7" },
      { "root": 2, "quality": "dom7" },
      { "root": 9, "quality": "dom7" },
      { "root": 4, "quality": "dom7" }
    ]
  },
  "rhythmVolume": 0.9,
  "accompVolume": 0.75,
  "accompFX": {
    "modMode": 6,
    "modRate": 1.5,
    "modDepth": 0.35,
    "modMix": 0.4,
    "delayOn": false,
    "reverbType": 5,
    "reverbMix": 18
  },
  "launchHit": "crash",
  "introStyle": "toms"
}
```

## accomp-chanson-structure-groove-perso.spsong

```json
{
  "name": "Ma chanson en Sol — structure complète",
  "bpm": 100,
  "patternID": "perso_pop_2mes",
  "kit": "acoustic",
  "soundFont": "GeneralUser-GS",
  "variant": "base",
  "swing": 0.12,
  "loopProgram": false,
  "endProgramWithFill": true,
  "program": [
    { "patternID": "perso_pop_2mes", "variant": "light", "bars": 4, "playBreakAtEnd": false, "bpm": 100 },
    { "patternID": "perso_pop_2mes", "variant": "base", "bars": 8, "playBreakAtEnd": false, "bpm": 100 },
    { "patternID": "perso_pop_2mes", "variant": "refrain", "bars": 8, "playBreakAtEnd": true, "bpm": 100 },
    { "patternID": "perso_pop_2mes", "variant": "base", "bars": 8, "playBreakAtEnd": false, "bpm": 100 },
    { "patternID": "perso_pop_2mes", "variant": "refrain", "bars": 8, "playBreakAtEnd": true, "bpm": 100 },
    { "patternID": "perso_pop_2mes", "variant": "variante", "bars": 4, "playBreakAtEnd": true, "bpm": 100 },
    { "patternID": "perso_pop_2mes", "variant": "refrain", "bars": 8, "playBreakAtEnd": false, "bpm": 100 }
  ],
  "accompEnabled": true,
  "accompInstrument": "guitarSteel",
  "accompVariation": 0,
  "accompPhrasing": "picking",
  "accompProgression": {
    "loopBars": 48,
    "chords": [
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 0, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 0, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 4, "quality": "min" },
      { "root": 0, "quality": "maj" },
      { "root": 2, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 7, "quality": "maj" }
    ]
  },
  "rhythmVolume": 0.85,
  "accompVolume": 0.8,
  "accompFX": {
    "delayOn": true,
    "delayDiv": 6,
    "delayMs": 450,
    "delayFeedback": 20,
    "delayMix": 15,
    "reverbType": 0,
    "reverbMix": 20
  },
  "launchHit": "crash",
  "introStyle": "count"
}
```

## accomp-pop-I-V-vi-IV.spsong

```json
{
  "name": "Pop I-V-vi-IV en Do",
  "bpm": 104,
  "patternID": "pop_basic",
  "kit": "acoustic",
  "soundFont": "GeneralUser-GS",
  "variant": "base",
  "swing": 0.12,
  "autoBreakBars": 8,
  "loopProgram": true,
  "endProgramWithFill": false,
  "program": [],
  "accompEnabled": true,
  "accompInstrument": "piano",
  "accompVariation": 0,
  "accompPhrasing": "popOneThree",
  "accompProgression": {
    "loopBars": 4,
    "chords": [
      { "root": 0, "quality": "maj" },
      { "root": 7, "quality": "maj" },
      { "root": 9, "quality": "min" },
      { "root": 5, "quality": "maj" }
    ]
  },
  "rhythmVolume": 0.9,
  "accompVolume": 0.8,
  "accompFX": {
    "modMode": 0,
    "delayOn": false,
    "reverbType": 1,
    "reverbMix": 20
  },
  "launchHit": "crash",
  "introStyle": "count"
}
```

## animation-quiz.json

```json
{
  "comment": "Animation / quiz : des sons courts au clavier (touches 1-0) ou au pédalier. Les bips sont embarqués ; les pads « library » se garnissent dans l'app (Bibliothèque de sons). Fabriqué par scripts/make_sbpack.py.",
  "name": "Quiz du vendredi",
  "info": "Habillage sonore d'un quiz ou d'une animation : des sons courts au clavier (touches 1 à 9, 0 pour le silence) ou au pédalier. Les bips (pads 1 à 4) sont déjà dans le soundboard ; les autres sons se posent dans l'app (⚙ du pad › Bibliothèque de sons).\n\n— Jeu —\n1 · Bonne réponse (touche 1) — bip montant ; coupe les autres sons en cours.\n2 · Faux ! (2) — buzzer grave ; coupe les autres sons en cours.\n3 · Top départ (3) — trois bips.\n4 · Fin du temps (4) — un son qui descend.\n5 · Applaudissements (5), 6 · Roulement (6), 7 · Victoire (7), 8 · Trombone triste (8) — sons à poser depuis la bibliothèque.\n9 · Attente (tic-tac) (9) — tic-tac en boucle pendant que les joueurs réfléchissent ; re-appui pour l'arrêter.\n10 · Silence (0) — coupe net tous les sons ; il ne relance jamais rien.\nA · Voix d'annonce — effet « radio » sur le micro de l'animateur ; re-appui pour le couper.\nZ · Volume des sons — clic : plus fort ; appui long : moins fort.",
  "bpm": 120,
  "banks": [
    {
      "name": "Jeu",
      "pads": {
        "1":  {"type": "oneShot", "label": "Bonne réponse", "key": "1", "exclusive": true,
               "tone": {"wave": "sine", "freq": 1320, "endFreq": 1760, "seconds": 0.35, "volume": 0.7}},
        "2":  {"type": "oneShot", "label": "Faux !", "key": "2", "exclusive": true,
               "tone": {"wave": "square", "freq": 140, "seconds": 0.7, "volume": 0.6}},
        "3":  {"type": "oneShot", "label": "Top départ", "key": "3",
               "tone": {"wave": "sine", "freq": 880, "seconds": 0.12, "repeat": 3, "gap": 0.35, "volume": 0.7}},
        "4":  {"type": "oneShot", "label": "Fin du temps", "key": "4",
               "tone": {"wave": "triangle", "freq": 660, "endFreq": 220, "seconds": 1.2, "volume": 0.8}},
        "5":  {"type": "oneShot", "label": "Applaudissements", "key": "5", "library": "Intro groupe › Applaudissements"},
        "6":  {"type": "oneShot", "label": "Roulement", "key": "6", "library": "Intro groupe › Roulement + cymbale"},
        "7":  {"type": "oneShot", "label": "Victoire", "key": "7", "library": "Animation / Jeux › Jingle victoire"},
        "8":  {"type": "oneShot", "label": "Trombone triste", "key": "8", "library": "Animation / Jeux › Trombone triste"},
        "9":  {"type": "loop", "label": "Attente (tic-tac)", "key": "9", "library": "Animation / Jeux › Tic-tac compte à rebours", "instant": true},
        "10": {"type": "oneShot", "label": "Silence", "key": "0", "silence": true,
               "led": {"on": "red", "off": "red"}},
        "A":  {"type": "voicePick", "label": "Voix d'annonce", "preset": "voice-broadcast"},
        "Z":  {"type": "volLooper", "label": "Volume des sons"}
      }
    }
  ]
}
```

## exemple-ambient-shimmer.fx

```json
{
  "format": "soundpilot.fx",
  "formatVersion": 1,
  "generator": "skill-soundpilot/1.0",
  "author": "Exemple SoundSetGo",
  "effects": [
    {
      "id": "exemple.ambient-shimmer-pointe",
      "name": "Ambient — croche pointée + shimmer",
      "gear": "Type S • son clair, delay calé au tempo, réverbe céleste",
      "category": "ambient",
      "scope": "guitar",
      "notes": "Part de « Shimmer — nappe céleste » (poly-shimmer) : delay en croche pointée qui suit le tempo du rack (tap au pied), nappe un peu plus présente.",
      "tags": [
        "ambient",
        "shimmer",
        "delay"
      ],
      "base": "poly-shimmer",
      "params": {
        "delayDiv": 6
      },
      "adjust": {
        "reverbMix": 5,
        "delayMix": -3
      }
    }
  ]
}
```

## exemple-blues-crunch.fx

```json
{
  "format": "soundpilot.fx",
  "formatVersion": 1,
  "generator": "skill-soundpilot/1.0",
  "author": "Exemple SoundSetGo",
  "effects": [
    {
      "id": "exemple.blues-crunch-doux",
      "name": "Blues crunch — plus doux, plus d'espace",
      "gear": "Type S • Tweed cranké",
      "category": "jazzRock",
      "scope": "guitar",
      "notes": "Part de « Stevie Ray Vaughan — Texas Blues » (srv) : un peu moins saturé, aigus adoucis, plus de réverbe. Micro manche, volume guitare à 10 ; baisse-le vers 7 pour nettoyer.",
      "tags": [
        "blues",
        "crunch",
        "texas"
      ],
      "base": "srv",
      "params": {
        "reverbMix": 14
      },
      "adjust": {
        "drive": -0.1,
        "ampTreble": -1.5,
        "level": 0.5
      }
    }
  ]
}
```

## exemple-metal-moderne.fx

```json
{
  "format": "soundpilot.fx",
  "formatVersion": 1,
  "generator": "skill-soundpilot/1.0",
  "author": "Exemple SoundSetGo",
  "effects": [
    {
      "id": "exemple.metal-moderne-serre",
      "name": "Metal moderne — plus serré, médiums en avant",
      "gear": "Humbucker actif • high gain",
      "category": "metal",
      "scope": "guitar",
      "notes": "Pour le palm-mute et le djent. Part de « Meshuggah — Djent extrême » (meshuggah) : médiums remontés pour passer dans le mix, un peu moins de gain pour garder l'attaque.",
      "tags": [
        "metal",
        "djent",
        "high gain"
      ],
      "base": "meshuggah",
      "adjust": {
        "ampMid": 2,
        "drive": -0.05,
        "level": -0.5
      }
    }
  ]
}
```

## exemple-pack-multi.fx

```json
{
  "format": "soundpilot.fx",
  "formatVersion": 1,
  "generator": "skill-soundpilot/1.0",
  "author": "Exemple SoundSetGo",
  "pack": "Exemple — soirée funk & électro",
  "defaultCategory": "user",
  "effects": [
    {
      "id": "exemple.funk-chank-sec",
      "name": "Funk — chank sec compressé",
      "gear": "Type S micro intermédiaire • US Clean clair",
      "category": "funkSoul",
      "scope": "guitar",
      "notes": "Rythmique funk / disco. Part de « Nile Rodgers — Le Freak », un peu plus brillant, avec un peu plus de réverbe.",
      "base": "funk-nilerodgers",
      "params": {
        "reverbMix": 5
      },
      "adjust": {
        "ampTreble": 1,
        "level": -0.5
      }
    },
    {
      "id": "exemple.basse-slap-brillante",
      "name": "Basse — slap brillant",
      "gear": "Basse type J • Cali Solid 800",
      "category": "bass",
      "scope": "guitar",
      "notes": "Slap. Part de « Marcus Miller — Slap », attaque plus marquée et un peu plus de présence.",
      "base": "marcusmiller",
      "params": {
        "instr": {
          "trsOn": true,
          "trsAttack": 0.4
        }
      },
      "adjust": {
        "ampPresence": 1
      }
    },
    {
      "id": "exemple.voix-robot-vocodeur",
      "name": "Voix — Robot vocodeur, plus de voix nature",
      "gear": "Chant • vocodeur",
      "category": "voiceVocoder",
      "scope": "voice",
      "notes": "Part de « Voix — Robot (vocodeur) » (voice-vocorobot), avec un peu plus de réverbe et 1 dB de plus.",
      "base": "voice-vocorobot",
      "adjust": {
        "reverbMix": 4,
        "level": 1
      }
    },
    {
      "id": "exemple.synthwave-lead-neon",
      "name": "Synthwave — lead néon, écho plus long",
      "gear": "Synthé / clavier",
      "category": "electro",
      "scope": "synth",
      "notes": "Pour un clavier ou un synthé branché en ligne. Part de « Synthwave — Lead » (synthwave-lead), écho un peu plus présent.",
      "base": "synthwave-lead",
      "adjust": {
        "delayMix": 4,
        "reverbMix": 3
      }
    }
  ]
}
```

## exemple-voix-podcast.fx

```json
{
  "format": "soundpilot.fx",
  "formatVersion": 1,
  "generator": "skill-soundpilot/1.0",
  "author": "Exemple SoundSetGo",
  "effects": [
    {
      "id": "exemple.voix-podcast-proche",
      "name": "Voix — Podcast, micro très proche",
      "gear": "Micro dynamique • broadcast",
      "category": "voice",
      "scope": "voice",
      "notes": "Part de « Voix — Radio / Podcast » (voice-broadcast), pour une voix collée au micro : un peu moins de compression, 1 dB plus bas. Pas d'écho ni de réverbe.",
      "tags": [
        "voix",
        "podcast",
        "parole"
      ],
      "base": "voice-broadcast",
      "adjust": {
        "comp": -0.1,
        "level": -1
      }
    }
  ]
}
```

## grille-balade-en-sol.cho

```
{title: Balade en Sol}
{artist: SoundSetGo (exemple)}
{key: G}
{tempo: 84}

{comment: Couplet}
[G]Sur la route du [D]soir, le ciel [Em]se met à [C]chanter
[G]J'ai rangé mes [D]doutes au fond [C]du vieil é[D]tui

{start_of_chorus}
[C]Et je joue, [G]je joue en[D]core
[Em]Jusqu'à l'au[C]be, sur le [G]même ac[D]cord
{end_of_chorus}
```

## looper-solo.json

```json
{
  "comment": "Live looping solo (guitare + voix) : face normale = sons de base, boucles, clic et batterie ; face B = compléments. Fabriqué par scripts/make_sbpack.py.",
  "name": "Looper solo",
  "info": "Live looping en solo, guitare + voix, à 96 BPM, sur un pattern de 4 mesures. La face normale construit le morceau ; la Face B (pad Z) ajoute des couleurs, sans couper les boucles qui tournent.\n\nPour démarrer :\n1) Appuie sur 5 (son de guitare) et sur 6 (voix). Sans eux, on ne t'entend pas et la boucle peut être vide.\n2) Appuie sur 7 (Clic : il s'affiche PRÊT), puis sur 2 (Boucle 1 : REC EN ATTENTE).\n3) Appuie sur 1. Après un décompte « 1, 2, 3, 4 », joue 4 mesures : la boucle tourne ensuite toute seule.\n\n— Face normale —\n1 · Départ / Arrêt — rien ne joue : décompte, puis lance le pattern et les pads prêts ; quelque chose joue : arrête tout et s'en souvient. Tes sons 5 et 6 restent allumés. Jaune à l'arrêt : aucune entrée n'est allumée, appuie sur 5 ou 6.\n2 · Boucle 1 (maîtresse) — enregistre 4 mesures de guitare puis les rejoue ; elle donne leur longueur aux autres. Un appui l'arrête ou la relance.\n3 · Boucle 2 — une autre partie de guitare : un appui, et la prise part au pattern suivant.\n4 · Chœurs — boucle de voix (micro), pareil.\nSur ces trois pads : double appui = ajouter une couche par-dessus ; appui long = vider.\n5 · Sons guitare — un appui : son clair ; puis crunch, puis solo, et retour au clair. Double appui : le précédent ; appui long : couper.\n6 · Voix chaude — un appui allume le micro avec son effet, un autre le coupe.\n7 · Clic — baguettes, pour ton casque seulement (voir plus bas).\n8 · Batterie — rythme pop ; part et s'arrête au pattern, avec une intro.\n9 · Annuler — défait la dernière prise ou couche ; appui long : refaire.\n10 · Enregistrer — 1er appui : enregistre tout ce qui joue ; 2e appui : arrêt, la fenêtre s'ouvre pour garder la prise.\nA · Accordeur — s'ouvre par-dessus ; ta guitare est coupée, les boucles continuent.\nZ · Face B — passe d'une face à l'autre.\n\n— Face B (couleurs) —\n2 · Delay + réverb — les ajoute au son de guitare en cours, sans en changer.\n3 · Boost solo — plus fort pour le solo ; un autre appui le coupe.\n4 · Break / pause / fin — sur la batterie : appui court = break, double = pause, long = fin.\n5 · Guitare nue — sans effet, pour comparer.\n6 · Harmonie — la voix avec une tierce au-dessus.\n7 · Tap tempo — tape 4 fois au tempo voulu, avant la première boucle.\n8 · Au hasard — un son de guitare tiré au hasard à chaque appui.\n1, 9, 10, A et Z — comme sur la face normale.\n\nÀ régler une fois : déclare la guitare ET le micro dans « Entrées & Sorties » (sans eux, allumer la voix éteint la guitare, et l'inverse). Règle aussi le retour casque pour le clic (bouton « Monitor » en haut du soundboard) ; sans lui, le clic sort avec les autres sons.",
  "bpm": 96,
  "signature": "4/4",
  "cycleBars": 4,
  "looperMode": "sync",
  "primaryLoopPad": "A:2",
  "banks": [
    {
      "name": "Live",
      "pads": {
        "1": {"type": "stopAll", "label": "Départ / Arrêt", "settings": {"countInStart": true}},
        "2": {"type": "loopGuitar", "label": "Boucle 1 (maîtresse)", "gestures": {"double": "overdub"}},
        "3": {"type": "loopGuitar", "label": "Boucle 2", "gestures": {"double": "overdub"}},
        "4": {"type": "loopVoice", "label": "Chœurs", "gestures": {"double": "overdub"}},
        "5": {"type": "fxCycle", "label": "Sons guitare", "cycle": ["clapton-clean", "acdc", "gnr-sweetchild"]},
        "6": {"type": "voicePick", "label": "Voix chaude", "preset": "voice-warm"},
        "7": {"type": "metronome", "label": "Clic", "click": "sticks", "settings": {"outputBus": "monitor"}},
        "8": {"type": "rhythm", "label": "Batterie", "groove": "pop_basic", "kit": "gs", "settings": {"tempoLaunch": "cycle", "tempoStop": "cycle", "tempoIntro": true}},
        "9": {"type": "undoLoop", "label": "Annuler"},
        "10": {"type": "record", "label": "Enregistrer"},
        "A": {"type": "tuner", "label": "Accordeur"},
        "Z": {"type": "faceB", "label": "Face B"}
      },
      "faceB": {
        "2": {"type": "fxBonus", "label": "Delay + réverb", "bonus": ["delay", "reverb"]},
        "3": {"type": "boost", "label": "Boost solo"},
        "4": {"type": "rhythmControl", "label": "Break / pause / fin"},
        "5": {"type": "fxBypass", "label": "Guitare nue"},
        "6": {"type": "voicePick", "label": "Harmonie", "preset": "voice-harm-third-up"},
        "7": {"type": "tapTempo", "label": "Tap tempo"},
        "8": {"type": "fxRandom", "label": "Au hasard"}
      }
    }
  ]
}
```

## morceau-programme.json

```json
{
  "comment": "Un morceau joué de bout en bout par le Programme : la structure (intro, couplet, refrain…) est dans \"program\". Fabriqué par scripts/make_sbpack.py.",
  "name": "Mon morceau",
  "info": "Un morceau guitare + voix à 96 BPM, joué de bout en bout : « Tout relancer » (pad 1) compte 1, 2, 3, 4, puis la batterie, les sons de guitare, la voix et la boucle s'allument et changent tout seuls. Il reste à jouer, à chanter et à bouger la pédale au refrain.\n\nPour démarrer : déclare la guitare ET le micro dans « Entrées & Sorties » (sans eux, la voix éteindrait la guitare), accorde-toi (A), puis appuie sur 1. Un autre appui arrête tout.\n\n— Les pads —\n1 · Départ / Arrêt — lance le morceau, ou l'arrête.\n2 · Boucle couplet — enregistrée pendant le 1er couplet, rejouée au refrain et au 2e couplet.\n3 · Doublage — une seconde guitare joue avec toi.\n4 · Batterie — rythme pop, avec une fin au dernier refrain.\n5 · Clair — couplets.\n6 · Disto — refrains.\n7 · Voix — la voix et son effet.\n8 · Boost — plus fort pour le solo.\n9 · Annuler — défait la dernière prise.\n10 · Enregistrer — enregistre tout ce qui joue.\nA · Accordeur.\nZ · Tap tempo — pour un autre tempo, avant de partir.\n\nPour jouer sans le programme : capsule « PROGRAMME », interrupteur sur OFF ; chaque pad marche alors à la main.\n\nLes lignes de la fenêtre « Programmation » :",
  "bpm": 96,
  "signature": "4/4",
  "banks": [
    {
      "name": "Morceau",
      "pads": {
        "1": {"type": "stopAll", "label": "Départ / Arrêt"},
        "2": {"type": "loopGuitar", "label": "Boucle couplet", "patterns": 2},
        "3": {"type": "doubleGuitar", "label": "Doublage"},
        "4": {"type": "rhythm", "label": "Batterie", "groove": "pop_basic", "kit": "gs", "settings": {"tempoLaunch": "cycle", "tempoStop": "cycle"}},
        "5": {"type": "fxPick", "label": "Clair", "preset": "clapton-clean"},
        "6": {"type": "fxPick", "label": "Disto", "preset": "acdc"},
        "7": {"type": "voicePick", "label": "Voix", "preset": "voice-warm"},
        "8": {"type": "boost", "label": "Boost"},
        "9": {"type": "undoLoop", "label": "Annuler"},
        "10": {"type": "record", "label": "Enregistrer"},
        "A": {"type": "tuner", "label": "Accordeur"},
        "Z": {"type": "tapTempo", "label": "Tap tempo"}
      }
    }
  ],
  "program": {
    "countIn": "bar",
    "sections": [
      {"name": "Intro", "bars": 2, "play": ["@4", "@5"]},
      {"name": "Couplet 1", "bars": 4, "play": ["@4", "@5", "@7"], "record": ["@2"], "ending": "fill"},
      {"name": "Refrain 1", "bars": 4, "play": ["@2", "@4", "@6", "@7"], "version": "refrain", "doubling": true, "pedal": "cryBaby"},
      {"name": "Couplet 2", "bars": 4, "play": ["@2", "@4", "@5", "@7"], "ending": "fill"},
      {"name": "Refrain 2", "bars": 4, "play": ["@2", "@4", "@6", "@7"], "version": "refrain", "doubling": true, "boost": true, "ending": "end"}
    ]
  }
}
```

## rythme-exercice-batteur-4-mesures.sprhythm

```json
{
  "version": 1,
  "patterns": [
    {
      "id": "perso_exo_subdivisions",
      "name": "Exercice — Noires, croches, doubles (4 mes.)",
      "styles": ["ecole", "rock"],
      "signature": "4/4",
      "stepsPerBar": 16,
      "bars": 4,
      "bpm": 80,
      "lanes": {
        "kick":      "X.......X.......X.......X.......X.......X.......X.......X.......",
        "snare":     "....X.......X.......X.......X.......X.......X.......X.......X...",
        "closedHat": "x...x...x...x...x.x.x.x.x.x.x.x.xxxxxxxxxxxxxxxxx.x.x.x.x.x.x...",
        "crash":     "X...............................................................",
        "openHat":   "..............................................................x."
      },
      "fill": {
        "kick":      "X...............",
        "snare":     "....X...xxxxXXXX",
        "tomHi":     "..x.............",
        "tomLo":     "......x........."
      }
    }
  ]
}
```

## rythme-pop-2-mesures.sprhythm

```json
{
  "version": 1,
  "patterns": [
    {
      "id": "perso_pop_2mes",
      "name": "Pop — Mon groove 2 mesures",
      "styles": ["pop"],
      "signature": "4/4",
      "stepsPerBar": 16,
      "bars": 2,
      "bpm": 104,
      "lanes": {
        "kick":      "X.......X.x.....X.......X...X...",
        "snare":     "....X.......X.......X.......X..o",
        "closedHat": "x.x.x.x.x.x.x.x.x.x.x.x.x.x.x...",
        "openHat":   "..............................x."
      },
      "fill": {
        "kick":      "X.......X.......",
        "snare":     "....X.......xxXX",
        "tomMid":    "........x.x.....",
        "closedHat": "x.x.x.x.x.x....."
      }
    }
  ]
}
```

## rythmes-ternaires-shuffle-68-valse.sprhythm

```json
{
  "version": 1,
  "patterns": [
    {
      "id": "perso_ballade_68",
      "name": "Ballade 6/8 — Slow",
      "styles": ["ballad", "pop"],
      "signature": "6/8",
      "stepsPerBar": 12,
      "bars": 1,
      "bpm": 90,
      "lanes": {
        "kick":      "X.......x...",
        "snare":     "......X...o.",
        "closedHat": "x.x.x.x.x.x."
      },
      "fill": {
        "kick":      "X...........",
        "snare":     "......X.xxXx",
        "tomMid":    "..x.x.......",
        "closedHat": "x..........."
      }
    },
    {
      "id": "perso_shuffle_texas",
      "name": "Shuffle — Texas",
      "styles": ["blues", "shuffle"],
      "signature": "4/4",
      "stepsPerBar": 12,
      "bars": 1,
      "bpm": 112,
      "lanes": {
        "kick":      "X.....X..o..",
        "snare":     "...X.....X..",
        "closedHat": "x.xx.xx.xx.x"
      },
      "fill": {
        "kick":      "X.....X.....",
        "snare":     "...X....xXxx",
        "tomLo":     "......x.x...",
        "closedHat": "x.xx.x......"
      }
    },
    {
      "id": "perso_valse_musette",
      "name": "Valse musette",
      "styles": ["waltz"],
      "signature": "3/4",
      "stepsPerBar": 12,
      "bars": 1,
      "bpm": 170,
      "lanes": {
        "kick":      "X...........",
        "snare":     "....o...o...",
        "closedHat": "....x...x..."
      },
      "fill": {
        "kick":      "X...........",
        "snare":     "....x...xXxx",
        "closedHat": "....x......."
      }
    }
  ]
}
```

## theatre-regie.json

```json
{
  "comment": "Régie de théâtre : bruitages ponctuels et ambiances en boucle, au clavier (1-9, 0) ou au pédalier. Aucun son embarqué : chaque pad « library » se garnit dans l'app (Configurer le pad › Bibliothèque de sons), PUIS on le verrouille (cadenas). Ambiances en \"instant\" : elles partent dès l'appui (d'usine, une boucle lancée à l'arrêt attend un second appui). « Noir » est un son muet qui coupe les autres : contrairement à « Tout arrêter », il ne relance jamais rien. Fabriqué par scripts/make_sbpack.py.",
  "name": "Régie — Acte 1",
  "info": "Régie son d'un acte de théâtre : bruitages ponctuels et ambiances en boucle, au clavier (touches 1 à 9, et 0 pour le noir) ou au pédalier. Les sons ne sont pas fournis : avant la première répétition, ouvre chaque pad (⚙ › Bibliothèque de sons) pour y poser le son indiqué, puis verrouille-le (cadenas) pour ne pas le dérégler pendant le spectacle.\n\n— Acte 1 —\n1 · Sonnette (touche 1) — joue une fois la sonnette de porte.\n2 · Téléphone (2) — une sonnerie de téléphone.\n3 · On frappe (3) — toc toc à la porte.\n4 · Tonnerre (4) — un coup de tonnerre.\n5 · Pluie (5), 6 · Vent (6), 7 · Horloge (7) — ambiances en boucle : un appui lance, un autre arrête. Elles partent tout de suite et peuvent se superposer.\n8 · Applaudissements (8) — une salve d'applaudissements.\n9 · Voix au téléphone — effet « téléphone » sur le micro du comédien ; re-appui pour le couper.\n10 · Noir (0) — coupe net tous les sons, bruitages et ambiances. Tu peux appuyer plusieurs fois : il ne relance jamais rien. Les effets de voix (9 et Z), eux, se coupent avec leur propre pad.\nA · Volume ambiances — clic : monte le volume des sons ; appui long : le baisse.\nZ · Voix d'outre-tombe — voix grave et caverneuse sur le micro ; re-appui pour la couper.",
  "bpm": 100,
  "banks": [
    {
      "name": "Acte 1",
      "pads": {
        "1":  {"type": "oneShot", "label": "Sonnette", "key": "1", "library": "Cartoon / FX › Sonnette porte"},
        "2":  {"type": "oneShot", "label": "Téléphone", "key": "2", "library": "Cartoon / FX › Téléphone"},
        "3":  {"type": "oneShot", "label": "On frappe", "key": "3", "library": "Cartoon / FX › Toc toc"},
        "4":  {"type": "oneShot", "label": "Tonnerre", "key": "4", "library": "Ambiance › Tonnerre"},
        "5":  {"type": "loop", "label": "Pluie", "key": "5", "library": "Ambiance › Pluie", "instant": true},
        "6":  {"type": "loop", "label": "Vent", "key": "6", "library": "Ambiance › Vent", "instant": true},
        "7":  {"type": "loop", "label": "Horloge", "key": "7", "library": "Ambiance › Horloge", "instant": true},
        "8":  {"type": "oneShot", "label": "Applaudissements", "key": "8", "library": "Intro groupe › Applaudissements"},
        "9":  {"type": "voicePick", "label": "Voix au téléphone", "preset": "voice-telephone"},
        "10": {"type": "oneShot", "label": "Noir", "key": "0", "silence": true,
               "led": {"on": "red", "off": "red"}},
        "A":  {"type": "volLooper", "label": "Volume ambiances"},
        "Z":  {"type": "voicePick", "label": "Voix d'outre-tombe", "preset": "voice-godvoice"}
      }
    }
  ]
}
```
