#!/usr/bin/env python3
"""Fabrique un soundboard SoundPilot importable (.sbpack) à partir d'une description JSON simple.

    python make_sbpack.py description.json mon-soundboard.sbpack   fabrique ET vérifie
    python make_sbpack.py --check mon-soundboard.sbpack            relit un .sbpack (contrôles de l'import)
    python make_sbpack.py --list QUOI [FILTRE]                     ce qu'on peut écrire dans une description :
        types                    les types de pad (valeur de "type"), par rubrique de l'app
        tools                    les outils prêts à poser (autre valeur possible de "type")
        leds                     les couleurs de LED
        settings [FILTRE]        les réglages bruts de "settings" et leurs valeurs
        presets [VOIE|RUBRIQUE]  sons d'effet (VOIE : guitar, voice, synth, drums) → "preset", "cycle"
        grooves [FILTRE]         grooves de batterie → "groove", "cycle" d'un rhythmCycle
        rhythmfx [FILTRE]        recettes d'un pad « FX rythme » → "preset"
        loopfx [FILTRE]          recettes d'un pad « FX boucle » → "preset"
        pedals [FILTRE]          réglages d'usine de la pédale d'expression → "preset", "cycle"
        instruments              instruments et accords de « Guitare → instrument » → "instrument", "chord"
        gestures                 actions des gestes, étapes de rythme, commandes du contrôleur, types de solo
        samples [RUBRIQUE]       bibliothèque de sons, onglet « Sons » → "library" (texte exact affiché)
        loops [RUBRIQUE]         bibliothèque de sons, onglet « Boucles » → "library"
    Toutes les erreurs d'une description sont rapportées en une passe.

Python 3.8+, aucune dépendance. Le format produit est celui de « Exporter ce soundboard… » de l'app :
un ZIP <nom>/soundboard.json + <nom>/manifest.json + <nom>/clips/<sons>. On l'ouvre dans l'app par
le menu du soundboard (son nom, en haut de la page Soundboard) → « Importer un soundboard… », sur
Mac, iPad et PC. (--install-pc [DOSSIER] : secours pour un PC dont l'app est trop ancienne pour avoir
ce menu ; app FERMÉE, ajoute le soundboard aux données de l'app, avec une sauvegarde.)

La description (toutes les clés sont facultatives sauf "banks") :
{
  "name": "Théâtre — Acte 1",
  "info": "Ce que permet ce soundboard…",  # bouton « Infos soundboard » : s'ouvre à la 1re ouverture
  "bpm": 100, "signature": "4/4",
  "cycleBars": 4,                       # longueur du PATTERN, en mesures (1…256)
  "looperMode": "free",                 # multi | sync | song | band | free
  "faceSwitch": "keepBlinking",         # stopAll | keepBlinking | transfer
  "faceGhostTap": "playAlong",          # playAlong | stop | takeOver
  "primaryLoopPad": "A:1",              # piste maîtresse (banque:emplacement)
  "banks": [
    {"name": "A",
     "bpm": 92, "signature": "4/4", "cycleBars": 8,   # facultatif : tempo rendu quand on ouvre CETTE banque
     "pads":  {"1": {...}, "2": {...}, ..., "10": {...}, "A": {...}, "Z": {...}},
     "faceB": {"1": {...}}               # facultatif ; un emplacement absent = copie de la face normale,
    }                                    #   null = pad vide
  ],
  "snapshots": [                        # instantanés : les pads qui jouent dans chaque partie du morceau
    {"name": "Couplet", "pads": ["@1", "@7"]},
    {"name": "Refrain", "pads": ["@2", {"pad": "@8", "slot": 2, "volume": 0.8}], "metronome": false}
  ],                                    #   "slot" : rang engagé d'un pad cycle (1 = premier)
  "program": {                          # le morceau joué tout seul : sa structure, partie par partie (voir plus bas)
    "countIn": "bar",
    "sections": [
      {"name": "Intro", "bars": 2, "play": ["@4"]},
      {"name": "Couplet", "bars": 4, "play": ["@4", "@5", "@7"], "record": ["@2"]},
      {"name": "Refrain", "bars": 2, "play": ["@4", "@6", "@7", "@2"], "boost": true, "pedal": "cryBaby", "ending": "end"}
    ]
  }
}
Disposition de l'app : « Tout arrêter » en 1, l'accordeur en A (bouton 11), la Face B en Z (bouton 12).

Un pad, clés communes :
  "type"     : un type de pad (ex. "oneShot", "looper", "playTempo") OU un outil prêt à poser
               (ex. "metronome", "rhythm", "loopGuitar", "fxPick", "record") — voir --list types / tools
  "label"    : nom affiché sur le pad (dans la langue de l'utilisateur)      "notes": pense-bête du pad
  "led"      : {"on": "red", "off": "off", "blink": true}     (couleurs : --list leds)
  "key"      : raccourci clavier (1 caractère)        "midi": {"note": 60} ou {"cc": 20}
  "volume"   : 0…2 (1 = 100 %)       "pan": -1…1   — sur un pad clic / rythme / accompagnement, "volume"
               dose CE clic / ce rythme (× la molette « Volume métro/accomp. »)
  "fadeIn", "fadeOut" : fondus en secondes (oneShot, loop, looper, playTempo, song)
  "instant"  : true = le pad part DÈS l'appui. D'usine, quand rien ne joue, un premier appui met une boucle, un
               rythme ou un accompagnement en PRÊT (il part au re-clic ou au « Tout relancer »), et une piste de
               boucle vide en REC EN ATTENTE. À écrire sur toute ambiance, tout tapis, tout clic lancé seul.
  "settings" : réglages bruts du pad (noms exacts du format, voir --list settings)
  Référence à un autre pad : "@3" (même banque, même face), "@B:3" (banque B), "@3b" (face B).

Sons (oneShot, loop) :
  "file"     : chemin d'un son à embarquer (wav, aif, aiff, caf, mp3, m4a), relatif à la description
  "tone"     : son de synthèse simple embarqué : {"wave": "sine|square|triangle", "freq": 880,
               "seconds": 0.4, "volume": 0.7, "repeat": 1, "gap": 0.1, "endFreq": 440}
  "library"  : son de la bibliothèque INTÉGRÉE que l'utilisateur posera dans l'app, écrit « Rubrique › Nom »
               exactement comme --list samples / loops l'affiche (ex. "Ambiance › Pluie"). Vérifié ; non
               embarqué (l'app le fabrique quand on le choisit) : le pad arrive vide, avec son nom.
  "silence"  : true (oneShot) = un « noir » sûr : coupe tous les sons et ne relance jamais rien (un son muet,
               exclusif). « Tout arrêter », lui, relance quand rien ne joue et ne coupe pas un son joué seul.
  "exclusive": true = au départ de CE pad, tout ce qui joue un son est coupé : autres sons, boucles de son
               ET pistes du looper ; pas le clic, les rythmes ni les effets
Boucles :
  "lane"     : voie : instrument (guitare/basse) | voice | both | synth | drums | midi (looper seul, Mac et
               PC : la guitare est enregistrée nue, "instrument" rejoue ses notes)
  "bars" / "patterns" : longueur de la prise d'un looper (d'usine : 1 pattern) ; "free": true = libre
  "type": "masterLoop", "bars": 4 = le « Loop maître » : prise libre de 4 mesures, sa durée donne le tempo
  "gestures" : {"short": "looper", "double": "overdub", "long": "clear"}
Effets :
  "preset"   : le son (effect, voiceEffect, synthEffect, drumsEffect) ou la recette (rhythmFX, loopFX)
  "cycle"    : 1 à 10 ids pour un pad cycle ; "none" = une étape « Aucun »
  "targets"  : ["@2", "@3"] les pads traités — loopFX (absent = toutes les boucles) et pads d'effet
  "onLoops"  : true = l'effet traite le son des boucles au lieu de l'entrée live
  "bonus"    : effets d'un pad FX BONUS : reverb, delay, mod, comp, electro, eq, gate, voice
  "action"   : fxTransport / fxTransportVoice : silence, bypass, fx, toggleSilenceFX, toggleSilenceBypass,
               toggleBypassFX, cycle
  "categories": rubriques où tire un pad FX au hasard (ex. ["clean", "jazzRock"] ; "favorites")
  "variations": fxMulti : [{"name": "Couplet", "guitar": "clapton-clean", "voice": "voice-warm"}, …] ;
               "bypass" à la place d'un son = l'entrée passe nue
  "instrument", "chord" : fxMidi et looper "lane": "midi" (--list instruments)
  "scope"    : freeze : "guitar" | "voice"
  "solo"     : autoSolo : {"style": "blues", "scale": "blues", "energy": 0.6, "bend": 0.5, "vibrato": 0.5}
  "pedal"    : 1, 2 ou "both" — pedalSwitch ; 1 ou 2 — pedalPreset, pedalCycle. Leur contenu : "preset": "cryBaby",
               "cycle": ["cryBaby", "volumeSwell"] ; les DEUX pédales d'un coup : "cryBaby|volumeSwell"
Tempo et rythme :
  "groove"   : groove de la bibliothèque (pad playTempo en rythme)      "click": timbre du clic
  "kit"      : gs | tr808 | tr909 | analog | acoustic | percussion
  "subdivision": 1…4    "swing": 0…0.6    "mute": ["kick", "snare", "hat", "cymbals", "toms", "others"]
  "drumFX"   : recette « FX rythme » toujours active sur ce rythme
  "bpm"      : setTempo : un tempo fixe, ou 2 à 4 tempos parcourus ([96, 120]) ; playTempo / rhythmCycle : le tempo
               imposé au lancement (nombre, ou "own" = celui du groove)
  "tempos"   : rhythmCycle : un tempo par étape : nombre, "own" ou "keep" (garder celui du soundboard)
  "then"     : countIn : "launchAll" ou ["@2", "@3"] = ce qui part sur le « 1 » après le décompte
  "steps"    : rhythmCue : ["fill@cycle", "end@cycle"] (action@moment, 6 au plus)
  "gestures" : rhythmControl : {"short": "fill@cycle", "double": "pause@nextBar", "long": "end@cycle"}
  "bars"     : extraBar : 1…4 mesures ajoutées ; cycleNav : la mesure visée (1 = le début du pattern)
Programme ("program", les pads de la 1re banque, ses deux faces) : « Tout relancer » joue alors le morceau entier, les pads s'allument et
s'éteignent à ta place. "countIn" : none | bar | twoBars | rock (d'usine : bar, un « 1 2 3 4 »). "sections", dans l'ordre du morceau (un couplet
qui revient s'écrit deux fois) ; pour chacune :
  "name"     : Intro, Couplet, Refrain…        "bars" : sa longueur en mesures (1…256)
  "play"     : TOUT ce qui joue pendant la partie : sons, boucles, rythme, accompagnement, effets de guitare et de voix. Ce qui n'y est
               plus s'arrête. "@6", ou {"pad": "@6", "slot": 2} pour le rang d'un pad cycle (1 = premier). Un pad oneShot ou
               setTempo avec "bpm" (changement de tempo) part au début de la partie. Un seul son de guitare à la fois.
  "record"   : loopers enregistrés pendant la partie ; les citer dans "play" des parties suivantes pour les réentendre
  "boost", "doubling" : true = boost solo, Doublage (seconde guitare) ; absent = coupé si une autre partie s'en sert
  "version"  : le rythme en base | variante | refrain | light ; absent = base si une autre partie en change
  "ending"   : fin de la partie : fill (break) | fillPlain (sans cymbale) | end (break puis coup final, le rythme s'arrête) | endPlain | theEnd
  "pedal", "pedal2" : réglage de pédale d'expression ("cryBaby"…) ; "reverb", "delay", "modulation" : true / false sur le son en
               cours ; "capo" : cases (0 = sans) ; "face" : a | b, la face affichée. Absent = rien ne change.
  Sans "cycleBars", le pattern est choisi d'après les longueurs des parties (au plus 4 mesures quand c'est possible).
Commandes :
  "cycle" / "snapshot" : configCycle / configState : noms d'instantanés de "snapshots"
  "commands" : controller : jusqu'à 12 commandes (case 1, 2, …)
  "gestures" : lyrics {"short": "toggle", "double": "next", "long": "restart"} ; volumes et tempoNudge
               {"short": "up", "long": "down"} (aussi "reset", "none")
Ce qui vit sur l'appareil ne se cite pas : accompagnements enregistrés, fichiers MIDI, paroles, scènes et effets
créés par l'utilisateur. Le pad arrive prêt mais vide ; le script imprime la liste « À faire dans l'app ».
"""
import argparse
import io
import json
import math
import os
import re
import struct
import sys
import time
import unicodedata
import uuid
import wave
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAD_COUNT = 12          # 10 pads en chevron + A + Z (le pédalier a 12 boutons)
MAX_CYCLE = 10          # étapes d'un pad cycle
SLOTS = [str(i) for i in range(1, 11)] + ["A", "Z"]


def _table(s):
    """« id|nom affiché; id|nom » → {id: nom}, dans l'ordre."""
    out = {}
    for item in s.split(";"):
        k, _, v = " ".join(item.split()).partition("|")
        out[k] = v
    return out


# ── Énumérations du format (valeurs brutes EXACTES, une valeur inconnue fait refuser le paquet) ──
PAD_TYPES = {   # rubrique de la fenêtre « Type de pad » → {type: nom affiché}
    "Commandes & enregistrement": _table("""
        stopAll|Tout arrêter / Tout relancer; nextSong|Morceau suivant; fxTransport|MUTE / BYPASS / FX (rack);
        fxTransportVoice|MUTE / BYPASS / FX (voix); studioRecord|ENREGISTRER (studio); faceB|Face B du soundboard;
        configCycle|Cycle d'instantanés; pedalCycle|Cycle de pédale d'expression; configState|Instantané;
        pedalPreset|Réglage de pédale d'expression; cycleNav|Aller à la mesure; tuner|Accordeur; lyrics|Afficher
        les paroles; prevSong|Morceau précédent; levelLoud|Avis : trop fort; levelQuiet|Avis : trop faible;
        controller|Contrôleur
    """),
    "Effets & synthé": _table("""
        effect|FX Guitare/Basse au choix; effectBypass|Guitare/Basse : BYPASS; effectBypassVoice|Voix : BYPASS;
        effectCycle|Cycle d'effets Guitare/Basse; voiceEffect|FX du rack voix au choix; voiceFXCycle|Cycle
        d'effets voix; synthEffect|FX du rack synthé au choix; drumsEffect|FX du rack batterie au choix;
        synthFXCycle|Cycle d'effets synthé; drumsFXCycle|Cycle d'effets batterie; fxRandomGuitar|FX au hasard
        (Guitare/Basse); fxRandomVoice|FX au hasard (Voix); fxRandomSynth|FX au hasard (Synthé); fxRandomDrums|FX
        au hasard (Batterie); fxCalibGuitar|Calibrage FX (guitare); fxCalibVoice|Calibrage FX (voix);
        wahToggle|Couper / réactiver wah; freeze|Freeze (nappe tenue); boost|Boost (solo); doubleGuitar|Doublage (seconde
        guitare); autoSolo|Auto solo (sur
        la note tenue); pedalSwitch|Pédale d'expression on / off; fxRackGuitar|FX du rack Guitare/Basse : en
        cours; fxRackVoice|FX du rack voix (en cours); fxRackSynth|FX du rack clavier (en cours); fxRackDrums|FX
        du rack batterie (en cours); fxBonusGuitar|FX BONUS Guitare/Basse; fxBonusVoice|FX BONUS Voix;
        fxBonusSynth|FX BONUS Synthé; fxBonusDrums|FX BONUS Batterie; fxMulti|FX multi-voies (instruments + voix);
        fxMidi|GUITARE → INSTRUMENT; rhythmFX|FX rythme; loopFX|FX boucle
    """),
    "Boucles (looper)": _table("""
        recordToggle|Création boucle Guitare/Basse; holdRecord|Rec. appui long; looper|Loop Audio Guitare/Basse;
        overdub|Overdub; undo|Annuler Guitare/Basse; loopFunction|Fonction de boucle Guitare/Basse;
        loopFunctionMenu|Menu de fonctions Guitare/Basse
    """),
    "Tempo/Rythme et Accompagnement": _table("""
        setTempo|Définir le tempo (BPM); countIn|Décompte 1, 2, 3, 4; playTempo|Lancer métronome/rythme;
        tempoNudge|Ajuster le tempo (BPM ±); song|Jouer l'accompagnement; midiFile|Jouer un fichier MIDI;
        rhythmCycle|Cycle de tempo/rythme; songCycle|Cycle d'accompagnements; rhythmCue|Variation rythme;
        rhythmControl|Gestion du rythme (break / pause / fin); extraBar|Allonger le pattern (+mesures)
    """),
    "Sons du pad": _table("""
        oneShot|Sample one-shot; loop|Sample boucle; playLast|Dernier enreg.
    """),
    "Volumes au pied": _table("""
        volumeInstrument|Volume instrument (±); volumeLooper|Volume looper (±); volumeBacking|Volume métro/accomp.
        (±)
    """),
    "Divers": _table("""
        lightShow|Light Show
    """),
}
# Recettes du pad « FX rythme » (batterie des rythmes), du pad « FX boucle » (d- batterie, s- synthé), réglages de pédale.
RHYTHM_FX = _table("""
disco-hall|Disco — salle; disco-filter-hats|Disco — hi-hat filtré; studio-54|Club disco 70s; disco-phaser|Disco —
phaser; disco-kick-punch|Disco — kick percutant; funk-dry|Funk sec; motown-chamber|Soul 60s — chambre d'écho;
soul-tape|Soul — bande; breakbeat|Breakbeat écrasé; gated-snare-80|Snare gatée 80s; power-toms|Toms puissants 80s;
snare-plate-pop|Pop — snare en plaque; big-room-pop|Pop grande pièce; synthpop|Synthpop; rock-room|Rock — pièce;
arena|Stade; parallel-crush|Compression parallèle; garage|Garage saturé; stadium-toms|Toms de stade;
electro-crush|Électro bitcrush; house-filter|House — filtre balayé; techno-tunnel|Techno tunnel;
electro-flanger-hats|Électro — hi-hat flanger; acid-hats|Hi-hat acide; minimal-clicks|Minimal — clics secs;
dub-techno|Dub techno; lofi-cassette|Lo-fi cassette; boom-bap|Boom bap; vinyl-90s|Vinyle 90s; trap-hats|Trap —
hi-hat; boom-808|Kick boom grave; sampler-12bit|Échantillonneur 12 bits; dub-snare-echo|Dub — écho de snare;
dub-rimshot|Dub — rimshot à écho; roots-spring|Roots — ressort; steppers|Steppers; kick-delay-quarter|Écho kick
(noire); kick-delay-dotted|Écho kick (croche pointée); kick-delay-eighth|Écho kick (croche); snare-delay-eighth|Écho
snare (croche); snare-delay-dotted|Écho snare (croche pointée); hats-delay-16|Écho hi-hat (double croche);
toms-echo|Écho des toms; snare-reverb-plate|Réverbe snare (plaque); snare-reverb-hall|Réverbe snare (salle);
snare-reverse|Snare inversée; claps-hall|Claps en salle; kick-room|Kick en pièce; cymbals-wash|Cymbales en nappe;
cathedral|Cathédrale; cinema-toms|Toms de cinéma; far-away|Au loin; reverse-cymbals|Cymbales inversées;
underwater|Sous l'eau; telephone|Téléphone; am-radio|Radio AM; slicer-hats|Hi-hat découpé; tremolo-kit|Kit en
trémolo; chorus-hats|Hi-hat chorus; kick-snare-only|Kick + snare seuls; percussion-plaza|Percussions en plein air;
rotary-kit|Kit rotatif; fill-roll-16|Roulement de fin de mesure; fill-roll-accel|Roulement qui accélère;
fill-roll-2beats|Roulement sur 2 temps; stutter-beat|Bégaiement (croches); stutter-16|Bégaiement (doubles croches);
half-time|Demi-vitesse; half-time-2|Demi-vitesse (par 2 temps); reverse-beats|Temps à l'envers; reverse-hats|Hi-hat
à l'envers; snare-suck|Snare aspirée (envers ajouté); tape-stop-bar|Arrêt de bande (dernier temps);
tape-stop-2|Arrêt de bande (2 derniers temps); dj-filter-rise|Filtre DJ — montée par mesure; dj-filter-fall|Filtre
DJ — descente par mesure; glitch-machine|Machine à glitch; french-pump|Pompage French touch; kick-sub-long|Kick +
sub long; kick-sub-tight|Kick + sub court; ring-metal|Anneau métallique; robot-kit|Kit robot; noise-snare|Snare
électro (bruit ajouté); resonant-snare|Snare résonante; metal-hats|Hi-hat métallique; disco-pump-hats|Disco — hi-hat
pompé; disco-double-claps|Disco — claps doublés; funk-autowah|Funk — auto-wah; wah-quarter|Wah-wah à la noire;
trap-hat-rolls|Trap — hi-hat en rafale; vinyl-crackle|Vinyle qui craque; lofi-half-time|Lo-fi demi-vitesse;
phonk|Phonk saturé; dub-tape-echo|Dub — écho à bande; dub-reverse-echo|Dub — écho inversé; dub-hats-triplet|Dub —
hi-hat en triolets; snare-slapback|Slapback (écho court); snare-delay-triplet|Écho snare (triolet);
kick-delay-gallop|Écho kick (galop); snare-delay-rise|Écho snare (montée); kit-echo-ducked|Écho du kit dans les
silences; hats-delay-dotted|Écho hi-hat (croche pointée); snare-shimmer|Réverbe snare (shimmer); snare-swell|Réverbe
snare (qui gonfle); toms-plate|Réverbe toms (plaque); hats-room|Hi-hat en pièce; surf-spring|Surf — ressort;
big-drums-room|Grosse batterie en pièce; gated-kit-80|Kit gaté 80s; electronic-toms-80|Toms électroniques 80s;
shimmer-cathedral|Cathédrale shimmer; ghost-kit|Kit fantôme; slow-motion|Ralenti; swell-pads|Batterie en nappes;
no-kick|Sans kick (break); kick-only|Kick seul; hats-only|Hi-hat seul; gate-triplets|Gate en triolets; metal-kit|Kit
métallique; clap-snare|Snare en clap
""")
LOOP_FX = _table("""
d-crush|Lo-fi 8 bits; d-dub-echo|Écho dub à bande; d-echo-ducked|Écho dans les silences; d-filter-fall|Filtre DJ —
descente sur la boucle; d-filter-rise|Filtre DJ — montée sur la boucle; d-filter-rise-bar|Filtre DJ — montée par
mesure; d-filter-wobble|Filtre qui ondule (1 mesure); d-first-beat|Premier temps répété; d-flanger|Flanger (avion);
d-gate-16|Gate en doubles croches; d-gate-triplet|Gate en triolets; d-gated-80|Réverbe gatée 80s; d-glitch|Machine à
glitch; d-half|Demi-vitesse; d-half-beat|Demi-vitesse (2 temps); d-phaser|Phaser; d-pump|Pompage à la noire;
d-radio|Petite radio; d-reverse-bar|Mesures à l'envers; d-reverse-beats|Temps à l'envers; d-robot|Robot (anneau);
d-roll-2bars|Roulement toutes les 2 mesures; d-roll-accel|Roulement qui accélère (fin de boucle);
d-roll-bar|Roulement à chaque mesure; d-roll-end|Roulement de fin de boucle; d-room|Grande salle;
d-smash|Compression écrasée; d-stutter-16|Bégaiement en doubles croches; d-stutter-beat|Bégaiement à la croche;
d-tape-stop|Arrêt de bande en fin de boucle; d-tape-stop-bar|Arrêt de bande à chaque mesure; d-vinyl|Vinyle qui
craque; s-autowah|Auto-wah; s-cathedral|Cathédrale; s-comb|Résonateur accordé; s-crush|8 bits; s-distort|Saturé;
s-echo-dotted|Écho croche pointée; s-echo-multitap|Écho multi-tap; s-echo-reverse|Écho inversé; s-echo-tape|Écho à
bande (noire); s-ensemble|Ensemble (chorus large); s-filter-fall|Filtre qui se ferme sur la boucle;
s-filter-rise|Filtre qui s'ouvre sur la boucle; s-filter-wobble-bar|Filtre qui ondule (1 mesure);
s-first-beat|Premier temps répété; s-gate-8|Gate à la croche; s-gate-16|Trance gate (doubles croches);
s-gate-triplet|Gate en triolets; s-half|Demi-vitesse (une octave plus bas); s-old-tape|Vieille bande;
s-phaser|Phaser lent; s-pump|Pompage à la noire (sidechain); s-pump-8|Pompage à la croche; s-radio|Petite radio;
s-reverse-bar|Mesures à l'envers; s-reverse-loop|Boucle à l'envers; s-ring|Modulateur en anneau; s-rotary|Cabine
tournante; s-shimmer|Shimmer; s-stutter-8|Bégaiement sur 2 temps; s-swell-pads|Fondu en nappes; s-tape-stop|Arrêt de
bande en fin de boucle; s-tremolo|Trémolo à la croche; s-wobble-8|Wobble à la croche; s-wobble-band|Wah au tempo
(noire); s-wobble-triplet|Wobble en triolets
""")
PEDAL_PRESETS = _table("""
volumeSwell|Swell de volume; cryBaby|Wah classique; funkWah|Wah funk; whammyOctUp|Pitch au pied octave haute;
whammyOctDown|Pitch au pied octave basse; whammyVocoder|Pitch au pied grain vocodeur; whammySteps|Gammes : majeure;
whammyDetune|Pitch au pied désaccord; whammyGrains|Pitch au pied grains inversés; whammyBode|Pitch au pied fréquence
décalée; whammySub|Pitch au pied octave analogique; whammyRing|Pitch au pied anneau (robot); pitchHighUp|Pitch
octave + quarte (le cri); pitchDeepDive|Pitch octave + quarte en dessous (plongée); vocoderWideUp|Grain vocodeur,
tout le manche, vers le haut; vocoderLowDown|Grain vocodeur −1 oct. (grave); stepsPentaArp|Gammes : arpège penta;
stepsPowerGlide|Gammes : quintes glissées ±1 oct.; scalesSoloPenta|Gammes : solo penta (1 ♭3 4);
scalesArpMinor|Gammes : arpège mineur 7; scalesBluesHigh|Gammes : blues aigu sans glissé; scalesPentaMajor|Gammes :
penta majeure (1 2 3 5); scalesBluesRiff|Gammes : blues (1 ♭3 4 ♭5); scalesHarmMinor|Gammes : mineure harmonique (1
♭3 5 7); scalesMajorTriad|Gammes : accord majeur (1 3 5); scalesDorian|Gammes : dorien (1 4 5 ♭7);
scalesMixoShell|Gammes : mixolydien (1 3 ♭7); scalesMinorTop|Gammes : mineure (1 5 ♭6 ♭7); scalesMajorTop|Gammes :
majeure (1 5 6 7); scalesDorianTop|Gammes : dorien (1 5 6 ♭7); scalesChromatic|Gammes : chromatique (1 ♭2 2 ♭3);
scalesBluesTop|Gammes : blues (1 ♭5 5 ♭7); scalesWholeTone|Gammes : par tons (1 2 3 ♭5); scalesPentaMinorBox|Gammes
: penta mineure (1 ♭3 4 5); scalesPentaMajorTop|Gammes : penta majeure (1 5 6); detuneWide|Désaccord large;
detuneSlowPad|Désaccord en nappe lente; grainsGlitch|Grains : glitch haché; grainsReverseDive|Grains : nappe réverse
vers le bas; bodeMetalDrop|Fréquence décalée : chute métallique; bodeCrossing|Fréquence décalée : la traversée;
subDarkSynth|Octave analogique : gros synthé sombre; subBrightFuzz|Octave analogique : fuzz brillante;
ringDalek|Anneau : Dalek qui gronde; ringBells|Anneau : cloches; diveBomb|Plongée (dive bomb); floyd|Vibrato
flottant à blocage; vibratoLevel|Vibrato dosé au pied; rotarySpeed|Cabine rotative qui s'emballe; delaySwell|Swell
de delay; delayRunaway|Delay qui s'emballe; freeze|Freeze au pied; cleanUp|Volume guitare (clean-up);
toneKnob|Tonalité au pied; synthFilter|Filtre synthé; synthMajMin|Accords majeur → mineur; synthArp|Accord plaqué →
arpège; synthArpSpeed|Arpège qui accélère; synthOctave|Synthé octave basse → haute; synthSwell|Nappe de synthé qui
enfle; wahFromSound|Wah du son; autoSolo|Auto solo dosé au pied; driveFoot|Saturation au pied; djSweep|Filtre DJ
balayé; hiPassBuild|Montée au passe-haut; bassCut|Coupe des basses; tranceGate|Hachoir au pied; autoFilter|Filtre
automatique au pied; echoOut|Sortie en écho; modDepth|Modulation dosée au pied; modRateRise|Modulation qui accélère;
sliceFoot|Découpe au tempo au pied; delayStretch|Delay qui s'étire; reverbOpen|Réverbe qui s'ouvre;
harmonyMix|Harmonie dosée au pied; inputGain|Gain d'entrée au pied; morph|Fondu entre deux sons; sliceWide|Slicer
1/4 → 1/16; sliceRiser|Slicer en montée (1/2 → 1/32, glissé); sliceFast|Slicer rapide (1/16 → 1/32);
sliceAlways|Slicer toujours haché (1/8 → 1/16); chorusTempo|Chorus au tempo (1/1 → 1/4); chorusGlide|Chorus qui
accélère (glissé); chorusVibe|Chorus vibrant (1/4 → 1/16); flangerTempo|Flanger au tempo (2/1 → 1/2);
flangerJet|Flanger jet qui accélère (glissé); flangerAlways|Flanger toujours actif (1/1 → 1/2)
""")
PAD_MODES = [m for _types in PAD_TYPES.values() for m in _types]
MODE_NAME = {m: n for _types in PAD_TYPES.values() for m, n in _types.items()}
RETIRED_MODES = {"holdRecord", "playLast", "recordToggle"}      # relus par l'app, plus proposés dans sa liste
MEASURE_MODES = {"fxCalibGuitar", "fxCalibVoice", "levelLoud", "levelQuiet"}   # outils d'essai temporaires
LOOP_LANE_MODES = {"looper", "recordToggle", "loopFunction", "loopFunctionMenu", "undo"}
LANES = ["instrument", "voice", "both", "synth", "drums", "midi"]
# Pads d'effet qui traitent l'entrée live d'usine (et peuvent viser les loops ou des pads).
FX_MODES = {"effect", "effectBypass", "effectCycle", "voiceEffect", "voiceFXCycle", "synthEffect",
            "drumsEffect", "synthFXCycle", "drumsFXCycle", "fxRandomGuitar", "fxRandomVoice",
            "fxRandomSynth", "fxRandomDrums", "fxRackGuitar", "fxRackVoice", "fxRackSynth", "fxRackDrums",
            "fxCalibGuitar", "fxCalibVoice", "fxMulti"}
INPUT_ONLY_MODES = {"effectBypass", "effectBypassVoice", "fxTransportVoice", "fxMulti"}
RANDOM_MODES = {"fxRandomGuitar", "fxRandomVoice", "fxRandomSynth", "fxRandomDrums"}
# Voie (rack) des sons d'effet qu'un pad peut porter.
PRESET_LANE = {"effect": "guitar", "effectCycle": "guitar", "voiceEffect": "voice", "voiceFXCycle": "voice",
               "synthEffect": "synth", "synthFXCycle": "synth", "drumsEffect": "drums", "drumsFXCycle": "drums"}
# Les pads qui OUVRENT une entrée au soundboard : sans l'un d'eux allumé, l'instrument ne s'y entend pas.
INPUT_PADS = {"instrument": {"effect", "effectCycle", "effectBypass", "fxRandomGuitar", "fxRackGuitar", "fxTransport", "fxMulti"},
              "voice": {"voiceEffect", "voiceFXCycle", "effectBypassVoice", "fxRandomVoice", "fxRackVoice", "fxTransportVoice",
                        "fxMulti"}}
CYCLE_MODES = {m for m in PRESET_LANE if m.endswith("Cycle")} | {"rhythmCycle", "songCycle", "pedalCycle",
                                                                 "configCycle"}
NONE_ID, BYPASS_ID = "__none__", "__bypass__"
IDLE_READY_MODES = {"loop", "looper", "playTempo", "song", "rhythmCycle", "songCycle"}   # PRÊT au 1er appui, à l'arrêt
# Les pads qu'un instantané retient (les autres sont des commandes : un rappel ne les touche pas).
SNAPSHOT_MODES = {"loop", "looper", "playTempo", "song", "setTempo", "fxMidi", "effect", "effectBypass",
                  "voiceEffect", "synthEffect", "drumsEffect", "fxRackGuitar", "fxRackVoice", "fxRackSynth",
                  "fxRackDrums", "effectCycle", "voiceFXCycle", "synthFXCycle", "drumsFXCycle", "rhythmCycle",
                  "songCycle", "fxMulti"}
# « Programme » : les pads qu'il lance ; ceux qu'une fin de rythme arrête ; ceux qui sonnent ; les sons de guitare, un seul à la fois.
PROGRAM_MODES = SNAPSHOT_MODES | {"oneShot"}
PROGRAM_VOICES = {"playTempo", "rhythmCycle", "song", "songCycle"}
PROGRAM_SOUNDS = PROGRAM_VOICES | {"loop", "looper"}
PROGRAM_GUITAR = {"effect", "effectBypass", "effectCycle", "fxRackGuitar"}
PC_ONE_INPUT = ("un son de guitare et un son de voix dans la même partie : les deux entrées doivent être déclarées (guitare ET micro, "
                "« Entrées & Sorties ») — sinon un seul pad de son reste allumé, l'un éteint l'autre")
PROGRAM_COUNT_IN = ["none", "bar", "twoBars", "rock"]
PROGRAM_VERSIONS = ["base", "variante", "refrain", "light"]
PROGRAM_ENDINGS = ["fill", "fillPlain", "end", "endPlain", "theEnd"]
PROGRAM_SECTION = {"name", "bars", "play", "record", "boost", "doubling", "version", "ending", "pedal", "pedal2", "reverb", "delay",
                   "modulation", "capo", "face", "comment"}
MAX_SECTIONS, MAX_LINES, MAX_EXTRA, MAX_CUT = 64, 999, 4, 15
FADE_MODES = {"oneShot", "loop", "looper", "playTempo", "song"}

LED = {"off": 0, "red": 1, "green": 2, "blue": 3, "amber": 4, "cyan": 5, "magenta": 6, "white": 7,
       "orange": 8, "purple": 9, "yellow": 10}
LED_FR = {"eteint": "off", "éteint": "off", "noir": "off", "rouge": "red", "vert": "green", "bleu": "blue",
          "ambre": "amber", "blanc": "white", "violet": "purple", "jaune": "yellow"}

# LED d'usine par type (allumé, au repos, clignote) ; une piste de looper prend la couleur de sa voie.
DEFAULT_LED = {m: ("green", "off", False) for m in PAD_MODES}
for _modes, _led in (
        ("oneShot playLast loopFX", ("cyan", "off", False)), ("loop", ("cyan", "off", True)),
        ("looper", ("yellow", "off", True)), ("stopAll", ("red", "green", False)),
        ("countIn playTempo rhythmCycle rhythmCue rhythmControl", ("blue", "off", True)),
        ("rhythmFX", ("blue", "off", False)), ("song songCycle", ("magenta", "off", True)),
        ("midiFile", ("magenta", "off", False)),
        ("effect effectCycle fxRackGuitar fxBonusGuitar fxRandomGuitar fxCalibGuitar fxMulti", ("yellow", "off", False)),
        ("voiceEffect voiceFXCycle fxRackVoice fxBonusVoice fxRandomVoice fxCalibVoice effectBypassVoice "
         "fxTransportVoice synthEffect synthFXCycle fxRandomSynth fxBonusSynth fxRackSynth", ("purple", "off", False)),
        ("drumsEffect drumsFXCycle fxRandomDrums fxBonusDrums fxRackDrums pedalCycle pedalPreset pedalSwitch freeze "
         "boost autoSolo wahToggle fxMidi effectBypass fxTransport", ("orange", "off", False)),
        ("doubleGuitar", ("red", "off", False)),
        ("levelLoud", ("orange", "orange", False)), ("levelQuiet", ("blue", "blue", False))):
    for _m in _modes.split():
        DEFAULT_LED[_m] = _led
LOOPER_LED = {"instrument": "yellow", "voice": "purple", "synth": "amber", "drums": "orange", "both": "white",
              "midi": "magenta"}

# Outils prêts à poser (la liste « Ajouter ces outils » de l'app) : type, voie, réglages, nom d'usine (fr).
TOOLS = {
    "metronome": ("playTempo", None, {"tempoConfig": {}}, "Métronome"),
    "rhythm": ("playTempo", None, {"tempoConfig": {"usesRhythm": True}}, "Rythme"),
    "tapTempo": ("setTempo", None, {}, "Tap tempo"),
    "countIn": ("countIn", None, {}, "Décompte"),
    "backing": ("song", None, {}, "Accompagnement"),
    "rhythmCycle": ("rhythmCycle", None, {}, "Cycle de rythmes"),
    "backingCycle": ("songCycle", None, {}, "Cycle d'accomp."),
    "loopGuitar": ("looper", "instrument", {}, "Loop guitare"),
    "loopVoice": ("looper", "voice", {}, "Loop voix"),
    "overdub": ("overdub", None, {}, "Overdub"),
    "undoLoop": ("undo", "instrument", {}, "Annuler"),
    "loopMenu": ("loopFunctionMenu", "instrument", {}, "Menu boucles"),
    "sample": ("oneShot", None, {}, "Son"),
    "fxCurrent": ("fxRackGuitar", None, {}, "Effet du rack"),
    "fxPick": ("effect", None, {}, "Effet"),
    "fxCycle": ("effectCycle", None, {}, "Cycle d'effets"),
    "fxRandom": ("fxRandomGuitar", None, {}, "Effet au hasard"),
    "fxBonus": ("fxBonusGuitar", None, {}, "Bonus FX"),
    "fxBypass": ("effectBypass", None, {}, "Bypass"),
    "fxTransport": ("fxTransport", None, {"fxAction": "cycle"}, "MUTE / BYPASS / FX"),
    "wah": ("wahToggle", None, {}, "Wah"),
    "fxMidi": ("fxMidi", None, {}, "Guitare → instrument"),
    "freeze": ("freeze", None, {}, "Freeze"),
    "autoSolo": ("autoSolo", None, {}, "Auto solo"),
    "boost": ("boost", None, {}, "Boost"),
    "pedalCycle": ("pedalCycle", None, {}, "Cycle pédale"),
    "pedalSwitch": ("pedalSwitch", None, {}, "Pédale on / off"),
    "voiceCurrent": ("fxRackVoice", None, {}, "Effet voix du rack"),
    "voicePick": ("voiceEffect", None, {}, "Effet voix"),
    "voiceCycle": ("voiceFXCycle", None, {}, "Cycle voix"),
    "voiceRandom": ("fxRandomVoice", None, {}, "Voix au hasard"),
    "synthCurrent": ("fxRackSynth", None, {}, "Effet synthé du rack"),
    "synthPick": ("synthEffect", None, {}, "Effet synthé"),
    "synthRandom": ("fxRandomSynth", None, {}, "Synthé au hasard"),
    "drumsCycle": ("drumsFXCycle", None, {}, "Cycle batterie"),
    "volInstrument": ("volumeInstrument", None, {}, "Volume instrument"),
    "volLooper": ("volumeLooper", None, {}, "Volume boucles"),
    "volBacking": ("volumeBacking", None, {}, "Volume accomp."),
    "record": ("studioRecord", None, {}, "Enregistrer"),
    "stopAll": ("stopAll", None, {}, "Tout arrêter"),
    "faceB": ("faceB", None, {}, "Face B"),
    "nextSong": ("nextSong", None, {}, "Morceau suivant"),
    "tuner": ("tuner", None, {}, "Accordeur"),
}

# « Loop maître » : un type à part dans l'app, une piste de looper qui donne le tempo dans le fichier.
MASTER_LOOP = "masterLoop"

LOOP_FUNCTIONS = ["reverse", "doubleLength", "halfLength", "halfSpeed", "doubleSpeed", "bounce", "peel",
                  "clear", "transposeUp", "transposeDown", "transposeReset", "fade", "mute", "solo", "once",
                  "play", "historyPrev", "historyNext"]
DEFAULT_LOOP_MENU = ["play", "mute", "solo", "fade", "reverse", "doubleLength", "halfLength", "halfSpeed",
                     "doubleSpeed", "peel", "bounce", "clear"]
RECORD_START = ["immediate", "beatSixteenth", "beatEighth", "nextSixteenth", "nextEighth", "nextBeat",
                "nextHalfBar", "nextBar", "bars2", "bars4", "bars8", "bars16", "cycle"]
TEMPO_LAUNCH = ["immediate", "nextBar", "cycle", "bars2", "bars4", "bars8"]
TAP_TIMING = ["immediate", "nextBeat", "beats2", "nextBar", "cycle"]
LOOP_ACTIONS = ["none", "looper", "overdub", "undo"] + LOOP_FUNCTIONS
NUDGE = ["none", "down", "up", "reset"]
GESTURE = ["none", "short", "long", "double"]
BLINK = ["halfBeat", "beat", "bar", "cycle", "slow", "medium", "fast"]
BLINK_ALL = BLINK + ["beats2", "beats3", "beats4", "bars2", "bars3", "bars4", "cycle2", "cycle4", "veryFast", "rare"]
LYRICS = ["none", "toggle", "restart", "next", "previous", "prevLyrics", "nextLyrics"]
EXTRA_PLAY = ["stop", "mute", "lastBars", "lastBarRepeat", "firstBars", "firstBarRepeat"]
RAMP_LENGTHS = ["bars1", "bars2", "bars3", "bars4", "bars6", "bars8"] + [f"pattern{2 ** i}" for i in range(9)]
# Une valeur inconnue de ces réglages-ci fait REFUSER tout le soundboard à l'import…
STRICT_ENUMS = {
    "fxAction": ["silence", "bypass", "fx", "toggleSilenceFX", "toggleSilenceBypass", "toggleBypassFX", "cycle"],
    "outputBus": ["main", "monitor", "loopsGuitar", "loopsVoice"],
    "tempoLaunch": TEMPO_LAUNCH, "tempoStop": TEMPO_LAUNCH,
    "tempoEndMode": ["normal", "break", "end"],
    "recordStart": RECORD_START, "playStart": RECORD_START,
    "recClickMode": ["off", "preroll", "during"],
    "nudgeShortAction": NUDGE, "nudgeDoubleAction": NUDGE, "nudgeLongAction": NUDGE,
    "ledProgress": ["off", "gradient", "gradientPulse", "gradientFadeOut", "gradientFadeIn", "perBar",
                    "perBarPulse", "perBeat", "perBeatPulse"],
    "tempoIntroStyle": ["count", "toms", "cymbals"],
    "tempoLaunchHit": ["crash", "ride", "openHat", "clap", "cowbell", "tom"],
    "loopFunction": LOOP_FUNCTIONS,
    "loopFunctionTarget": ["active", "pick", "pad", "all"],
    "loopLongPress": ["clear", "peel", "undo", "overdub"],
    "loopShortAction": LOOP_ACTIONS, "loopDoubleAction": LOOP_ACTIONS, "loopLongAction": LOOP_ACTIONS,
    "faceGesture": ["toggle", "shortLong"],
    "cycleNextGesture": GESTURE, "cyclePrevGesture": GESTURE, "cycleOffGesture": GESTURE,
    "tapLaunchTiming": TAP_TIMING, "tapVoiceTiming": TAP_TIMING,
    "tempoUpdateTiming": ["immediate", "nextBeat", "beats2", "nextBar", "bars2", "bars4", "cycle"],
    "countInStyle": ["bar", "twoBars", "rock"],
}
# … et de ceux-là, remettre la valeur d'usine (l'app les lit avec tolérance).
ENUMS = dict(STRICT_ENUMS)
ENUMS.update({
    "loopLane": LANES[:5],
    "ledBlinkRate": BLINK, "ledBlinkRateOn": BLINK_ALL, "ledBlinkRateIdle": BLINK_ALL,
    "recClickWhen": ["always", "ifNoTempo"],
    "loopFreeRound": ["bar", "twoBars", "pattern"],
    "tempoStopExtra": ["patterns2", "patterns4", "patterns8", "loopEnd"],
    "countInThen": ["nothing", "launchAll", "pads"],
    "lyricsShortAction": LYRICS, "lyricsDoubleAction": LYRICS, "lyricsLongAction": LYRICS,
    "extraLoops": EXTRA_PLAY, "extraRhythm": EXTRA_PLAY,
    "extraLoopsResume": ["restart", "resume", "stop"], "extraRhythmResume": ["restart", "resume"],
    "tempoRampLength": RAMP_LENGTHS,
    "tempoRampCurve": ["linear", "easeIn", "easeOut", "sCurve", "lateSudden", "earlySudden"],
    "tempoRampPlace": ["after", "around", "before"],
    "tempoRampGrain": ["bar", "beat", "smooth"],
    "tempoRampStart": ["nextBar", "halfPattern", "pattern", "launch", "toHalfPattern", "toPattern"],
    "tempoRampEnd": ["length", "halfPattern", "pattern"],
    "freezeScope": ["voice"],
})
CLICK_VOICES = ["classic", "woodblock", "digital", "hihat", "sticks", "crossStick", "clave"]
KITS = ["gs", "tr808", "tr909", "analog", "acoustic", "percussion"]
DRUM_PARTS = {"kick": 1, "snare": 2, "hat": 4, "cymbals": 8, "toms": 16, "others": 32}
FX_TOGGLES = ["reverb", "delay", "mod", "comp", "electro", "eq", "gate", "voice"]
GS_VOICES = _table("""
leadsaw|Lead synthé (dent de scie); leadsquare|Lead synthé (carré); organ|Orgue; church|Orgue d'église; pad|Nappe;
strings|Cordes; synstrings|Cordes synthétiques; choir|Chœur; piano|Piano; epiano|Piano électrique; vibes|Vibraphone;
brass|Cuivres; trumpet|Trompette; trombone|Trombone; tuba|Tuba; sax|Saxophone; tenorsax|Saxo ténor; flute|Flûte;
bass|Basse; pluck|Cordes pincées; drums|Batterie; perc|Percussions
""")
GS_CHORDS = _table("""
single|Note simple; octave|Octave; power|Quinte (power chord); major|Majeur; minor|Mineur; dom7|Septième (7);
min7|Mineur 7; maj7|Majeur 7; sus4|Sus4; sus2|Sus2; add9|Add9; six|Sixte (6); min6|Mineur 6; dom9|Neuvième (9);
min9|Mineur 9; sus7|7sus4; dim|Diminué; dim7|Diminué 7; halfDim|Demi-diminué (m7♭5); aug|Augmenté
""")
SOLO_STYLES = _table("""
simple|Simpliste; melodic|Mélodique; riffs|Riffs; gimmick|Gimmick; pro|Solo pro; hero|Guitar hero; extreme|Extrême;
rock|Rock; hardRock|Hard rock; metal|Metal; punk|Punk; blues|Blues; arpQuarter|Mini arpège · noires;
arpEighth|Mini arpège · croches; arpSixteenth|Mini arpège · doubles croches
""")
SOLO_SCALES = _table("""
chromatic|Chromatique; major|Majeure; minor|Mineure; penta|Pentatonique mineure; power|Quintes et octaves;
octaves|Octaves; pentaMajor|Pentatonique majeure; blues|Blues; dorian|Dorien; mixolydian|Mixolydien;
harmMinor|Mineure harmonique; arpMajor|Arpège majeur; arpMinor|Arpège mineur; wholeTone|Par tons
""")
SOLO_STYLE_SCALE = {"metal": "minor", "blues": "blues"}    # gamme proposée par l'app (les autres : penta mineure)
COMMANDS = _table("""
none|Libre; tuner|Accordeur; prevSong|Morceau précédent; nextSong|Morceau suivant; prevBoard|Soundboard précédent;
nextBoard|Soundboard suivant; record|Enregistrement; lyrics|Paroles; metronome|Métronome; stopAll|Tout arrêter /
relancer; close|Fermer; faceB|Face A ⇄ B; prevLyrics|Paroles précédentes; nextLyrics|Paroles suivantes
""")
CUE_ACTIONS = _table("""
fill|Break; pause|Pause puis reprise; variante|Variante; refrain|Refrain; light|Allégée; base|Retour au couplet;
toggleChorus|Bascule entre deux versions; end|Fin; fillEnd|Break + coup final; stop|Arrêt simple
""")
CTL_ACTIONS = _table("""
none|Rien; fill|Break; fill2|Break 2; pause|Pause / reprise; end|Fin; variante|Version : variante;
refrain|Version : refrain; light|Version : allégée; base|Version : retour au couplet
""")
MOMENTS = _table("nextBar|prochaine mesure; bars2|fin des 2 mesures; bars4|fin des 4 mesures; "
                 "bars8|fin des 8 mesures; cycle|fin du pattern")
END_STYLES = ["plain", "fill", "theEnd", "fill2"]
SIGNATURES = ["2/4", "3/4", "4/4", "5/4", "7/4", "6/8", "7/8", "9/8", "12/8"]
LOOPER_MODES = ["multi", "sync", "song", "band", "free"]
FACE_SWITCH = ["stopAll", "keepBlinking", "transfer"]
FACE_GHOST = ["playAlong", "stop", "takeOver"]
AUDIO_EXT = {"wav", "aif", "aiff", "caf", "mp3", "m4a"}
# Rubriques de la bibliothèque telles que l'app les affiche (onglets « Sons » et « Boucles »).
SAMPLE_CATS = {"djFX": "DJ / Transitions", "intro": "Intro groupe", "animation": "Animation / Jeux",
               "cartoon": "Cartoon / FX", "ambiance": "Ambiance"}
LOOP_CATS = {"house": "House", "techno": "Techno", "hiphop": "Hip-hop", "trap": "Trap", "rockpop": "Rock / Pop",
             "funkdisco": "Funk / Disco", "latin": "Latin / World", "electro": "Électro / EDM",
             "dnb": "Drum & bass", "percussion": "Percussions"}
# Ce qui tient la GRILLE tempo du soundboard (une boucle « au pattern » attend alors la frontière de pattern).
GRID_MODES = {"playTempo", "song", "rhythmCycle", "songCycle", "looper"}
TEMPO_VOICE_MODES = {"playTempo", "setTempo", "rhythmCycle"}
# Où « Retour perso » et les lignes FX ont un effet (clic, rythmes et accompagnements ont leur propre ligne).
BUS_MONITOR_MODES = {"oneShot", "playLast", "midiFile", "song", "playTempo", "rhythmCycle", "songCycle", "setTempo"}
BUS_LANE_MODES = {"oneShot", "playLast", "midiFile", "loop", "looper", "recordToggle", "holdRecord"}


def norm_txt(s):
    """Comparaison tolérante : casse, espaces, séparateurs › > / ."""
    s = str(s).lower().replace("›", ">").replace("»", ">")
    return re.sub(r"\s+", " ", s).strip()


def plain(s):
    """Sans accents ni casse (recherche d'un nom affiché)."""
    s = unicodedata.normalize("NFD", norm_txt(s).replace("’", "'"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def pick(table, v, where, what, listing):
    """Un id de `table`, donné par son id ou par son nom affiché."""
    if isinstance(v, str):
        if v in table:
            return v
        hits = [k for k, n in table.items() if plain(n) == plain(v)]
        if len(hits) == 1:
            return hits[0]
        near = [k for k, n in table.items() if plain(v) and (plain(v) in plain(n) or plain(v) in k.lower())][:5]
        raise Fail(f"{where} : {what} {v!r} inconnu(e)" + (f" — proches : {', '.join(near)}" if near else "")
                   + f" (voir --list {listing})")
    raise Fail(f"{where} : {what} : texte attendu")

def library_index(catalog):
    """« Rubrique › Nom » (texte affiché) → (onglet, entrée). Les ids et les noms seuls sont acceptés aussi."""
    idx, by_name = {}, {}
    for tab, key, cats in (("samples", "librarySamples", SAMPLE_CATS), ("loops", "libraryLoops", LOOP_CATS)):
        for e in (catalog or {}).get(key, []):
            label = f"{cats.get(e['cat'], e['cat'])} › {e['name']}"
            idx[norm_txt(label.replace("›", ">"))] = (tab, e, label)
            idx[norm_txt(e["id"])] = (tab, e, label)
            by_name.setdefault(norm_txt(e["name"]), []).append((tab, e, label))
    for n, lst in by_name.items():
        if len(lst) == 1:
            idx.setdefault(n, lst[0])
    return idx


# Types des réglages bruts (clés EXACTES du format). "uuid" : référence "@slot" acceptée.
B, I, D, S = "bool", "int", "double", "string"
SETTINGS = {
    "label": S, "notes": S, "colorHex": S, "iconName": S, "clipTitle": S, "triggerKey": S, "showToast": B,
    "velocitySensitive": B, "loopSyncBars": I, "loopSyncCycles": I, "recLengthBars": I, "songPresetID": "uuid",
    "fxPresetID": S, "fxOnInput": B, "fxOnPads": B, "fxPadTargets": ["uuid"], "fxCapo": I, "fxBonus": [S],
    "fxCycle": [S], "randomCats": [S],
    "gsVoice": S, "gsVariation": I, "gsSnap": S, "gsChord": S, "gsHoldChord": S, "gsHoldTranspose": I, "gsPerString": B,
    "gsStringChords": [S], "gsStringVoices": [S], "gsStringTransposes": [I], "gsStringPairs": B,
    "gsLevelDb": D, "gsTranspose": I, "gsSensitivity": D, "gsSustain": D, "gsAttackLevel": D,
    "gsAutoLevels": B, "gsBend": B, "gsRetrigger": D, "gsStickyStrings": B, "gsSolo": B, "gsRhythm": B,
    "gsArpSync": I, "autoSolo": "autoSolo", "freezeFollowsPedals": B,
    "pedalCyclePedal": I, "pedalCycleApplyNow": B, "pedalSwitchWhich": I,
    "retriggerOnClick": B, "holdRepeat": B, "tempoFollow": B, "tempoRefBPM": D, "tempoKeepPitch": B,
    "inPhase": B, "inPhaseLink": "uuid", "fadeInSeconds": D, "fadeOutSeconds": D,
    "loopTempoFollow": B, "looperOverdub": B, "receiveFromREC": B, "receiveAutoplay": B, "loopOnce": B,
    "loopHoldAfterRec": B, "loopKeepPhrasePlace": B, "loopPickup": B, "loopPickupEveryCycle": B,
    "loopStartShift": I, "loopStartShiftBars": B, "recCountdownVisual": B, "recClickPair": I,
    "relaunchBars": I, "tempoAdaptMetronome": B, "tempoAdaptAccompaniment": B, "tempoAdaptLoops": B,
    "volume": D, "pan": D, "exclusive": B, "fxLane": I, "outForcedPair": I, "cycleMaster": B,
    "masterBars": I, "tempoLayered": B, "playCount": I, "loopPlayback": B, "autoPlayAfterRecord": B,
    "monitorWhileRecording": B, "recPrerollBars": I, "recSourceInput": B, "recSourcePads": ["uuid"],
    "prepOnIdle": B, "recOnLaunch": B, "midiApplyTempo": B, "stopAllCutsInputs": B, "tunerChannel": I,
    "nudgeStep": I, "nudgeInverted": B, "nudgeDoubleDelay": D, "ledOnColor": "led", "ledOffColor": "led",
    "ledBlink": B, "ledBlinkIdle": B, "locked": B, "tempoIntro": B, "loopTranspose": I, "loopFeedback": D,
    "loopMuted": B, "loopReversed": B, "loopFunctionPadID": "uuid", "loopFadeSeconds": D,
    "loopBounceKeepSources": B, "loopMenuFunctions": [S], "loopAutoOverdub": B, "tapSoundElement": I,
    "tapSoundKit": I, "tapCount": I, "tapLaunchPadID": "uuid", "tapLaunchOnlyWhenStopped": B,
    "tapVoiceEnabled": B, "tapVoiceOnlyWhenStopped": B, "countInStart": B, "countInDuringPlayback": B,
    "countInLaunchPadIDs": ["uuid"], "fixedBPM": D, "fixedBPM2": D, "fixedBPM3": D, "fixedBPM4": D,
    "adoptRhythmTempo": B, "rhythmFixedBPM": D, "cycleTempos": [D], "cycleRamps": [S],
    "navBar": I, "extraBars": I, "extraBeats": D, "extraBarHold": B, "extraBarDouble": B, "controllerCommands": [S],
    "rhythmCueSteps": "cueSteps", "rhythmCueTarget": "uuid", "rhythmCtlShort": "ctl", "rhythmCtlDouble": "ctl",
    "rhythmCtlLong": "ctl", "tempoConfig": "tempoConfig", "midiBinding": "midi", "fxMulti": "fxMulti",
}
for _k in ENUMS:
    SETTINGS[_k] = "enum"
BOUNDS = {
    "volume": (0, 2), "pan": (-1, 1), "loopSyncBars": (1, 256), "loopSyncCycles": (1, 64), "pedalCyclePedal": (0, 1),
    "pedalSwitchWhich": (0, 2), "navBar": (1, 64), "extraBars": (0, 8), "extraBeats": (-15.5, 15.5), "tunerChannel": (0, 63),
    "loopStartShift": (-3, 3), "fadeInSeconds": (0, 60), "fadeOutSeconds": (0, 60), "gsVariation": (0, 64),
    "gsArpSync": (0, 1), "fixedBPM": (40, 300), "fixedBPM2": (40, 300), "fixedBPM3": (40, 300),
    "fixedBPM4": (40, 300), "rhythmFixedBPM": (40, 300), "masterBars": (1, 256),
}
CHOICES = {"gsVoice": GS_VOICES, "gsChord": GS_CHORDS, "gsHoldChord": GS_CHORDS, "gsStringChords": GS_CHORDS,
           "gsStringVoices": GS_VOICES, "fxBonus": FX_TOGGLES, "loopMenuFunctions": LOOP_FUNCTIONS,
           "controllerCommands": COMMANDS,
           "gsSnap": ["off", "bar", "beats2", "beat", "half", "third", "quarter", "sixth", "eighth"]}
NOT_SETTABLE = {"id", "mode", "ledScheme", "midiLoop", "clipFile", "prevClipFile", "prevClipTitle", "prevTempoRefBPM",
                "clipTrimFile", "clipTrimStart", "clipTrimEnd", "clipLoopStart", "clipLoopStartFile", "clipKey",
                "clipKeyFile", "clipKeyManual", "loopFile", "loopFileLayers", "loopFileRefBPM", "prevLoopFile",
                "prevLoopFileLayers", "prevLoopFileRefBPM", "loopPickupFile", "loopPickupFor", "capturedRecGen",
                "fxPedals", "midiMute"}

NS = uuid.UUID("6f1c2a4e-5b7d-4e8f-9a01-50d0b0a4d5e1")


class Fail(Exception):
    pass


def load_catalog():
    p = os.path.join(HERE, "catalog.json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def copy_json(v):
    return json.loads(json.dumps(v))


# Un pad neuf, toutes clés écrites comme l'app (une clé absente ne vaut pas toujours sa valeur d'usine à la relecture).
PAD_DEFAULTS = json.loads("""
{"adoptRhythmTempo": false, "autoPlayAfterRecord": true, "autoSolo": {"beatsPerBar": 4, "bend": 0.5, "energy":
0.6, "glideMs": 0, "harmonics": true, "landing": 1, "longPressLevels": true, "midiOctave": 0, "midiVariation":
0, "midiVoice": "leadsaw", "role": 0, "scale": 3, "shuffle": 0, "sound": 0, "style": 1, "vibrato": 0.5},
"clipKey": -1, "clipKeyManual": false, "clipLoopStart": 0, "clipTrimEnd": 0, "clipTrimStart": 0,
"controllerCommands": [], "countInDuringPlayback": false, "countInLaunchPadIDs": [], "countInStart": false,
"countInStyle": "bar", "countInThen": "nothing", "cycleMaster": false, "cycleNextGesture": "short",
"cycleOffGesture": "long", "cyclePrevGesture": "double", "cycleRamps": [], "cycleTempos": [], "exclusive":
false, "extraBarDouble": true, "extraBarHold": true, "extraBars": 4, "extraLoops": "lastBars",
"extraLoopsResume": "restart", "extraRhythm": "lastBars", "extraRhythmResume": "restart", "faceGesture":
"toggle", "freezeFollowsPedals": false, "fxAction": "toggleSilenceFX", "fxBonus": ["reverb", "delay"],
"fxCycle": [], "fxMulti": [], "fxOnInput": false, "fxOnPads": false, "fxPadTargets": [], "gsAttackLevel": 0,
"gsAutoLevels": true, "gsBend": false, "gsChord": "major", "gsHoldTranspose": 0, "gsLevelDb": 0, "gsPerString":
false, "gsRetrigger": 0.5, "gsRhythm": false, "gsSensitivity": 0.6, "gsSnap": "off", "gsSolo": false, "gsStickyStrings": false,
"gsStringChords": [], "gsStringPairs": false, "gsStringTransposes": [], "gsStringVoices": [], "gsSustain": 0.7,
"gsTranspose": 0, "gsVariation": 0, "gsVoice": "piano", "holdRepeat": true, "inPhase": false, "ledBlinkIdle":
false, "ledBlinkRate": "beat", "ledProgress": "off", "ledScheme": 2, "locked": false, "loopAutoOverdub": false,
"loopBounceKeepSources": true, "loopDoubleAction": "none", "looperOverdub": false, "loopFadeSeconds": 2,
"loopFeedback": 1, "loopFunction": "reverse", "loopFunctionTarget": "active", "loopHoldAfterRec": false,
"loopKeepPhrasePlace": false, "loopLane": "instrument", "loopLongAction": "clear", "loopLongPress": "clear",
"loopMuted": false, "loopOnce": false, "loopPickup": false, "loopPickupEveryCycle": false, "loopPlayback":
false, "loopReversed": false, "loopShortAction": "looper", "loopStartShift": 0, "loopStartShiftBars": false,
"loopTempoFollow": true, "loopTranspose": 0, "lyricsDoubleAction": "next", "lyricsLongAction": "restart",
"lyricsShortAction": "toggle", "masterBars": 4, "midiApplyTempo": false, "midiLoop": false,
"monitorWhileRecording": false, "navBar": 1, "nudgeDoubleAction": "none", "nudgeDoubleDelay": 0.25,
"nudgeInverted": false, "nudgeLongAction": "down", "nudgeShortAction": "up", "nudgeStep": 5, "outputBus":
"main", "pan": 0, "pedalCycleApplyNow": false, "pedalCyclePedal": 0, "pedalSwitchWhich": 0, "playCount": 0,
"playStart": "immediate", "recClickMode": "during", "recClickWhen": "ifNoTempo", "recCountdownVisual": false,
"receiveAutoplay": true, "receiveFromREC": false, "recordStart": "immediate", "recSourceInput": true,
"recSourcePads": [], "retriggerOnClick": false, "rhythmCtlDouble": {"action": "pause", "at": "nextBar",
"cymbal": false, "endStyle": "fill", "resumeAt": "nextBar", "resumeCymbal": true}, "rhythmCtlLong": {"action":
"end", "at": "cycle", "cymbal": true, "endStyle": "fill", "resumeAt": "nextBar", "resumeCymbal": true},
"rhythmCtlShort": {"action": "fill", "at": "cycle", "cymbal": true, "endStyle": "fill", "resumeAt": "nextBar",
"resumeCymbal": true}, "rhythmCueSteps": [{"action": "fill", "at": "cycle", "blink": true, "pauseHit": true,
"resumeAt": "cycle", "resumeHit": true, "toggleA": "base", "toggleB": "refrain"}, {"action": "end", "at":
"cycle", "blink": true, "pauseHit": true, "resumeAt": "cycle", "resumeHit": true, "toggleA": "base", "toggleB":
"refrain"}], "showToast": true, "stopAllCutsInputs": false, "tapCount": 4, "tapLaunchOnlyWhenStopped": false,
"tapLaunchTiming": "nextBeat", "tapSoundKit": 0, "tapVoiceEnabled": false, "tapVoiceOnlyWhenStopped": false,
"tapVoiceTiming": "nextBeat", "tempoAdaptAccompaniment": true, "tempoAdaptLoops": false, "tempoAdaptMetronome":
true, "tempoEndMode": "normal", "tempoFollow": false, "tempoIntro": false, "tempoIntroStyle": "count",
"tempoKeepPitch": true, "tempoLaunch": "immediate", "tempoLayered": false, "tempoRampCurve": "linear",
"tempoRampEnd": "length", "tempoRampGrain": "smooth", "tempoRampPlace": "after", "tempoRampStart": "nextBar",
"tempoStop": "immediate", "tempoUpdateTiming": "immediate", "velocitySensitive": false, "volume": 1,
"loopMenuFunctions": []}
""")

def base_pad(pid, mode):
    """Un pad neuf de ce type : valeurs et LED d'usine."""
    on, off, blink = DEFAULT_LED[mode]
    p = copy_json(PAD_DEFAULTS)
    p.update({"id": pid, "mode": mode, "label": "", "ledOnColor": LED[on], "ledOffColor": LED[off], "ledBlink": blink})
    return p


def led_value(v, where):
    if isinstance(v, bool):
        raise Fail(f"{where} : couleur de LED attendue, pas {v!r}")
    if isinstance(v, int):
        if 0 <= v <= 10:
            return v
        raise Fail(f"{where} : couleur de LED {v} hors de 0…10")
    if isinstance(v, str):
        k = LED_FR.get(v.strip().lower(), v.strip().lower())
        if k in LED:
            return LED[k]
    raise Fail(f"{where} : couleur de LED inconnue {v!r} (couleurs : {', '.join(LED)})")


def number(v, lo, hi, where, integer=False):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or (integer and int(v) != v):
        raise Fail(f"{where} : nombre{' entier' if integer else ''} attendu")
    if not lo <= v <= hi:
        raise Fail(f"{where} : {v:g} hors de {lo:g}…{hi:g}")
    return int(v) if integer else float(v)


def one_of(v, values, where):
    if not isinstance(v, str) or v not in values:
        raise Fail(f"{where} : valeur {v!r} inconnue (attendu : {', '.join(values)})")
    return v


def tempo_config(v, where):
    if not isinstance(v, dict):
        raise Fail(f"{where} : tempoConfig doit être un objet")
    out = {"usesRhythm": False, "clickVoiceRaw": "classic", "subdivision": 1, "swing": 0.0, "kitRaw": "gs"}
    for k, x in v.items():
        w = f"{where} · {k}"
        if k == "usesRhythm":
            out[k] = coerce(k, B, x, where, None)
        elif k == "clickVoiceRaw":
            out[k] = one_of(x, CLICK_VOICES, f"{where} · timbre de clic")
        elif k == "kitRaw":
            out[k] = one_of(x, KITS, f"{where} · kit")
        elif k == "subdivision":
            out[k] = number(x, 1, 4, w, True)
        elif k == "swing":
            out[k] = number(x, 0, 0.6, w)
        elif k == "clickPatternPerBeat":
            out[k] = number(x, 1, 16, w, True)
        elif k == "mutedParts":
            out[k] = number(x, 0, 63, w, True)
        elif k in ("clickPatternSteps", "clickStepNotes"):
            if not isinstance(x, list):
                raise Fail(f"{w} : liste de nombres attendue")
            out[k] = [number(i, 0, 127, w, True) for i in x][:64]
        elif k == "themeID":
            out[k] = str(x)
        elif k == "partFXID":
            out[k] = pick(RHYTHM_FX, x, w, "recette", "rhythmfx")
        else:
            raise Fail(f"{where} : clé de tempoConfig inconnue {k!r}")
    return out


def action_at(v, actions, where):
    """« fill@cycle » ou {"action": "fill", "at": "cycle", …} → objet."""
    if isinstance(v, str):
        a, _, at = v.partition("@")
        v = {"action": a.strip()}
        if at:
            v["at"] = at.strip()
    if not isinstance(v, dict) or "action" not in v:
        raise Fail(f"{where} : \"action@moment\" (ex. \"fill@cycle\") ou objet {{\"action\", \"at\"}} attendu")
    out = dict(v)
    out["action"] = pick(actions, v["action"], where, "action", "gestures")
    for k in ("at", "resumeAt"):
        if k in v:
            out[k] = one_of(v[k], list(MOMENTS), f"{where} · {k}")
    return out


def cue_step(v, where):
    v = action_at(v, CUE_ACTIONS, where)
    out = {"action": "fill", "at": "cycle", "blink": True, "pauseHit": True, "resumeAt": "cycle", "resumeHit": True,
           "toggleA": "base", "toggleB": "refrain"}
    for k, x in v.items():
        if k in ("blink", "pauseHit", "resumeHit"):
            x = coerce(k, B, x, where, None)
        elif k in ("toggleA", "toggleB"):
            x = one_of(x, ["base", "variante", "refrain", "light"], f"{where} · {k}")
        elif k == "led":
            x = led_value(x, f"{where} · led")
        elif k not in out:
            raise Fail(f"{where} : clé inconnue {k!r}")
        out[k] = x
    return out


def ctl_gesture(v, where):
    v = action_at("none" if v is None else v, CTL_ACTIONS, where)
    a = v["action"]
    out = {"action": a, "at": "nextBar" if a == "pause" else "cycle", "cymbal": a != "pause", "endStyle": "fill",
           "resumeAt": "nextBar", "resumeCymbal": True}
    for k, x in v.items():
        if k in ("cymbal", "resumeCymbal"):
            x = coerce(k, B, x, where, None)
        elif k == "endStyle":
            x = one_of(x, END_STYLES, f"{where} · endStyle")
        elif k not in out:
            raise Fail(f"{where} : clé inconnue {k!r}")
        out[k] = x
    return out


def auto_solo(v, where):
    """Réglages d'un pad « Auto solo », par noms (style, gamme, instrument) ou valeurs."""
    if not isinstance(v, dict):
        raise Fail(f"{where} : objet attendu (ex. {{\"style\": \"blues\"}})")
    out = copy_json(PAD_DEFAULTS["autoSolo"])
    styles, scales = list(SOLO_STYLES), list(SOLO_SCALES)
    ranks = {"role": ["energy", "speed", "density", "range", "phrase"], "landing": ["root", "rootFifth", "rootFifthThird"],
             "sound": ["freeze", "midi"], "shuffle": ["auto", "straight", "swing"]}
    if isinstance(v.get("style"), str):
        st = pick(SOLO_STYLES, v["style"], f"{where} · style", "type de solo", "gestures")
        out["scale"] = scales.index(SOLO_STYLE_SCALE.get(st, "penta"))
    for k, x in v.items():
        w = f"{where} · {k}"
        if k == "style":
            out[k] = styles.index(pick(SOLO_STYLES, x, w, "type de solo", "gestures")) if isinstance(x, str) \
                else number(x, 0, len(styles) - 1, w, True)
        elif k == "scale":
            out[k] = scales.index(pick(SOLO_SCALES, x, w, "gamme", "gestures")) if isinstance(x, str) \
                else number(x, 0, len(scales) - 1, w, True)
        elif k in ranks:
            out[k] = ranks[k].index(one_of(x, ranks[k], w)) if isinstance(x, str) \
                else number(x, 0, len(ranks[k]) - 1, w, True)
        elif k in ("bend", "energy", "vibrato"):
            out[k] = number(x, 0, 1, w)
        elif k == "glideMs":
            out[k] = number(x, 0, 300, w)
        elif k == "beatsPerBar":
            out[k] = number(x, 2, 7, w, True)
        elif k in ("harmonics", "longPressLevels"):
            out[k] = coerce(k, B, x, where, None)
        elif k in ("instrument", "midiVoice"):
            voice = pick(GS_VOICES, x, w, "instrument", "instruments")
            if voice in ("drums", "perc"):
                raise Fail(f"{w} : un solo ne se joue pas sur {voice!r}")
            out["midiVoice"], out["sound"] = voice, 1
        elif k == "midiVariation":
            out[k] = number(x, 0, 64, w, True)
        elif k == "midiOctave":
            out[k] = number(x, -2, 2, w, True)
        else:
            raise Fail(f"{where} : clé inconnue {k!r}")
    return out


def coerce(key, kind, v, where, resolve):
    w = f"{where} · {key}"
    if kind == "enum":
        return one_of(v, ENUMS[key], w)
    if kind == B:
        if not isinstance(v, bool):
            raise Fail(f"{w} : vrai/faux attendu")
        return v
    if kind in (I, D):
        lo, hi = BOUNDS.get(key, (-1e9, 1e9))
        return number(v, lo, hi, w, kind == I)
    if kind == S:
        if not isinstance(v, str):
            raise Fail(f"{w} : texte attendu")
        return one_of(v, list(CHOICES[key]), w) if key in CHOICES else v
    if kind == "led":
        return led_value(v, w)
    if kind == "uuid":
        return resolve(v, w)
    if kind == "tempoConfig":
        return tempo_config(v, w)
    if kind == "autoSolo":
        return auto_solo(v, w)
    if kind == "ctl":
        return ctl_gesture(v, w)
    if kind == "cueSteps":
        if not isinstance(v, list) or not 1 <= len(v) <= 6:
            raise Fail(f"{w} : 1 à 6 étapes")
        return [cue_step(x, f"{w}[{j + 1}]") for j, x in enumerate(v)]
    if kind == "midi":
        if not isinstance(v, dict) or v.get("kind") not in ("note", "cc"):
            raise Fail(f"{w} : attendu {{\"kind\": \"note\"|\"cc\", \"number\": 0…127}}")
        return {"kind": v["kind"], "number": number(v.get("number"), 0, 127, w, True)}
    if kind == "fxMulti":
        if not isinstance(v, list):
            raise Fail(f"{w} : liste de variations attendue (plus simple : la clé \"variations\")")
        out = []
        for j, var in enumerate(v):
            if not isinstance(var, dict):
                raise Fail(f"{w}[{j}] : objet attendu")
            pres = var.get("presets", {})
            if not isinstance(pres, dict) or not all(isinstance(a, str) and isinstance(b, str) for a, b in pres.items()):
                raise Fail(f"{w}[{j}].presets : objet {{voie: id de son}} attendu")
            out.append({"id": str(var.get("id") or str(uuid.uuid4()).upper()),
                        "name": str(var.get("name", "")), "presets": pres})
        return out
    if isinstance(kind, list):
        if not isinstance(v, list):
            raise Fail(f"{w} : liste attendue")
        return [coerce(key, kind[0], x, where, resolve) for x in v]
    raise Fail(f"{w} : type interne inconnu")


def tone_wav(spec, where):
    """Petit son de synthèse en WAV 16 bits mono 44,1 kHz (bip, buzzer, top, glissando)."""
    wave_kind = spec.get("wave", "sine")
    if wave_kind not in ("sine", "square", "triangle"):
        raise Fail(f"{where} · tone.wave : sine, square ou triangle")
    f0 = float(spec.get("freq", 880))
    f1 = float(spec.get("endFreq", f0))
    dur = float(spec.get("seconds", 0.4))
    vol = float(spec.get("volume", 0.7))
    rep = int(spec.get("repeat", 1))
    gap = float(spec.get("gap", 0.1))
    if not (20 <= f0 <= 20000 and 20 <= f1 <= 20000 and 0.02 <= dur <= 30 and 0 < vol <= 1 and 1 <= rep <= 32):
        raise Fail(f"{where} · tone : freq 20…20000, seconds 0.02…30, volume 0…1, repeat 1…32")
    sr = 44100
    n = int(dur * sr)
    fade = max(1, int(0.005 * sr))
    one = []
    ph = 0.0
    for i in range(n):
        f = f0 + (f1 - f0) * i / max(1, n - 1)
        ph += 2 * math.pi * f / sr
        if wave_kind == "sine":
            x = math.sin(ph)
        elif wave_kind == "square":
            x = 0.6 if math.sin(ph) >= 0 else -0.6
        else:
            x = 2 / math.pi * math.asin(math.sin(ph))
        env = min(1.0, i / fade, (n - 1 - i) / fade)
        one.append(x * env * vol)
    samples = []
    for r in range(rep):
        samples += one
        if r < rep - 1:
            samples += [0.0] * int(gap * sr)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s)) * 32767)) for s in samples))
    return buf.getvalue()


def slot_index(s, where):
    s = str(s).strip().upper()
    if s in SLOTS:
        return SLOTS.index(s)
    raise Fail(f"{where} : emplacement {s!r} inconnu (1…10, A, Z)")


def norm_pads(pads, where, errors=None):
    """Emplacement → description (None = pad vide). Liste de 12 ou objet {"1": …, "A": …}.
    `errors` : un emplacement inconnu y est noté au lieu d'arrêter la lecture."""
    out = {}
    if pads is None:
        return out
    if isinstance(pads, list):
        if len(pads) > PAD_COUNT:
            raise Fail(f"{where} : {len(pads)} pads pour {PAD_COUNT} emplacements (1…10, A, Z)")
        for i, p in enumerate(pads):
            out[i] = p
    elif isinstance(pads, dict):
        for k, p in pads.items():
            try:
                out[slot_index(k, where)] = p
            except Fail as e:
                if errors is None:
                    raise
                errors.append(str(e))
    else:
        raise Fail(f"{where} : liste ou objet attendu")
    return out


class Collect:
    """`with collect:` — une erreur (Fail) est NOTÉE et le travail continue : toutes les erreurs d'une
    description sortent en une passe."""
    def __init__(self):
        self.errors = []

    def __enter__(self):
        return self

    def __exit__(self, et, e, tb):
        if et is Fail:
            self.errors.append(str(e))
            return True
        return False


def norm_pads_loose(pads):
    """Les descriptions de pads d'une face, sans contrôle (pour un coup d'œil d'ensemble)."""
    if isinstance(pads, list):
        return pads
    if isinstance(pads, dict):
        return list(pads.values())
    return []


GESTURE_KEYS = {   # "gestures" : type de pad → (préfixe du réglage, suffixe, kind)
    "lyrics": "lyrics{}Action", "looper": "loop{}Action", "rhythmControl": "rhythmCtl{}",
    "volumeInstrument": "nudge{}Action", "volumeLooper": "nudge{}Action", "volumeBacking": "nudge{}Action",
    "tempoNudge": "nudge{}Action",
}
PAD_KEYS = {"type", "label", "notes", "lane", "led", "key", "midi", "volume", "pan", "exclusive", "preset", "cycle",
            "groove", "click", "kit", "subdivision", "swing", "mute", "drumFX", "bonus", "action", "onLoops", "targets",
            "file", "tone", "library", "settings", "comment", "fadeIn", "fadeOut", "bars", "patterns", "free",
            "gestures", "categories", "variations", "instrument", "chord", "scope", "solo", "pedal", "bpm", "tempos",
            "then", "steps", "snapshot", "commands", "instant", "silence"}


def pedal_slot(v, where):
    """« cryBaby », « Wah classique », « factory.cryBaby » ou « cryBaby|volumeSwell » (pédale 1|pédale 2)."""
    if not isinstance(v, str):
        raise Fail(f"{where} : réglage de pédale : texte attendu")
    parts = v.split("|")
    if len(parts) > 2 or not any(x.strip() for x in parts):
        raise Fail(f"{where} : réglage de pédale {v!r} : \"réglage\" ou \"pédale 1|pédale 2\"")
    out = []
    for x in parts:
        x = x.strip()
        if x:
            x = "factory." + pick(PEDAL_PRESETS, x[8:] if x.startswith("factory.") else x, where,
                                  "réglage de pédale", "pedals")
        out.append(x)
    return "|".join(out)


def pattern_for(sections):
    """La longueur du pattern (mesures) d'après celles des parties : leur plus grand diviseur commun, ramené à 4 au plus quand ça tombe juste."""
    bars = [s["bars"] for s in sections if isinstance(s, dict) and isinstance(s.get("bars"), (int, float))
            and not isinstance(s["bars"], bool) and int(s["bars"]) == s["bars"] and 1 <= s["bars"] <= 256]
    if not bars:
        return None
    g = 0
    for b in bars:
        g = math.gcd(g, int(b))
    return min(4, int(max(bars))) if g == 1 else 4 if g % 4 == 0 else g


def program_steps(prog, pattern, pad_at, has_face_b, warn):
    """La structure du morceau → le « Programme » de l'app (une ligne = un pattern) et la liste (première ligne, dernière, nom, mesures).
    `pad_at(référence, où)` rend le pad cité."""
    errors = Collect()
    if not isinstance(prog, dict) or not set(prog) <= {"sections", "countIn", "comment"}:
        raise Fail("programme : objet {\"countIn\", \"sections\"} attendu")
    secs = prog.get("sections")
    if not isinstance(secs, list) or not 1 <= len(secs) <= MAX_SECTIONS or not all(isinstance(s, dict) for s in secs):
        raise Fail(f"programme · sections : 1 à {MAX_SECTIONS} parties {{\"name\", \"bars\", \"play\"}}")
    count_in = "bar"
    with errors:
        count_in = one_of(prog.get("countIn", "bar"), PROGRAM_COUNT_IN, "programme · countIn")
    steps, places = {}, []
    playing, state, recorded, just = {}, {}, set(), set()   # pad → rang ; réglages en place ; loopers déjà pris ; pris dans la partie d'avant
    pads, line, seen = {}, 1, []
    uses = {k: any(k in s for s in secs) for k in ("boost", "doubling", "version")}

    def at(n):
        return steps.setdefault(n, {"cycle": n})

    def put(n, key, pid, v):
        at(n).setdefault(key, {})[pid] = v

    def put_once(n, key, v, inside=None):
        """Une valeur qui change quelque chose, et rien sinon."""
        if state.get((inside, key)) != v:
            state[(inside, key)] = v
            if inside:
                at(n).setdefault(inside, {})[key] = v
            else:
                at(n)[key] = v

    for j, s in enumerate(secs):
        name = str(s.get("name") or "").strip() or str(j + 1)
        w = f"programme · {name}"
        for k in s:
            if k not in PROGRAM_SECTION:
                errors.errors.append(f"{w} : clé inconnue {k!r}")
        bars = 0
        with errors:
            bars = number(s.get("bars"), 1, 256, f"{w} · bars", True)
        if not bars:
            continue
        n, rest = divmod(bars, pattern)
        first, extra, cut = line, 0, 0
        if rest and n and rest <= MAX_EXTRA:
            extra = rest
        elif rest:
            n, cut = n + 1, pattern - rest
            if cut > MAX_CUT:
                errors.errors.append(f"{w} · bars : {bars} mesures avec un pattern de {pattern} : écrire un \"cycleBars\" plus court")
                continue
        last = line + n - 1
        line = last + 1
        places.append((first, last, name, bars))
        if last > MAX_LINES:
            errors.errors.append(f"programme : {MAX_LINES} patterns au plus")
            break
        if extra:
            at(last)["extraBars"] = extra
        if cut:
            at(last)["extraRoute"] = {"cut": cut, "rows": []}

        # Ce qui joue pendant la partie.
        wanted, triggers, takes = {}, [], []
        for key in ("play", "record"):
            lst = s.get(key, [])
            if not isinstance(lst, list):
                errors.errors.append(f"{w} · {key} : liste de références (\"@1\") attendue")
                continue
            for e in lst:
                with errors:
                    e = e if isinstance(e, dict) else {"pad": e}
                    if not set(e) <= ({"pad", "slot"} if key == "play" else {"pad"}):
                        raise Fail(f"{w} · {key} : \"@1\" ou {{\"pad\", \"slot\"}} attendu")
                    p = pad_at(e.get("pad"), f"{w} · {key}")
                    pid, mode = p["id"], p["mode"]
                    pads[pid] = p
                    if key == "record":
                        if mode != "looper" or p["cycleMaster"]:
                            raise Fail(f"{w} · record : {e['pad']} n'est pas une boucle du looper (le « Loop maître » s'enregistre à la main)")
                        takes.append(pid)
                        continue
                    if mode not in PROGRAM_MODES:
                        raise Fail(f"{w} · play : {e['pad']} est un pad « {MODE_NAME[mode]} » : un programme lance des sons, boucles, clics, "
                                   "rythmes, accompagnements et effets (boost, Doublage, pédale : les clés \"boost\", \"doubling\", \"pedal\")")
                    cycle = mode in CYCLE_MODES or mode == "fxMulti"
                    if "slot" in e and not cycle:
                        raise Fail(f"{w} · slot : {e['pad']} n'est pas un pad cycle")
                    if mode == "setTempo" and "fixedBPM" not in p:
                        raise Fail(f"{w} · play : {e['pad']} ne change pas le tempo : lui donner un \"bpm\"")
                    if mode in ("oneShot", "setTempo"):
                        triggers.append(pid)
                    else:
                        wanted[pid] = number(e.get("slot", 1), 1, max(1, len(p["fxCycle"])), f"{w} · slot", True) if cycle else 0
        guitar = [x for x in wanted if pads[x]["mode"] in PROGRAM_GUITAR and pads[x]["fxOnInput"]]
        if len(guitar) > 1:
            errors.errors.append(f"{w} · play : un seul son de guitare à la fois ({', '.join(pads[x]['label'] or pads[x]['mode'] for x in guitar)})")
        for lane, label in (("instrument", "guitare / basse"), ("voice", "voix")):
            if any(pads[x]["loopLane"] in (lane, "both") for x in takes) and not any(
                    pads[x]["mode"] in INPUT_PADS[lane] and pads[x]["fxOnInput"] for x in wanted):
                warn(f"{w} : une boucle {label} s'enregistre, mais aucun pad de \"play\" n'allume cette entrée : la prise peut être vide")
        if not seen and all(
                any(pads[x]["mode"] in INPUT_PADS[lane] and pads[x]["fxOnInput"] for x in wanted) for lane in ("instrument", "voice")):
            seen.append(PC_ONE_INPUT)
            warn(PC_ONE_INPUT)
        for x in wanted:
            if pads[x]["mode"] == "looper" and x not in recorded and x not in takes:
                warn(f"{w} : la boucle « {pads[x]['label'] or 'looper'} » joue avant d'avoir été enregistrée (\"record\" d'une partie d'avant)")
        swapped = any(playing.get(x) != wanted[x] for x in guitar)
        for x in playing:
            if x not in wanted and x not in takes and not (swapped and pads[x]["mode"] in PROGRAM_GUITAR and pads[x]["fxOnInput"]):
                put(first, "pads", x, "stop")
        for x, slot in wanted.items():
            if x in takes:
                continue
            if slot:
                if playing.get(x) != slot:
                    put(first, "pads", x, "goto")
                    put(first, "goto", x, slot)
            elif x not in playing or x in just:
                put(first, "pads", x, "start")
        for x in takes:
            put(first, "pads", x, "rec")
        for x in triggers:
            put(first, "pads", x, "start")
        playing = dict(wanted, **{x: 0 for x in takes})
        recorded |= set(takes)
        just = set(takes)

        # Les réglages de la partie.
        for key, fx in (("boost", "boost"), ("doubling", "doubleGuitar"), ("reverb", "reverb"), ("delay", "delay"), ("modulation", "mod")):
            with errors:
                if key in s or uses.get(key):
                    put_once(first, fx, "on" if coerce(key, B, s.get(key, False), w, None) else "off", "fx")
        with errors:
            if uses["version"]:
                put_once(first, "rhythmVersion", one_of(s.get("version", "base"), PROGRAM_VERSIONS, f"{w} · version"))
        for key, slot in (("pedal", "pedal1"), ("pedal2", "pedal2")):
            with errors:
                if key in s:
                    v = pedal_slot(s[key], f"{w} · {key}")
                    if "|" in v:
                        raise Fail(f"{w} · {key} : un seul réglage (\"pedal\" = pédale 1, \"pedal2\" = pédale 2)")
                    put_once(first, slot, v)
        with errors:
            if "capo" in s:
                put_once(first, "capo", number(s["capo"], -12, 12, f"{w} · capo", True))
        with errors:
            if "face" in s:
                face = one_of(s["face"], ["a", "b"], f"{w} · face")
                if face == "b" and not has_face_b:
                    raise Fail(f"{w} · face : la 1re banque n'a pas de face B dans la description")
                put_once(first, "face", face)
        with errors:
            if "ending" in s:
                at(last)["rhythm"] = one_of(s["ending"], PROGRAM_ENDINGS, f"{w} · ending")
                if not any(pads[x]["mode"] in PROGRAM_VOICES for x in playing):
                    warn(f"{w} · ending : aucun rythme ne joue dans cette partie")
                if s["ending"] in ("end", "endPlain", "theEnd"):
                    playing = {x: v for x, v in playing.items() if pads[x]["mode"] not in PROGRAM_VOICES}
    if errors.errors:
        raise Fail("\n  - ".join(dict.fromkeys(errors.errors)))
    total = line - 1
    if total < 8:      # la grille de l'app a 8 lignes au moins : sans cet arrêt, la dernière partie y continuerait
        for x in playing:
            if pads[x]["mode"] in PROGRAM_SOUNDS:
                put(line, "pads", x, "stop")
    return {"steps": [steps[k] for k in sorted(steps) if len(steps[k]) > 1], "autoOnLoad": True, "rows": total, "countIn": count_in}, places


def program_text(places):
    """« 1 = Intro · 2-3 = Couplet » : les lignes de la fenêtre « Programmation », qui ne portent pas de nom."""
    return " · ".join(f"{a} = {n}" if a == b else f"{a}-{b} = {n}" for a, b, n, _ in places)


def build(desc, base_dir, catalog, warn, stats=None):
    if not isinstance(desc, dict) or not isinstance(desc.get("banks"), list) or not desc["banks"]:
        raise Fail("la description doit contenir \"banks\" : une liste d'au moins une banque")
    collect = Collect()
    stats = stats if stats is not None else {}
    stats.update({"configured": 0, "toChoose": []})
    for k in desc:
        if k not in ("name", "info", "bpm", "signature", "cycleBars", "looperMode", "faceSwitch", "faceGhostTap",
                     "primaryLoopPad", "banks", "snapshots", "program", "comment", "stableIDs", "bpmCalibrated"):
            collect.errors.append(f"soundboard : clé inconnue {k!r}")
    name = str(desc.get("name") or "Soundboard").strip() or "Soundboard"

    program, places = desc.get("program"), []
    if isinstance(program, dict) and isinstance(program.get("sections"), list) and "cycleBars" not in desc:
        fit = pattern_for(program["sections"])
        if fit:
            desc = dict(desc, cycleBars=fit)

    def tempo_of(d, where, sig, bpm, bars):
        with collect:
            sig = one_of(d.get("signature", sig), SIGNATURES, f"{where}signature")
        with collect:
            bpm = number(d.get("bpm", bpm), 40, 300, f"{where}bpm")
        with collect:
            bars = number(d.get("cycleBars", bars), 1, 256, f"{where}cycleBars", True)
        return sig, bpm, bars

    sig, bpm, cycle_bars = tempo_of(desc, "", "4/4", 100.0, 4)
    modes = {"looperMode": "free", "faceSwitch": "keepBlinking", "faceGhostTap": "playAlong"}
    for k, values in (("looperMode", LOOPER_MODES), ("faceSwitch", FACE_SWITCH), ("faceGhostTap", FACE_GHOST)):
        with collect:
            modes[k] = one_of(desc.get(k, modes[k]), values, k)
    lib = library_index(catalog)
    cycle_loops, monitor_pads, midi_lanes = [], [], []
    num, _, den = sig.partition("/")
    cycle_wait = f"{cycle_bars} mesure(s)"
    if den == "4" and num.isdigit():
        cycle_wait += f" ≈ {cycle_bars * int(num) * 60 / bpm:.1f} s à {bpm:g} BPM"
    grid_used = any(isinstance(bk, dict) and any(
        isinstance(sp, dict) and TOOLS.get(sp.get("type"), (sp.get("type"),))[0] in GRID_MODES
        for face in ("pads", "faceB") for sp in (norm_pads_loose(bk.get(face))))
        for bk in desc["banks"])
    presets = {p["id"]: p for p in (catalog or {}).get("presets", [])}
    grooves = {g["id"]: g for g in (catalog or {}).get("grooves", [])}
    fx_cats = {p["cat"] for p in presets.values()} | {"favorites", "user"}

    bank_names = []
    for b, bank in enumerate(desc["banks"]):
        if not isinstance(bank, dict):
            raise Fail(f"banque {b + 1} : objet attendu")
        bank_names.append(str(bank.get("name") or (chr(ord("A") + b) if b < 26 else f"Banque {b + 1}")))

    def bank_ref(bn, where):
        """Une banque par son NOM, ou par sa lettre d'ordre (A = 1ʳᵉ, B = 2ᵉ…)."""
        if bn in bank_names:
            return bank_names.index(bn)
        if len(bn) == 1 and "A" <= bn.upper() <= "Z" and ord(bn.upper()) - 65 < len(bank_names):
            return ord(bn.upper()) - 65
        raise Fail(f"{where} : banque {bn!r} inconnue ({', '.join(bank_names)}, ou A, B… dans l'ordre)")

    salt = "stable" if desc.get("stableIDs") else str(uuid.uuid4())

    def uid(tag):
        """Identifiant : aléatoire, ou reproductible (--stable-ids) — dérivé du nom et de la place."""
        return str(uuid.uuid5(NS, f"{name}/{salt}/{tag}")).upper()

    ids = {(b, face, i): uid(f"pad/{b}/{face}/{i}")
           for b in range(len(desc["banks"])) for face in ("n", "b") for i in range(PAD_COUNT)}
    clips = {}  # nom de fichier → octets

    snaps = desc.get("snapshots") or []      # instantanés : nom → identifiant
    snap_ids = {}
    with collect:
        if not isinstance(snaps, list) or not all(isinstance(s, dict) and str(s.get("name") or "").strip() for s in snaps):
            snaps = []
            raise Fail("snapshots : liste d'objets {\"name\": …, \"pads\": [\"@1\", …]} attendue")
        for j, s in enumerate(snaps):
            if str(s["name"]) in snap_ids:
                raise Fail(f"snapshots : deux instantanés s'appellent {s['name']!r}")
            snap_ids[str(s["name"])] = uid(f"snapshot/{j}")

    def snap_ref(v, where):
        if v in snap_ids:
            return snap_ids[v]
        raise Fail(f"{where} : instantané {v!r} absent de \"snapshots\" ({', '.join(snap_ids) or 'aucun décrit'})")

    def make_resolver(b, face):
        def locate(v, where):
            if not isinstance(v, str) or not v.startswith("@"):
                raise Fail(f"{where} : référence de pad attendue (\"@3\", \"@B:3\", \"@3b\")")
            ref = v[1:]
            bb, ff = b, face
            if ":" in ref:
                bn, ref = ref.rsplit(":", 1)
                bb, ff = bank_ref(bn, where), "n"
            if ref[-1:] == "b" and ref[:-1].upper() in SLOTS:   # "@3b" = face B
                ff, ref = "b", ref[:-1]
                if desc["banks"][bb].get("faceB") is None:
                    raise Fail(f"{where} : {v!r} : la banque {bank_names[bb]} n'a pas de face B dans la description")
            return bb, ff, slot_index(ref, where)

        def resolve(v, where):
            if isinstance(v, str) and not v.startswith("@"):
                try:
                    return str(uuid.UUID(v)).upper()
                except ValueError:
                    pass
            return ids[locate(v, where)]
        resolve.locate = locate
        return resolve

    def make_pad(spec, b, face, i, where):
        if spec is None:
            return base_pad(ids[(b, face, i)], "oneShot")
        if not isinstance(spec, dict):
            raise Fail(f"{where} : objet attendu (ou null pour un pad vide)")
        for k in spec:
            if k not in PAD_KEYS:
                collect.errors.append(f"{where} : clé inconnue {k!r} (réglages bruts : dans \"settings\")")
        t = spec.get("type", "oneShot")
        extra, default_label = {}, ""
        if isinstance(t, str) and t in TOOLS:
            mode, lane, extra, default_label = TOOLS[t]
        elif t == MASTER_LOOP:
            mode, lane = "looper", "instrument"
        elif isinstance(t, str) and t in PAD_MODES:
            mode, lane = t, None
        else:
            raise Fail(f"{where} : type {t!r} inconnu (voir --list types et --list tools)")
        if mode in RETIRED_MODES:
            warn(f"{where} : le type {mode!r} n'est plus proposé dans l'app (il reste lu) — préférer looper")
        if mode == "overdub":
            warn(f"{where} : le type « Overdub » n'est plus dans la liste « Type de pad » : l'overdub est un geste de la piste "
                 "de boucle — \"gestures\": {\"double\": \"overdub\"} sur le pad looper")
        if mode in MEASURE_MODES:
            warn(f"{where} : {MODE_NAME[mode]!r} est un pad d'essai (comparer les niveaux des sons), pas un pad de concert")
        p = base_pad(ids[(b, face, i)], mode)
        p["label"] = default_label
        st = spec.get("settings") if isinstance(spec.get("settings"), dict) else {}
        master = t == MASTER_LOOP or (mode == "looper" and st.get("cycleMaster") is True)
        resolve = make_resolver(b, face)

        def only(key, *ok):
            """Vrai si la clé est écrite ; refusée sur un type où elle ne veut rien dire."""
            if key not in spec:
                return False
            if mode not in ok:
                raise Fail(f"{where} · {key} : ne vaut que pour {', '.join(sorted(ok))}")
            return True

        # Réglages que l'app pose d'elle-même quand on choisit ce type.
        if mode in FX_MODES or mode in INPUT_ONLY_MODES:
            p["fxOnInput"] = True
        by_hand = t not in TOOLS      # un type choisi dans la liste reçoit un peu plus qu'un outil coché
        if mode in ("looper", "loop"):
            p["recordStart"] = p["playStart"] = "cycle"
            if by_hand:
                p["tempoStop"] = "cycle"
        if mode in ("configCycle", "configState", "cycleNav"):
            p["playStart"] = "nextBar"
        if mode == "loopFunctionMenu":
            p["loopMenuFunctions"] = list(DEFAULT_LOOP_MENU)
        if mode in ("fxTransport", "fxTransportVoice"):
            p["fxAction"] = "cycle"
        for k, v in extra.items():
            p[k] = coerce(k, SETTINGS[k], v, where, resolve)

        with collect:
            if "label" in spec:
                p["label"] = coerce("label", S, spec["label"], where, resolve)
        with collect:
            if "notes" in spec:
                p["notes"] = coerce("notes", S, spec["notes"], where, resolve)
        with collect:
            if only("lane", *LOOP_LANE_MODES):
                lane = one_of(spec["lane"], LANES, f"{where} · lane")
            if lane == "midi":
                if mode != "looper":
                    raise Fail(f"{where} · lane : \"midi\" ne vaut que pour un pad looper")
                p.update({"midiLoop": True, "gsChord": "single"})
                midi_lanes.append(p["label"] or where)
            elif lane:
                p["loopLane"] = lane
            if mode == "looper":
                p["ledOnColor"] = LED[LOOPER_LED[lane or "instrument"]]
                p["recCountdownVisual"] = by_hand
                if by_hand and lane == "voice":
                    p["outputBus"] = "loopsVoice"
        with collect:
            if mode == "looper":
                given = [k for k in ("bars", "patterns", "free") if k in spec]
                given += [k for k in ("loopSyncBars", "loopSyncCycles") if k in st]
                if len(given) > 1:
                    raise Fail(f"{where} : une seule longueur de boucle ({', '.join(given)})")
                if master:       # prise libre : sa durée sur "bars" mesures donne le tempo
                    if given and given != ["bars"]:
                        raise Fail(f"{where} : un loop maître se règle par \"bars\" (les mesures que représente la prise)")
                    p.update({"cycleMaster": True, "recordStart": "immediate", "recPrerollBars": 1, "recClickMode": "preroll"})
                    p["masterBars"] = coerce("masterBars", I, spec.get("bars", st.get("masterBars", 4)), where, resolve)
                elif "bars" in spec:
                    p["loopSyncBars"] = coerce("loopSyncBars", I, spec["bars"], where, resolve)
                elif "patterns" in spec:
                    p["loopSyncCycles"] = coerce("loopSyncCycles", I, spec["patterns"], where, resolve)
                elif not given:
                    p["loopSyncCycles"] = 1
            elif only("bars", "looper", "extraBar", "cycleNav"):
                k = "extraBars" if mode == "extraBar" else "navBar"
                p[k] = coerce(k, I, spec["bars"], where, resolve)
            only("patterns", "looper")
            only("free", "looper")
        with collect:
            if "led" in spec:
                led = spec["led"]
                if not isinstance(led, dict) or not set(led) <= {"on", "off", "blink"}:
                    raise Fail(f"{where} · led : objet {{on, off, blink}} attendu")
                if "on" in led:
                    p["ledOnColor"] = led_value(led["on"], where + " · led.on")
                if "off" in led:
                    p["ledOffColor"] = led_value(led["off"], where + " · led.off")
                if "blink" in led:
                    p["ledBlink"] = coerce("led.blink", B, led["blink"], where, resolve)
        with collect:
            if "key" in spec:
                k = str(spec["key"])
                if len(k) != 1:
                    raise Fail(f"{where} · key : UN caractère")
                p["triggerKey"] = k.lower()
        with collect:
            if "midi" in spec:
                m = spec["midi"]
                if not isinstance(m, dict) or len(m) != 1 or next(iter(m)) not in ("note", "cc"):
                    raise Fail(f"{where} · midi : {{\"note\": 60}} ou {{\"cc\": 20}}")
                kind, n = next(iter(m.items()))
                p["midiBinding"] = {"kind": kind, "number": number(n, 0, 127, f"{where} · midi", True)}
        for k, key, kind in (("volume", "volume", D), ("pan", "pan", D), ("exclusive", "exclusive", B)):
            with collect:
                if k in spec:
                    p[key] = coerce(key, kind, spec[k], where, resolve)
        for k, key in (("fadeIn", "fadeInSeconds"), ("fadeOut", "fadeOutSeconds")):
            with collect:
                if only(k, *FADE_MODES) and spec[k]:
                    p[key] = coerce(key, D, spec[k], where, resolve)

        # ── Effets ──
        with collect:
            if "onLoops" in spec:
                if mode not in FX_MODES - INPUT_ONLY_MODES:
                    raise Fail(f"{where} · onLoops : seulement pour un pad d'effet (pas bypass ni multi-voies)")
                p["fxOnInput"] = not coerce("onLoops", B, spec["onLoops"], where, resolve)
        with collect:
            if "targets" in spec:
                if mode != "loopFX" and mode not in FX_MODES - INPUT_ONLY_MODES:
                    raise Fail(f"{where} · targets : seulement pour loopFX et les pads d'effet (pas bypass ni multi-voies)")
                p["fxPadTargets"] = coerce("fxPadTargets", ["uuid"], spec["targets"], where, resolve)
                if mode != "loopFX":
                    p["fxOnInput"], p["fxOnPads"] = False, True
        with collect:
            if only("preset", "effect", "voiceEffect", "synthEffect", "drumsEffect", "rhythmFX", "loopFX", "pedalPreset"):
                v, w = spec["preset"], f"{where} · preset"
                if mode == "rhythmFX":
                    p["fxPresetID"] = pick(RHYTHM_FX, v, w, "recette", "rhythmfx")
                elif mode == "loopFX":
                    p["fxPresetID"] = pick(LOOP_FX, v, w, "recette", "loopfx")
                elif mode == "pedalPreset":
                    p["fxCycle"] = [pedal_slot(v, w)]
                else:
                    p["fxPresetID"] = coerce("preset", S, v, where, resolve)
                    check_preset(p["fxPresetID"], mode, presets, warn, where)
        with collect:
            if only("cycle", *CYCLE_MODES):
                lst, w = spec["cycle"], f"{where} · cycle"
                if not isinstance(lst, list) or not all(isinstance(x, str) for x in lst) or not 1 <= len(lst) <= MAX_CYCLE:
                    raise Fail(f"{w} : 1 à {MAX_CYCLE} identifiants (\"none\" = une étape « Aucun »)")
                if mode == "songCycle" and any(x not in ("none", NONE_ID) for x in lst):
                    raise Fail(f"{w} : les accompagnements enregistrés vivent sur l'appareil, un fichier ne peut pas les "
                               "citer — laisser le cycle vide, l'utilisateur les choisira")
                out = []
                for x in lst:
                    if x in ("none", NONE_ID):
                        x = NONE_ID
                    elif mode == "pedalCycle":
                        x = pedal_slot(x, w)
                    elif mode == "configCycle":
                        x = snap_ref(x, w)
                    elif mode == "rhythmCycle":
                        check_groove(x, grooves, warn, where)
                    else:
                        check_preset(x, mode, presets, warn, where)
                    out.append(x)
                p["fxCycle"] = out
        with collect:
            if only("snapshot", "configState"):
                p["fxCycle"] = [snap_ref(spec["snapshot"], f"{where} · snapshot")]
        with collect:
            if only("variations", "fxMulti"):
                lst = spec["variations"]
                if not isinstance(lst, list) or not 1 <= len(lst) <= MAX_CYCLE:
                    raise Fail(f"{where} · variations : 1 à {MAX_CYCLE} objets")
                for j, var in enumerate(lst):
                    w = f"{where} · variations[{j + 1}]"
                    if not isinstance(var, dict):
                        raise Fail(f"{w} : objet {{\"name\", \"guitar\", \"voice\", \"synth\"}} attendu")
                    vp = {}
                    for k, x in var.items():
                        if k == "name":
                            continue
                        one_of(k, ["guitar", "voice", "synth", "x0", "x1", "x2", "x3"], f"{w} · entrée")
                        vp[k] = BYPASS_ID if x in ("bypass", BYPASS_ID) else coerce(k, S, x, w, resolve)
                        if vp[k] != BYPASS_ID:
                            check_preset(vp[k], {"guitar": "effect", "voice": "voiceEffect", "synth": "synthEffect"}.get(k),
                                         presets, warn, w)
                    p["fxMulti"].append({"id": uid(f"variation/{b}/{face}/{i}/{j}"), "name": str(var.get("name", "")),
                                         "presets": vp})
                p["fxCycle"] = [v["id"] for v in p["fxMulti"]]
        with collect:
            if only("categories", *RANDOM_MODES):
                cats = coerce("randomCats", [S], spec["categories"], where, resolve)
                for c in cats:
                    if presets and c not in fx_cats:
                        raise Fail(f"{where} · categories : rubrique {c!r} inconnue ({', '.join(sorted(fx_cats))})")
                p["randomCats"] = cats
        with collect:
            if only("bonus", "fxBonusGuitar", "fxBonusVoice", "fxBonusSynth", "fxBonusDrums"):
                p["fxBonus"] = coerce("fxBonus", [S], spec["bonus"], where, resolve)
        with collect:
            if only("action", "fxTransport", "fxTransportVoice"):
                p["fxAction"] = coerce("fxAction", "enum", spec["action"], where, resolve)
        with collect:
            if "instrument" in spec or "chord" in spec:
                if mode != "fxMidi" and not p["midiLoop"]:
                    raise Fail(f"{where} · instrument / chord : seulement pour fxMidi et un looper \"lane\": \"midi\"")
                if "instrument" in spec:
                    p["gsVoice"] = pick(GS_VOICES, spec["instrument"], f"{where} · instrument", "instrument", "instruments")
                if "chord" in spec:
                    p["gsChord"] = pick(GS_CHORDS, spec["chord"], f"{where} · chord", "accord", "instruments")
        with collect:
            if only("scope", "freeze") and one_of(spec["scope"], ["guitar", "voice"], f"{where} · scope") == "voice":
                p["freezeScope"] = "voice"
        with collect:
            if only("solo", "autoSolo"):
                p["autoSolo"] = auto_solo(spec["solo"], f"{where} · solo")
        with collect:
            if only("pedal", "pedalSwitch", "pedalPreset", "pedalCycle"):
                if spec["pedal"] == "both" and mode == "pedalSwitch":
                    p["pedalSwitchWhich"] = 2
                elif spec["pedal"] in (1, 2) and not isinstance(spec["pedal"], bool):
                    p["pedalSwitchWhich" if mode == "pedalSwitch" else "pedalCyclePedal"] = spec["pedal"] - 1
                else:
                    raise Fail(f"{where} · pedal : 1 ou 2" + (" ou \"both\"" if mode == "pedalSwitch" else
                               " (les deux d'un coup : \"cryBaby|volumeSwell\")"))

        # ── Tempo et rythme ──
        with collect:
            keys = [k for k in ("groove", "click", "kit", "subdivision", "swing", "mute", "drumFX") if k in spec]
            if keys:
                if mode not in TEMPO_VOICE_MODES:
                    raise Fail(f"{where} · {', '.join(keys)} : seulement pour {', '.join(sorted(TEMPO_VOICE_MODES))}")
                tc = dict(p.get("tempoConfig") or {})
                if mode == "rhythmCycle":
                    tc["usesRhythm"] = True
                if "groove" in spec:
                    tc["usesRhythm"], tc["themeID"] = True, str(spec["groove"])
                    check_groove(tc["themeID"], grooves, warn, where)
                for k, key in (("click", "clickVoiceRaw"), ("kit", "kitRaw"), ("subdivision", "subdivision"),
                               ("swing", "swing"), ("drumFX", "partFXID")):
                    if k in spec:
                        tc[key] = spec[k]
                if "mute" in spec:
                    parts = spec["mute"]
                    if not isinstance(parts, list):
                        raise Fail(f"{where} · mute : liste parmi {', '.join(DRUM_PARTS)}")
                    tc["mutedParts"] = sum(DRUM_PARTS[one_of(x, list(DRUM_PARTS), f"{where} · mute")] for x in set(parts))
                p["tempoConfig"] = tempo_config(tc, where)
                if mode == "setTempo":
                    p["tapVoiceEnabled"] = True
        with collect:
            if only("bpm", *TEMPO_VOICE_MODES):
                v = spec["bpm"]
                if mode == "setTempo":
                    vals = v if isinstance(v, list) else [v]
                    if not 1 <= len(vals) <= 4:
                        raise Fail(f"{where} · bpm : 1 à 4 tempos")
                    for k, x in zip(("fixedBPM", "fixedBPM2", "fixedBPM3", "fixedBPM4"), vals):
                        p[k] = coerce(k, D, x, where, resolve)
                elif v == "own":
                    p["adoptRhythmTempo"] = True
                else:
                    p["rhythmFixedBPM"] = coerce("rhythmFixedBPM", D, v, where, resolve)
        with collect:
            if only("tempos", "rhythmCycle"):
                lst = spec["tempos"]
                if not isinstance(lst, list) or len(lst) != len(p["fxCycle"]):
                    raise Fail(f"{where} · tempos : un tempo par étape de \"cycle\" (nombre, \"own\" ou \"keep\")")
                p["cycleTempos"] = [{"own": -1.0, "keep": 0.0}[x] if x in ("own", "keep")
                                    else number(x, 40, 300, f"{where} · tempos") for x in lst]
        with collect:
            if only("then", "countIn"):
                if spec["then"] == "launchAll":
                    p["countInThen"] = "launchAll"
                elif spec["then"] != "nothing":
                    p["countInLaunchPadIDs"] = coerce("countInLaunchPadIDs", ["uuid"], spec["then"], where, resolve)
                    p["countInThen"] = "pads"
        with collect:
            if only("steps", "rhythmCue"):
                p["rhythmCueSteps"] = coerce("rhythmCueSteps", "cueSteps", spec["steps"], where, resolve)
        with collect:
            if only("gestures", *GESTURE_KEYS):
                g = spec["gestures"]
                if not isinstance(g, dict) or not set(g) <= {"short", "double", "long"}:
                    raise Fail(f"{where} · gestures : objet {{\"short\", \"double\", \"long\"}} attendu")
                for k, v in g.items():
                    key = GESTURE_KEYS[mode].format(k.capitalize())
                    p[key] = coerce(key, SETTINGS[key], v, where, resolve)
        with collect:
            if only("commands", "controller"):
                lst = spec["commands"]
                if not isinstance(lst, list) or not 1 <= len(lst) <= PAD_COUNT:
                    raise Fail(f"{where} · commands : 1 à {PAD_COUNT} commandes")
                cmds = ["none" if x is None else pick(COMMANDS, x, f"{where} · commands", "commande", "gestures") for x in lst]
                p["controllerCommands"] = cmds + ["none"] * (PAD_COUNT - len(cmds))

        # ── Sons embarqués ──
        with collect:
            if sum(k in spec for k in ("file", "tone", "silence")) > 1:
                raise Fail(f"{where} : « file », « tone » OU « silence »")
            if only("silence", "oneShot") and coerce("silence", B, spec["silence"], where, resolve):
                spec = dict(spec, tone={"freq": 100, "seconds": 0.1, "volume": 0.0001})
                p["exclusive"] = p["retriggerOnClick"] = True
                p["holdRepeat"] = False
            if "file" in spec or "tone" in spec:
                if mode not in ("oneShot", "loop"):
                    raise Fail(f"{where} : un son embarqué va sur un pad oneShot (sample) ou loop (sample boucle)")
                if "file" in spec:
                    path = os.path.join(base_dir, str(spec["file"]))
                    ext = os.path.splitext(path)[1].lower().lstrip(".")
                    if ext not in AUDIO_EXT:
                        raise Fail(f"{where} · file : formats {', '.join(sorted(AUDIO_EXT))}")
                    if not os.path.isfile(path):
                        raise Fail(f"{where} · file : introuvable ({path})")
                    with open(path, "rb") as f:
                        data = f.read()
                    title = os.path.splitext(os.path.basename(path))[0]
                else:
                    if not isinstance(spec["tone"], dict):
                        raise Fail(f"{where} · tone : objet attendu")
                    data, ext, title = tone_wav(spec["tone"], where), "wav", (p["label"] or "Bip")
                fname = f"pad_{p['id']}.{ext}"
                clips[fname] = data
                p["clipFile"] = fname
                p["clipTitle"] = title
        with collect:
            if "settings" in spec and not isinstance(spec["settings"], dict):
                raise Fail(f"{where} · settings : objet attendu")
        for k, v in st.items():
            with collect:
                if k in NOT_SETTABLE:
                    raise Fail(f"{where} · settings.{k} : géré par le script ou par l'app, pas réglable ici")
                if k not in SETTINGS:
                    raise Fail(f"{where} · settings.{k} : réglage inconnu (voir --list settings)")
                if k == "songPresetID":
                    warn(f"{where} : songPresetID désigne un accompagnement de CET appareil : introuvable ailleurs")
                p[k] = coerce(k, SETTINGS[k], v, where, resolve)
        # Une ambiance qui part « au clic » part aussi à l'arrêt, et s'arrête au clic (sauf réglage écrit).
        with collect:
            instant = only("instant", *IDLE_READY_MODES) and coerce("instant", B, spec["instant"], where, resolve)
            if mode == "loop" and instant and "playStart" not in st:
                p["playStart"] = "immediate"
            if instant or (mode == "loop" and p["playStart"] == "immediate"):
                p.setdefault("prepOnIdle", False)
                if mode == "looper":
                    p.setdefault("recOnLaunch", False)
            if mode == "loop" and p["playStart"] == "immediate" and "tempoStop" not in st:
                p["tempoStop"] = "immediate"
        if len(p["fxCycle"]) > MAX_CYCLE:
            collect.errors.append(f"{where} : {MAX_CYCLE} étapes au plus dans un cycle")
        if mode == "loopFunction" and p["loopFunction"] in ("bounce", "solo") and p["loopFunctionTarget"] == "all":
            p["loopFunctionTarget"] = "active"
            warn(f"{where} : « {p['loopFunction']} » ne vise pas toutes les pistes — cible ramenée à la piste active")

        # ── Ce que l'utilisateur devra choisir dans l'app pour ce pad ──
        todo = None
        if mode in ("effect", "voiceEffect", "synthEffect", "drumsEffect") and not p.get("fxPresetID"):
            todo = "le son d'effet"
        elif mode in ("rhythmFX", "loopFX") and not p.get("fxPresetID"):
            todo = "la recette d'effet"
        elif mode == "pedalPreset" and not p["fxCycle"]:
            todo = "le réglage de pédale"
        elif mode == "configState" and not p["fxCycle"]:
            todo = "l'instantané (à prendre d'abord avec le bouton « Instantanés » de la barre)"
        elif mode == "fxMulti" and not p["fxMulti"]:
            todo = "un son par entrée"
        elif mode == "song":
            todo = "l'accompagnement enregistré (il vit sur l'appareil, pas dans le soundboard)"
        elif mode == "midiFile":
            todo = "« Choisir un fichier MIDI… » (un .mid de l'utilisateur : l'app en fabrique le son)"
        elif mode in CYCLE_MODES and not p["fxCycle"]:
            todo = {"rhythmCycle": "les grooves du cycle", "songCycle": "les accompagnements du cycle (enregistrés sur l'appareil)",
                    "pedalCycle": "les réglages de pédale du cycle",
                    "configCycle": "les instantanés du cycle (pris avec le bouton « Instantanés » de la barre)"
                    }.get(mode, "les sons du cycle")
        elif mode == "lyrics":
            todo = "les paroles : au premier appui, l'app fait choisir le morceau (elles viennent des setlists de l'appareil)"
        with collect:
            if only("library", "oneShot", "loop"):
                if "clipFile" in p:
                    raise Fail(f"{where} · library : le pad embarque déjà un son (file / tone)")
                want = str(spec["library"]).strip()
                if norm_txt(want).startswith(("midi >", "instruments midi >")):
                    todo = f"Bibliothèque › Instruments MIDI : {want.split('›')[-1].split('>')[-1].strip()}"
                else:
                    hit = lib.get(norm_txt(want))
                    if hit is None and lib:
                        raise Fail(f"{where} · library : {want!r} n'existe pas dans la bibliothèque — écrire « Rubrique › Nom » "
                                   "exactement comme --list samples / --list loops l'affiche")
                    if hit:
                        tab, e, label = hit
                        if tab == "loops" and mode == "oneShot":
                            warn(f"{where} : « {label} » est une BOUCLE posée sur un pad one-shot — elle jouera une fois "
                                 "(type « loop » pour qu'elle tourne)")
                        bouton = "Bibliothèque de boucles" if mode == "loop" else "Bibliothèque de sons"
                        onglet = "Boucles" if tab == "loops" else "Sons"
                        todo = f"{bouton} › onglet « {onglet} » › {label} › Choisir"
                    else:
                        todo = f"Bibliothèque › {want}"
        if mode in ("oneShot", "loop") and "clipFile" not in p and not spec.get("library") and (p["label"] or "type" in spec):
            todo = "À GARNIR : « Choisir un fichier son » → un fichier de l'utilisateur (voir les chemins plus bas)"
            stats["needsFile"] = True
        # Boucle de SON (ambiance, bruitage, tapis — pas une boucle musicale de l'onglet « Boucles ») calée « au
        # pattern » : elle attendra la frontière dès qu'une grille tourne. Noté ici, dit une fois plus bas.
        musical = "library" in spec and (lib.get(norm_txt(str(spec["library"]))) or ("",))[0] == "loops"
        if mode == "loop" and p["playStart"] == "cycle" and not musical:
            cycle_loops.append(f"{p['label'] or where}")
        if p["outputBus"] == "monitor":
            if mode not in BUS_MONITOR_MODES:
                warn(f"{where} : « Retour perso » n'a d'effet que sur {', '.join(sorted(BUS_MONITOR_MODES))} — ce pad sortira avec les sons")
            elif p.get("outForcedPair") is None:
                monitor_pads.append(p["label"] or where)
        if p["outputBus"] in ("loopsGuitar", "loopsVoice") and mode not in BUS_LANE_MODES:
            warn(f"{where} : ligne FX « {p['outputBus']} » sans effet sur un pad {mode}")
        if todo:
            stats["toChoose"].append((where, p["label"], todo))
        return p

    banks = []
    for b, bank in enumerate(desc["banks"]):
        bw = f"banque {bank_names[b]}"

        def safe_pad(spec, face, i, where, b=b):
            try:
                return make_pad(spec, b, face, i, where)
            except Fail as e:
                collect.errors.append(str(e))
                return base_pad(ids[(b, face, i)], "oneShot")

        for k in bank:
            if k not in ("name", "pads", "faceB", "comment", "bpm", "signature", "cycleBars"):
                collect.errors.append(f"{bw} : clé inconnue {k!r}")
        normal = {}
        with collect:
            normal = norm_pads(bank.get("pads"), bw, collect.errors)
        pads = [safe_pad(normal.get(i), "n", i, f"{bw} · pad {SLOTS[i]}") for i in range(PAD_COUNT)]
        pads_b = []
        if bank.get("faceB") is not None:
            fb = {}
            with collect:
                fb = norm_pads(bank["faceB"], bw + " (face B)", collect.errors)
            for i in range(PAD_COUNT):
                w = f"{bw} · face B · pad {SLOTS[i]}"
                if i in fb:
                    pads_b.append(safe_pad(fb[i], "b", i, w))
                else:   # copie conforme de la face normale, identité neuve
                    twin = copy_json(pads[i])
                    twin["id"] = ids[(b, "b", i)]
                    pads_b.append(twin)
            # « Face B » et « Cycle d'instantanés » existent sur LES DEUX faces au même emplacement.
            for i in range(PAD_COUNT):
                for both in ("faceB", "configCycle"):
                    if pads[i]["mode"] == both and pads_b[i]["mode"] != both:
                        warn(f"{bw} · face B · pad {SLOTS[i]} : remplacé par le pad « {MODE_NAME[both]} » (il doit exister "
                             "sur les deux faces)")
                        pads_b[i] = dict(copy_json(pads[i]), id=ids[(b, "b", i)])
                        stats["toChoose"] = [x for x in stats["toChoose"] if x[0] != f"{bw} · face B · pad {SLOTS[i]}"]
                    if pads_b[i]["mode"] == both and pads[i]["mode"] != both:
                        collect.errors.append(f"{bw} · pad {SLOTS[i]} : la face B a un pad « {MODE_NAME[both]} » ici, "
                                              "la face normale doit l'avoir aussi")
        for face_name, lst in (("", pads), (" (face B)", pads_b)):
            keys = [x.get("triggerKey") for x in lst if x.get("triggerKey")]
            dup = {k for k in keys if keys.count(k) > 1}
            if dup:
                collect.errors.append(f"{bw}{face_name} : raccourci clavier en double : {', '.join(sorted(dup))} "
                                      "(une touche = un pad par face)")
        if pads_b and not any(x["mode"] == "faceB" for x in pads):
            warn(f"{bw} : face B garnie mais aucun pad « Face B » — la bascule se fera par la coche Face B de l'écran")
        out = {"id": uid(f"bank/{b}"), "name": bank_names[b], "pads": pads, "padsB": pads_b}
        if any(k in bank for k in ("bpm", "signature", "cycleBars")):
            bs, bb, bc = tempo_of(bank, f"{bw} · ", sig, bpm, cycle_bars)
            out["tempo"] = {"bpm": bb, "signatureRaw": bs, "cycleBars": bc, "calibrated": True}
            if b == 0 and (bs, bb, bc) != (sig, bpm, cycle_bars):
                sig, bpm, cycle_bars = bs, bb, bc      # le soundboard s'ouvre sur sa 1re banque
        banks.append(out)

    every = [(bk["name"], p) for bk in banks for p in bk["pads"] + bk["padsB"]]
    by_id = {p["id"]: p for _, p in every}

    # ── Instantanés : la photo des pads qui jouent ──
    states = []
    for j, s in enumerate(snaps):
        w = f"instantané {s['name']!r}"
        with collect:
            for k in s:
                if k not in ("name", "pads", "metronome", "comment"):
                    raise Fail(f"{w} : clé inconnue {k!r}")
            if not isinstance(s.get("pads", []), list):
                raise Fail(f"{w} · pads : liste de références (\"@1\") attendue")
            entries, where_at = [], set()
            for e in s.get("pads", []):
                with collect:
                    e = e if isinstance(e, dict) else {"pad": e}
                    if not set(e) <= {"pad", "slot", "volume"}:
                        raise Fail(f"{w} : {{\"pad\", \"slot\", \"volume\"}} attendu")
                    loc = make_resolver(0, "n").locate(e.get("pad"), w)
                    pad = copy_json(by_id[ids[loc]])
                    if pad["mode"] not in SNAPSHOT_MODES:
                        raise Fail(f"{w} : {e['pad']} est un pad « {MODE_NAME[pad['mode']]} » : un instantané ne retient que les "
                                   "sons en boucle, loopers, clics, rythmes, accompagnements et effets")
                    if "volume" in e:
                        pad["volume"] = coerce("volume", D, e["volume"], w, None)
                    entry = {"padID": pad["id"], "pad": pad}
                    if pad["mode"] in CYCLE_MODES or pad["mode"] == "fxMulti":
                        entry["cyclePos"] = number(e.get("slot", 1), 1, max(1, len(pad["fxCycle"])), f"{w} · slot", True)
                    elif "slot" in e:
                        raise Fail(f"{w} · slot : {e['pad']} n'est pas un pad cycle")
                    entries.append(entry)
                    where_at.add(loc[:2])
            if len(where_at) > 1:
                warn(f"{w} : ses pads sont sur plusieurs banques ou faces — un rappel ne relance que ceux de la grille affichée")
            at = min(where_at) if where_at else (0, "n")
            date = 0.0 if desc.get("stableIDs") else time.time() - 978307200.0
            states.append({"id": snap_ids[str(s["name"])], "name": str(s["name"]), "createdAt": date, "updatedAt": date,
                           "entries": entries, "headerMetro": coerce("metronome", B, s.get("metronome", False), w, None),
                           "bankIndex": at[0], "faceB": at[1] == "b"})
    if states and not any(p["mode"] in ("configCycle", "configState") for _, p in every):
        warn("des instantanés sont décrits mais aucun pad ne les rappelle (types configCycle, configState) : ils resteront "
             "accessibles par le bouton « Instantanés » de la barre")

    # ── Programme : la structure du morceau ──
    if program is not None:
        def program_pad(ref, where):
            loc = make_resolver(0, "n").locate(ref, where)
            if loc[0] != 0:
                raise Fail(f"{where} : {ref} : un programme joue les pads de la 1re banque")
            return by_id[ids[loc]]
        built, program = program, None
        with collect:
            program, places = program_steps(built, cycle_bars, program_pad, bool(banks[0]["padsB"]), warn)

    masters = [f"{bn} « {p['label']} »" for bn, p in every if p["cycleMaster"]]
    if len(masters) > 1:
        collect.errors.append(f"un seul pad maître (cycleMaster) par soundboard : {', '.join(masters)}")
    for _, p in every:
        if p["mode"] == "loopFX":
            for x in p["fxPadTargets"]:
                if x in by_id and by_id[x]["mode"] != "looper":
                    collect.errors.append(f"« {p['label'] or 'FX boucle'} » · targets : un pad « FX boucle » ne traite que des "
                                          f"pads looper (« {by_id[x]['label']} » est un {by_id[x]['mode']})")
    if any(p["mode"] == "rhythmFX" for _, p in every) and not any(
            p["mode"] in ("song", "songCycle", "rhythmCycle", "setTempo") or (p.get("tempoConfig") or {}).get("usesRhythm")
            for _, p in every):
        warn("pad « FX rythme » sans aucun rythme ni accompagnement sur ce soundboard : il n'aura rien à traiter")
    if any(p["mode"] == "stopAll" for _, p in every):
        sounds = any(p["mode"] == "oneShot" and (p["label"] or p.get("clipFile")) for _, p in every)
        warn("« Tout arrêter » est une BASCULE : appuyé quand rien ne joue, il RELANCE ce qu'il avait coupé"
             + (" ; et si seuls des sons one-shot jouent, il lance le pattern sans les couper. Pour un « noir » sûr : un pad "
                "{\"type\": \"oneShot\", \"silence\": true}" if sounds else ""))
    if cycle_loops:
        warn(f"boucle(s) de son calée(s) « au pattern » ({', '.join(dict.fromkeys(cycle_loops))}) : quand rien ne joue, le premier "
             "appui les met seulement PRÊTES" + (f", et quand un clic, un rythme ou un looper tourne, elles attendent la fin du "
             f"pattern (jusqu'à {cycle_wait})" if grid_used else "") + ". Pour une ambiance / un bruitage : \"instant\": true")
    # Une boucle capte l'entrée telle qu'on l'entend : il faut de quoi l'allumer, sur la même face.
    for bk in banks:
        for face, lst in (("", bk["pads"]), (" (face B)", bk["padsB"])):
            lanes = {p["loopLane"] for p in lst if p["mode"] == "looper"}
            for lane, label, hint in (("instrument", "guitare / basse", "fxPick, fxCycle ou fxBypass"),
                                      ("voice", "voix", "voicePick, voiceCycle ou effectBypassVoice")):
                if lanes & {lane, "both"} and not any(p["mode"] in INPUT_PADS[lane] and p.get("fxOnInput", True) for p in lst):
                    warn(f"banque {bk['name']}{face} : une boucle {label}, mais aucun pad pour allumer cette entrée sur cette face "
                         f"— sans pad d'effet (ou BYPASS) allumé, on ne s'entend pas et la boucle peut être vide. Ajouter {hint}")
    # La mesure d'un groove d'usine et celle de sa banque ; un rythme qui se coupe net à côté de boucles.
    abrupt = []
    for bk in banks:
        bank_sig = bk.get("tempo", {}).get("signatureRaw", sig)
        for p in bk["pads"] + bk["padsB"]:
            tc = p.get("tempoConfig") or {}
            used = [g for g in p["fxCycle"] if g != NONE_ID] if p["mode"] == "rhythmCycle" else (
                [tc.get("themeID")] if p["mode"] in ("playTempo", "setTempo") and tc.get("usesRhythm") else [])
            for g in used:
                gs = (grooves.get(g) or {}).get("sig") if grooves else None
                if gs and gs != bank_sig:
                    warn(f"banque {bk['name']} · « {p['label'] or g} » : le groove {g!r} est en {gs}, le soundboard en {bank_sig} — il se "
                         f"décalera des boucles et du pattern. Écrire \"signature\": \"{gs}\" ou choisir un groove en {bank_sig}")
            if used and p["mode"] != "setTempo" and p["tempoStop"] == "immediate":
                abrupt.append(p["label"] or g)
    if abrupt and any(p["mode"] == "looper" for _, p in every):
        warn(f"rythme(s) réglé(s) « au clic » d'usine ({', '.join(dict.fromkeys(abrupt))}) : à côté de boucles, il part à la mesure "
             "suivante et se COUPE NET à l'appui. Pour changer au pattern : \"settings\": {\"tempoLaunch\": \"cycle\", "
             "\"tempoStop\": \"cycle\"}")
    if midi_lanes:
        warn(f"voie « MIDI / Instrument » ({', '.join(dict.fromkeys(midi_lanes))}) : proposée sur Mac et PC, pas sur iPad")
    if monitor_pads:
        names = ", ".join(dict.fromkeys(monitor_pads))
        warn(f"« Retour perso » ({names}) : le retour perso est DÉSACTIVÉ d'usine — tant qu'il n'est pas configuré, "
             "ces pads sortent avec les sons (le clic partirait dans la sono)")
        stats["toChoose"].append(("soundboard", names, "configurer le retour perso : bouton « Monitor » en haut du "
                                  "soundboard — Mac : 2ᵉ périphérique ou paire de sorties 3/4… ; iPad et PC : une paire 3/4… "
                                  "de l'interface (bouton visible seulement si elle a plus de 2 sorties ; sinon pas de "
                                  "retour perso possible : utiliser un casque séparé ou ne pas lancer le clic)"))
    if any(p["mode"] == "looper" for _, p in every) and any(p["exclusive"] for _, p in every):
        warn("un pad « exclusive » coupe AUSSI les pistes du looper qui tournent (pas le clic ni les rythmes)")

    project = {
        "id": uid("project"),
        "name": name,
        "banks": banks,
        "createdAt": time.time() - 978307200.0,   # secondes depuis le 1er janvier 2001 (format de date de l'app)
        "bpm": bpm,
        "signatureRaw": sig,
        "bpmCalibrated": bool(desc.get("bpmCalibrated", "bpm" in desc or "tempo" in banks[0])),
        "cycleBars": cycle_bars,
        # Reprises d'anciens fichiers déjà « faites » : sinon l'app réécrirait nos réglages au 1er chargement.
        "cycleStartDefaulted": True, "cycleStartForced": True, "unityVolumeDefaulted": True,
        "looperModeRaw": modes["looperMode"],
        "faceSwitchRaw": modes["faceSwitch"],
        "faceGhostTapRaw": modes["faceGhostTap"],
        "configStates": states, "savedMacros": [], "lastBankIndex": 0,
    }
    # Le texte « Infos soundboard » : l'app l'ouvre d'elle-même à la 1re ouverture du soundboard (« Ne plus afficher »).
    with collect:
        if "info" in desc and coerce("info", S, desc["info"], "soundboard", None).strip():
            project["info"] = desc["info"]
    if program:
        project["macroProgram"] = program
        project["info"] = (project.get("info", "").rstrip() + "\n\n▶ " + program_text(places)).strip()
        stats["program"] = places
    if not str(desc.get("info") or "").strip():
        warn("pas de \"info\" : le bouton « Infos soundboard » sera vide — décris ce que permet ce soundboard et ce "
             "que fait chaque pad (l'app l'affiche à la 1re ouverture)")
    with collect:
        if desc.get("primaryLoopPad"):
            ref = str(desc["primaryLoopPad"]).lstrip("@")
            bn, _, sl = ref.rpartition(":")
            pid = ids[(bank_ref(bn, "primaryLoopPad") if bn else 0, "n", slot_index(sl, "primaryLoopPad"))]
            if by_id[pid]["mode"] != "looper":
                raise Fail(f"primaryLoopPad : {desc['primaryLoopPad']!r} n'est pas un pad looper")
            project["primaryLoopPadID"] = pid
    if collect.errors:
        errors = list(dict.fromkeys(collect.errors))
        raise Fail(f"{len(errors)} erreur(s) :\n  - " + "\n  - ".join(errors))
    stats["configured"] = sum(1 for _, p in every if p["mode"] != "oneShot" or p["label"] or p.get("clipFile"))
    return project, clips


def check_groove(gid, grooves, warn, where):
    if grooves and gid not in grooves:
        warn(f"{where} : groove {gid!r} absent de la bibliothèque d'usine — OK seulement si l'utilisateur l'a importé sur SON "
             "appareil (voir --list grooves)")


def check_preset(pid, mode, presets, warn, where):
    if not presets:
        return
    lane = PRESET_LANE.get(mode)
    p = presets.get(pid)
    if p is None:
        warn(f"{where} : son d'effet {pid!r} absent de la banque d'usine — OK seulement si c'est un effet "
             "créé par l'utilisateur sur SON appareil (voir --list presets)")
    elif lane and lane not in p["lanes"]:
        raise Fail(f"{where} : {pid!r} est un son d'usine de la voie {'/'.join(p['lanes']) or '?'}, ce pad est de la voie {lane} "
                   f"(voir --list presets {lane})")


def safe_name(s):
    c = re.sub(r'[/\\:?*"<>|]', "-", s).strip()
    return c or "soundboard"


def write_zip(project, clips, out_path, stable=False):
    root = safe_name(project["name"])
    stamp = 978307200 if stable else time.time()
    manifest = {"format": "soundpilot.soundboard", "formatVersion": 1, "name": project["name"],
                "createdAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(stamp)),
                "appVersion": "make_sbpack.py", "clips": len(clips), "missingClips": []}
    files = [("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True)),
             ("soundboard.json", json.dumps(project, ensure_ascii=False, separators=(",", ":")))]
    files += [(f"clips/{n}", data) for n, data in sorted(clips.items())]
    with zipfile.ZipFile(out_path, "w") as z:
        for n, data in files:
            info = zipfile.ZipInfo(f"{root}/{n}", time.gmtime(stamp)[:6] if stable else time.localtime(stamp)[:6])
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)


# ── Relecture : ce que l'import de l'app exige ───────────────────────────────────────────────────────
def right_type(key, v):
    """Le type JSON que l'app attend pour ce réglage (un mauvais type ferait refuser tout le soundboard)."""
    kind = SETTINGS.get(key)
    if v is None or kind is None:
        return True
    if kind == B:
        return isinstance(v, bool)
    if kind in (I, D, "led"):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and (kind == D or int(v) == v)
    if kind in (S, "enum", "uuid"):
        return isinstance(v, str)
    return isinstance(v, list if isinstance(kind, list) or kind in ("cueSteps", "fxMulti") else dict)


def check_pad(p, w, names, prefix, errs, notes):
    mode = p.get("mode", "oneShot")
    if mode not in PAD_MODES:
        errs.append(f"{w} : mode {mode!r} inconnu")
    for k, v in p.items():
        if not right_type(k, v):
            errs.append(f"{w} : {k} = {v!r} : mauvais type")
        elif k in ENUMS and v is not None and v not in ENUMS[k]:
            if k in STRICT_ENUMS:
                errs.append(f"{w} : {k} = {v!r} inconnu")
            else:
                notes.append(f"{w} : {k} = {v!r} inconnu, l'app remettra sa valeur d'usine")
        elif k in ("ledOnColor", "ledOffColor") and not 0 <= v <= 10:
            errs.append(f"{w} : {k} doit être un entier 0…10")
    try:
        uuid.UUID(str(p.get("id")))
    except ValueError:
        errs.append(f"{w} : identifiant de pad illisible {p.get('id')!r}")
    if p.get("ledScheme", 0) != 2:
        notes.append(f"{w} : \"ledScheme\" n'est pas 2 — l'app remettra des couleurs de LED d'usine")
    cyc = p.get("fxCycle") or []
    if len(cyc) > MAX_CYCLE:
        notes.append(f"{w} : cycle de {len(cyc)} étapes ({MAX_CYCLE} au plus)")
    table = {"rhythmFX": RHYTHM_FX, "loopFX": LOOP_FX}.get(mode)
    if table and p.get("fxPresetID") not in table:
        notes.append(f"{w} : pad « {MODE_NAME[mode]} » " + (f"avec une recette inconnue {p['fxPresetID']!r}"
                     if p.get("fxPresetID") else "sans recette") + " : il ne fera rien")
    for k in ("clipFile", "loopFile"):
        f = p.get(k)
        if f and (".." in f or f.startswith(".")):
            errs.append(f"{w} : {k} {f!r} : nom refusé par l'import")
        elif f and f"{prefix}/clips/{f}".lstrip("/") not in names:
            errs.append(f"{w} : {k} {f!r} absent de clips/")


def check_package(path):
    """Refait les contrôles de l'import + ceux qui feraient échouer la lecture. → (erreurs, remarques)"""
    errs, notes = [], []
    with open(path, "rb") as f:
        if f.read(4) != b"PK\x03\x04":
            return ["ce n'est pas un ZIP (le fichier doit commencer par PK\\x03\\x04)"], notes
    try:
        with zipfile.ZipFile(path) as z:
            infos = [i for i in z.infolist() if "__MACOSX" not in i.filename and not i.filename.endswith("/")]
            for i in infos:
                if i.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                    errs.append(f"{i.filename} : compression {i.compress_type} non lue par l'app (seulement stocké / deflate)")
            sb = [i for i in infos if os.path.basename(i.filename) == "soundboard.json"]
            if not sb:
                return errs + ["aucun soundboard.json dans le paquet"], notes
            prefix = os.path.dirname(sb[0].filename)
            names = {i.filename for i in infos}
            proj = json.loads(z.read(sb[0]).decode("utf-8"))
    except (zipfile.BadZipFile, ValueError, NotImplementedError) as e:
        return errs + [f"paquet illisible : {e}"], notes
    if not isinstance(proj, dict) or not isinstance(proj.get("banks"), list) or not proj["banks"]:
        return errs + ["soundboard.json : « banks » absent ou vide (l'import le refuse)"], notes
    if "createdAt" in proj and not isinstance(proj["createdAt"], (int, float)):
        errs.append("createdAt doit être un NOMBRE (secondes depuis 2001), pas une date en texte")
    pads = {}
    for bank in proj["banks"]:
        for face in ("pads", "padsB"):
            lst = bank.get(face) or []
            if (face == "pads" or lst) and len(lst) != PAD_COUNT:
                errs.append(f"banque {bank.get('name')} : {'face B de ' if face == 'padsB' else ''}{len(lst)} pads au lieu de {PAD_COUNT}")
            for j, p in enumerate(lst):
                w = f"banque {bank.get('name')}{' · face B' if face == 'padsB' else ''} · pad {SLOTS[j] if j < PAD_COUNT else j + 1}"
                check_pad(p, w, names, prefix, errs, notes)
                if p.get("id") in pads:
                    errs.append(f"{w} : identifiant de pad en double")
                pads[p.get("id")] = (p, w)
    states = {s.get("id"): s for s in proj.get("configStates") or [] if isinstance(s, dict)}
    for s in states.values():
        for e in s.get("entries") or []:
            if e.get("padID") not in pads:
                notes.append(f"instantané « {s.get('name')} » : un de ses pads n'existe pas dans le soundboard")
    for p, w in pads.values():
        refs = [p.get(k) for k in ("tapLaunchPadID", "loopFunctionPadID", "rhythmCueTarget", "inPhaseLink")]
        refs += [x for k in ("recSourcePads", "countInLaunchPadIDs", "fxPadTargets") for x in p.get(k) or []]
        if any(r and r not in pads for r in refs):
            notes.append(f"{w} : il vise un pad qui n'existe pas dans le soundboard")
        if p.get("mode") in ("configCycle", "configState") and any(
                x not in states and x != NONE_ID for x in p.get("fxCycle") or []):
            notes.append(f"{w} : il cite un instantané absent du soundboard")
    return errs, notes


def install_pc(project, clips, data_dir):
    """PC : ajoute le soundboard dans <données>/sampler/soundboard.json (APP FERMÉE), avec sauvegarde."""
    sampler = os.path.join(data_dir, "sampler")
    index = os.path.join(sampler, "soundboard.json")
    if not os.path.isdir(data_dir):
        raise Fail(f"dossier de données introuvable : {data_dir}")
    os.makedirs(os.path.join(sampler, "clips"), exist_ok=True)
    existing = []
    if os.path.exists(index):
        with open(index, "rb") as f:
            raw = f.read()
        try:
            existing = json.loads(raw.decode("utf-8"))
            assert isinstance(existing, list)
        except Exception:  # noqa: BLE001
            raise Fail("soundboard.json existant illisible : rien n'est écrit")
        backup = index + time.strftime(".avant-import-%Y%m%d-%H%M%S.json")
        with open(backup, "wb") as f:
            f.write(raw)
        print(f"sauvegarde : {backup}")
    for n, data in clips.items():
        dest = os.path.join(sampler, "clips", n)
        if not os.path.exists(dest):
            with open(dest, "wb") as f:
                f.write(data)
    existing.append(project)
    tmp = index + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, index)
    print(f"ajouté à {index} ({len(existing)} soundboard(s))")


def list_things(what, arg, catalog):
    """Chaque liste montre EXACTEMENT ce qu'on écrit dans une description (1ʳᵉ colonne)."""
    def keep(*txt):
        return not arg or any(plain(arg) in plain(t) for t in txt)

    def rows(table, width=24):
        for k, n in table.items():
            if keep(k, n):
                print(f"{k:{width}s} {n}")

    if what == "types":
        print("# valeur de \"type\" (types bruts ; les outils de --list tools posent en plus leurs réglages)")
        for cat, table in PAD_TYPES.items():
            print(f"\n{cat}")
            for k, n in table.items():
                if keep(k, n, cat):
                    old = "   (plus proposé dans l'app)" if k in RETIRED_MODES or k == "overdub" else \
                        "   (pad d'essai)" if k in MEASURE_MODES else ""
                    print(f"  {k:20s} {n}{old}")
                    if k == "looper":
                        print(f"  {MASTER_LOOP:20s} Loop maître (une piste de looper dont la durée donne le tempo ; un seul)")
    elif what == "tools":
        print("# valeur de \"type\" → type de pad posé · voie   (nom posé si \"label\" absent)")
        for k, (mode, lane, _, lab) in TOOLS.items():
            if keep(k, mode, lab):
                print(f"{k:14s} → {mode}{' · ' + lane if lane else ''}  ({lab})")
    elif what == "leds":
        print("# \"led\": {\"on\": …, \"off\": …, \"blink\": true}")
        print(", ".join(LED))
    elif what == "settings":
        print("# clés de \"settings\" (type ou valeurs permises) ; uuid = référence \"@3\" / \"@B:3\" / \"@3b\"")
        for k in sorted(SETTINGS):
            kind = SETTINGS[k]
            txt = ", ".join(ENUMS[k]) if kind == "enum" else f"liste de {kind[0]}" if isinstance(kind, list) else kind
            if k in BOUNDS:
                txt += f"  {BOUNDS[k][0]}…{BOUNDS[k][1]}"
            if k in CHOICES:
                txt += "  parmi " + ", ".join(CHOICES[k])
            if keep(k):
                print(f"{k:28s} {txt}")
        if not arg:
            print("\n# tempoConfig (ou raccourcis du pad : click, kit, groove, subdivision, swing, mute, drumFX)")
            for k, v in (("clickVoiceRaw / click", ", ".join(CLICK_VOICES)),
                         ("kitRaw / kit", ", ".join(KITS) + "   (gs = batterie de la banque de l'app)"),
                         ("themeID / groove", "voir --list grooves"), ("subdivision", "1 (noire) … 4"),
                         ("swing", "0 (droit) … 0.6 ; 0.33 = ternaire"), ("usesRhythm", "true = groove, false = clic"),
                         ("partFXID / drumFX", "voir --list rhythmfx"),
                         ("mutedParts / mute", "somme de " + ", ".join(f"{n} {v}" for n, v in DRUM_PARTS.items()))):
                print(f"{k:28s} {v}")
    elif what == "rhythmfx":
        print("# \"preset\" d'un pad rhythmFX, \"drumFX\" d'un pad rythme")
        rows(RHYTHM_FX)
    elif what == "loopfx":
        print("# \"preset\" d'un pad loopFX (d- : pensées pour la batterie, s- : pour le synthé ; toutes vont partout)")
        rows(LOOP_FX)
    elif what == "pedals":
        print("# \"preset\" d'un pad pedalPreset, \"cycle\" d'un pad pedalCycle ; deux pédales : \"cryBaby|volumeSwell\"")
        rows(PEDAL_PRESETS)
    elif what == "instruments":
        print("# \"instrument\" (fxMidi, looper \"lane\": \"midi\", solo)")
        rows(GS_VOICES)
        print("\n# \"chord\"")
        rows(GS_CHORDS)
    elif what == "gestures":
        for title, table in (("\"commands\" d'un pad controller", COMMANDS), ("\"steps\" d'un pad rhythmCue : action@moment", CUE_ACTIONS),
                             ("\"gestures\" d'un pad rhythmControl : action@moment", CTL_ACTIONS), ("moments", MOMENTS),
                             ("\"solo\": {\"style\": …}", SOLO_STYLES), ("\"solo\": {\"scale\": …}", SOLO_SCALES)):
            print(f"# {title}")
            rows(table, 14)
            print()
        print("# \"gestures\" d'un pad lyrics :", ", ".join(LYRICS))
        print("# \"gestures\" d'un pad looper :", ", ".join(LOOP_ACTIONS))
        print("# \"gestures\" d'un pad volume ou tempoNudge :", ", ".join(NUDGE))
    elif what not in ("presets", "grooves", "samples", "loops"):
        print("à lister : types, tools, leds, settings, presets, grooves, rhythmfx, loopfx, pedals, instruments, gestures, "
              "samples, loops — chacun accepte un FILTRE")
        return 2
    elif not catalog:
        print("catalog.json absent")
        return 1
    elif what == "presets":
        print("# \"preset\" / \"cycle\" → id · rubrique · nom (voie : guitar, voice, synth, drums)")
        exact = arg and any(arg in p["lanes"] or arg == p["cat"] for p in catalog["presets"])
        for p in catalog["presets"]:
            if (arg in p["lanes"] or arg == p["cat"]) if exact else keep(p["id"], p["name"], p["sub"]):
                print(f"{p['id']:34s} {p['cat']:16s} {p['name']} — {p['sub']}")
    elif what == "grooves":
        print("# \"groove\" / \"cycle\" (rhythmCycle) → id · mesure · tempo conseillé · nom")
        for g in catalog["grooves"]:
            if keep(g["id"], g["name"]) or arg == g["sig"]:
                print(f"{g['id']:22s} {g['sig']:5s} {g['bpm']:4g}  {g['name']}")
    else:
        key, cats = ("librarySamples", SAMPLE_CATS) if what == "samples" else ("libraryLoops", LOOP_CATS)
        onglet = "Sons" if what == "samples" else "Boucles"
        print(f"# \"library\" : copier la 1ʳᵉ colonne telle quelle (onglet « {onglet} » de la Bibliothèque).")
        print("# Rubriques : " + ", ".join(cats.values()))
        print("# (l'id entre crochets est accepté aussi, mais l'utilisateur ne le voit jamais dans l'app)")
        for s in catalog[key]:
            cat = cats.get(s["cat"], s["cat"])
            if keep(s["cat"], cat, s["name"]):
                extra = f"  {s['bpm']} BPM, {s['bars']} mes." if what == "loops" else ""
                print(f"{cat + ' › ' + s['name']:48s} [{s['id']}]{extra}")
    return 0


def main():
    ap = argparse.ArgumentParser(
        description="Fabrique (et vérifie) un soundboard SoundSetGo importable (.sbpack).",
        formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("description", nargs="?", help="description JSON du soundboard")
    ap.add_argument("sortie", nargs="?", help="fichier .sbpack à écrire")
    ap.add_argument("--check", metavar="SBPACK", help="relit un .sbpack avec les contrôles de l'import de l'app")
    ap.add_argument("--list", nargs="+", metavar="QUOI",
                    help="types | tools | leds | settings | presets | grooves | rhythmfx | loopfx | pedals | instruments | "
                         "gestures | samples | loops, puis un filtre facultatif")
    ap.add_argument("--install-pc", nargs="?", const="", metavar="DOSSIER",
                    help="secours pour un PC sans le menu « Importer un soundboard… » (app FERMÉE) : ajoute le soundboard au "
                         "dossier de données (défaut %%LOCALAPPDATA%%\\SoundPilot)")
    ap.add_argument("--stable-ids", action="store_true", help="identifiants et dates reproductibles (exemples)")
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    a = ap.parse_args()
    catalog = load_catalog()
    if a.list:
        return list_things(a.list[0], " ".join(a.list[1:]) or None, catalog)
    if a.check:
        try:
            errs, notes = check_package(a.check)
        except OSError as e:
            errs, notes = [str(e)], []
        for n in notes:
            print("remarque :", n)
        for e in errs:
            print("ERREUR :", e)
        print("OK" if not errs else f"{len(errs)} erreur(s)")
        return 1 if errs else 0
    if not a.description or (not a.sortie and a.install_pc is None):
        ap.print_help()
        return 2
    warnings, stats = [], {}
    try:
        with open(a.description, encoding="utf-8") as f:
            desc = json.load(f)
        if a.stable_ids and isinstance(desc, dict):
            desc["stableIDs"] = True
        project, clips = build(desc, os.path.dirname(os.path.abspath(a.description)), catalog,
                               warnings.append, stats)
        if a.stable_ids:
            project["createdAt"] = 0.0
        if a.sortie:
            write_zip(project, clips, a.sortie, a.stable_ids)
            errs, notes = check_package(a.sortie)
            warnings += [n for n in notes if "sans recette" not in n]
            if errs:
                raise Fail("paquet invalide :\n  " + "\n  ".join(errs))
        if a.install_pc is not None:
            d = a.install_pc or os.path.join(os.environ.get("LOCALAPPDATA", ""), "SoundPilot")
            install_pc(project, clips, d)
    except (Fail, OSError, ValueError) as e:
        for w in warnings:
            print("attention :", w)
        print("ERREUR :", e)
        return 1
    for w in dict.fromkeys(warnings):
        print("attention :", w)
    todo = stats.get("toChoose", [])
    if a.sortie:
        print(f"OK — {a.sortie} : « {project['name']} », {len(project['banks'])} banque(s), "
              f"{stats.get('configured', 0)} pad(s) configuré(s) (faces B comprises), "
              f"{len(clips)} son(s) embarqué(s), {len(todo)} pad(s) dont le contenu est à choisir dans l'app")
        print("Import : menu du soundboard (son nom, en haut) › « Importer un soundboard… » (Mac, iPad, PC)")
    if stats.get("program"):
        print("Programme :", " · ".join(f"{n} {b}" for _, _, n, b in stats["program"]), "(mesures) — « Tout relancer » le joue")
    if todo:
        print("À faire dans l'app après l'import (⚙ du pad › Configurer le pad) :")
        for where, label, what in todo:
            print(f"  - {where} « {label} » : {what}")
    if stats.get("needsFile"):
        print("Fichiers de l'utilisateur (« Choisir un fichier son ») : Mac — n'importe quel dossier (Finder) ;"
              " iPad — app Fichiers (Sur mon iPad, iCloud Drive…) : les morceaux de l'app Musique n'y sont pas, il faut un"
              " fichier ; PC — la boîte « Ouvrir » de Windows.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
