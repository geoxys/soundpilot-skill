#!/usr/bin/env python3
"""Valide les fichiers de rythme et d'accompagnement de SoundPilot, sans dépendance.

    python validate_rhythm.py fichier.sprhythm [autre.spsong grille.cho …]
    python validate_rhythm.py --list-grooves [mots…]    # les grooves intégrés (id, mesure, pas, tempo, nom) ;
                                                        # chaque mot filtre : « reggae », « 6/8 », « long »…

Formats reconnus par l'extension :
  .sprhythm / .json  rythmes de batterie
  .spsong            un accompagnement complet
  .cho .crd .pro .chopro .chordpro .txt   grille d'accords ChordPro
Les trois s'importent dans l'app par : module Accompagnement → menu « Importer / Exporter ».

Pour chaque fichier importable, un RÉSUMÉ dit ce que l'app jouera (nom, tempo, groove et mesure, structure,
accords, fin) : relis-le, c'est le meilleur contrôle. ✗ = erreur, ⚠ = avertissement, ℹ = remarque.

Code de sortie : 0 = tout est importable, 1 = au moins une ERREUR. Les AVERTISSEMENTS n'empêchent pas
l'import mais signalent un résultat probablement pas voulu : corrige-les aussi, sauf si c'est voulu.

Les rythmes passés sur la même ligne de commande comptent comme importés : un .spsong peut donc
s'appuyer sur un groove perso d'un .sprhythm validé en même temps.

Règles tirées du code de l'app (version 1.4, 2026-12) :
- .sprhythm : décodeur SYNTHÉTISÉ → CHAQUE clé est exigée (version, patterns ; et pour chaque motif
  id, name, styles, signature, stepsPerBar, bars, bpm, lanes, fill), sinon le fichier ENTIER est refusé.
- .spsong : décodeur tolérant → toute clé peut manquer ou valoir null (valeur par défaut), mais une clé
  PRÉSENTE au mauvais type ou avec une valeur inconnue fait refuser le fichier entier.
"""
import json
import math
import re
import sys
import uuid
from pathlib import Path

# ---------------------------------------------------------------------------------------------------
# Identifiants connus de l'app
# ---------------------------------------------------------------------------------------------------

DRUM_VOICES = ["kick", "snare", "rim", "clap", "closedHat", "openHat", "ride", "crash",
               "tomHi", "tomMid", "tomLo", "cowbell", "congaHi", "congaLo", "clave", "shaker", "tambourine"]
# Durée d'une mesure en NOIRES (le BPM de l'app est toujours la noire).
SIGNATURES = {"2/4": 2, "3/4": 3, "4/4": 4, "5/4": 5, "7/4": 7, "6/8": 3, "7/8": 3.5, "9/8": 4.5, "12/8": 6}
KITS = ["tr808", "tr909", "analog", "acoustic", "percussion"]
VARIANTS = ["base", "intro", "variante", "refrain", "light", "theEnd", "fill2", "variante2"]
INTRO_STYLES = ["count", "toms", "cymbals"]
LAUNCH_HITS = ["crash", "ride", "openHat", "clap", "cowbell", "tom"]
INSTRUMENTS = {  # instrument → famille
    "piano": "keyboard", "pianoBright": "keyboard", "rhodes": "keyboard", "organ": "keyboard", "pad": "keyboard",
    "guitarNylon": "guitar", "guitarSteel": "guitar", "guitarClean": "guitar",
    "bassFinger": "bass", "bassPick": "bass",
    "strings": "strings", "synthStrings": "strings",
}
PHRASINGS_MELODIC = [
    "sustained", "halves", "quarters", "eighths", "popOneThree",
    "arpUp", "arpUpDown", "arp16", "arpUpDown16", "arpTriplet", "arpCascade", "arpWide",
    "arpDown", "arpDownUp", "arpThirds", "arpConverge", "arpDiverge", "arpThumb", "arpTop", "arpOctaves",
    "arpDyads", "arpBallad", "arpHarp", "arpDown16", "arpTripletUpDown", "arpSextuplet", "arpDouble",
    "arpSyncopated", "arpGallop", "arpOffbeat", "arpTrance", "arpPhrase2", "arpPhrase4", "arpBuild4",
    "arpRandom",
    "alberti", "picking", "travis", "fingerstyle", "pedalTone",
    "compBossa", "skankReggae", "stabsFunk", "houseStab", "popBallad", "chuckBerry",
    "riffPower", "riffGallop", "arpEvolve8", "arpEvolve16", "riffRock16",
    "popDev1", "popDev2", "popDev3", "popDev4", "popDev5",
    "rockDev1", "rockDev2", "rockDev3", "rockDev4", "rockDev5",
    "jazzDev1", "jazzDev2", "jazzDev3", "jazzDev4", "jazzDev5",
    "funkDev1", "funkDev2", "funkDev3", "funkDev4", "funkDev5",
    "reggaeDev1", "reggaeDev2", "reggaeDev3", "reggaeDev4", "reggaeDev5",
]
PHRASINGS_BASS = ["bassRoot", "bassRootFifth", "bassRootOctave", "bassArp", "bassPump", "bassWalking",
                  "bassFunk", "bassDisco", "bassReggae", "bassWalk8", "bassRiff16"]
QUALITIES = ["maj", "min", "dom7", "maj7", "min7", "dim", "aug", "sus4", "sus2", "six", "nine"]
SECTIONS = ["light", "couplet", "refrain", "variante"]
CLICK_VOICES = ["classic", "woodblock", "digital", "hihat", "sticks", "crossStick", "clave"]
AUTOSONG_STYLES = ["blues", "pop", "rock", "jazz", "funk", "ballad", "reggae", "country", "motown", "bossa",
                   "punk", "hardrock", "metal", "grunge", "ska", "hiphop", "electro", "disco", "indie", "gospel"]
BUNDLED_SOUNDFONT = "GeneralUser-GS"
DSL_CHARS = set("AXxmog.- ")    # A = 124, X = 110, x = 90, m = 74, o = 55, g = 36 ; « . », « - » et l'ESPACE = silence
SEPARATOR = "|"                 # ignoré par l'app : sert seulement à séparer les temps à l'œil

# Grooves intégrés, dans l'ordre de l'app : (id, mesure, styles, pas par mesure, mesures, tempo conseillé, nom).
# Le 1er style est la rubrique ; « long » = 8 / 12 / 16 mesures.
BUILTIN_GROOVES = [
    ('ec_1', '4/4', 'ecole', 16, 1, 80, 'École 1 — tou tam tou tam (pied + caisse seuls)'),
    ('ec_2', '4/4', 'ecole', 16, 1, 85, 'École 2 — tou tam tou tam'),
    ('ec_3', '4/4', 'ecole', 16, 1, 85, 'École 3 — tou tam tou tou tam (GC 1, 3, 3 et)'),
    ('ec_4', '4/4', 'ecole', 16, 1, 85, 'École 4 — tou tou tam tou tam (GC 1, 1 et, 3)'),
    ('ec_5', '4/4', 'ecole', 16, 1, 85, 'École 5 — tou tou tam tou tou tam (GC 1, 1 et, 3, 3 et)'),
    ('ec_6', '4/4', 'ecole', 16, 1, 85, 'École 6 — tou tam - tou tam (GC 1, 3 et)'),
    ('ec_7', '4/4', 'ecole', 16, 1, 85, 'École 7 — tou tam tou - tou tam (GC 1, 2 et, 3 et)'),
    ('ec_8', '4/4', 'ecole', 16, 1, 85, 'École 8 — tou tam tou tam tou (GC 1, 3, 4 et)'),
    ('ec_9', '4/4', 'ecole', 16, 1, 85, 'École 9 — tou tam tou tam-tam (CC 2, 4, 4 et)'),
    ('ec_10', '4/4', 'ecole', 16, 1, 80, 'École 10 — tou tam tou tam, charley en noires'),
    ('ec_11', '4/4', 'ecole', 16, 1, 75, 'École 11 — tou tam tou tam, charley en doubles-croches'),
    ('ec_12', '3/4', 'ecole', 12, 1, 100, 'École 12 — tou tam tam (valse 3/4)'),
    ('ec_13', '4/4', 'ecole', 12, 1, 85, 'École 13 — tou tam tou tam ternaire (shuffle)'),
    ('mt_hat2', '4/4', 'metronome', 16, 1, 120, 'Métronome — Charley seul (blanches, un temps sur 2)'),
    ('mt_hat8', '4/4', 'metronome', 16, 1, 120, 'Métronome — Charley seul (croches)'),
    ('mt_hat4', '4/4', 'metronome', 16, 1, 120, 'Métronome — Charley seul (noires)'),
    ('mt_kick2', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse (blanches, un temps sur 2)'),
    ('mt_kick4', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse (noires)'),
    ('mt_kick1', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse (rondes, un temps sur 4)'),
    ('mt_kick_hat8', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse + charley (croches)'),
    ('mt_kick_hat16', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse + charley (doubles-croches)'),
    ('mt_kick_hat4', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse + charley (noires)'),
    ('mt_kick_hatoff', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse + charley à contretemps'),
    ('mt_kick_rim', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse 1 et 3, rim 2 et 4'),
    ('mt_kick4_acc', '4/4', 'metronome', 16, 1, 120, 'Métronome — Grosse caisse, 1ᵉʳ temps accentué'),
    ('mt_ride8', '4/4', 'metronome', 16, 1, 120, 'Métronome — Ride (croches)'),
    ('mt_rim4', '4/4', 'metronome', 16, 1, 120, 'Métronome — Rim seul (noires)'),
    ('mt_shuffle', '4/4', 'metronome', 12, 1, 120, 'Métronome — Ternaire (grosse caisse + charley)'),
    ('mt_34', '3/4', 'metronome', 12, 1, 120, 'Métronome 3/4 — Grosse caisse + charley'),
    ('mt_68', '6/8', 'metronome', 12, 1, 120, 'Métronome 6/8 — Grosse caisse + charley'),
    ('rock_hard', '4/4', 'rock,metal', 16, 1, 130, 'Hard rock'),
    ('lf2_hardrock8', '4/4', 'rock,metal,long', 16, 8, 132, 'Hard rock 8 mes. (variations)'),
    ('rk_ballad68', '6/8', 'rock,ballad', 12, 1, 64, 'Rock — Ballade 6/8'),
    ('lf2_rock68_8', '6/8', 'rock,ballad,long', 12, 8, 64, 'Rock — Ballade 6/8 8 mes. (variations)'),
    ('lf2_rock_ballad16', '4/4', 'rock,ballad,long', 16, 16, 72, 'Rock — Ballade 16 mes. (variations)'),
    ('rock_basic', '4/4', 'rock', 16, 1, 110, 'Rock — Basique'),
    ('rock_bodiddley', '4/4', 'rock', 16, 2, 88, 'Rock — Bo Diddley'),
    ('rock_britpop', '4/4', 'rock', 16, 1, 118, 'Rock — Britpop'),
    ('rk_classic70', '4/4', 'rock', 16, 1, 118, 'Rock — Classique 70s'),
    ('rock_halftime', '4/4', 'rock,ballad', 16, 1, 80, 'Rock — Demi-tempo'),
    ('lf2_rock_half8', '4/4', 'rock,ballad,long', 16, 8, 84, 'Rock — Demi-tempo 8 mes. (variations)'),
    ('rock_sixteenth', '4/4', 'rock', 16, 1, 100, 'Rock — Doubles-croches'),
    ('rk_fourfloor', '4/4', 'rock', 16, 1, 128, 'Rock — Four on the floor (indie)'),
    ('rock_garage60', '4/4', 'rock', 16, 1, 150, 'Rock — Garage 60s'),
    ('rock_glam', '4/4', 'rock', 16, 1, 124, 'Rock — Glam stomp'),
    ('lf_rock8', '4/4', 'rock,long', 16, 8, 120, 'Rock — Groove 8 mes. (variations)'),
    ('lf_rock16', '4/4', 'rock,long', 16, 16, 124, 'Rock — Groove 16 mes. (variations)'),
    ('rk_grunge', '4/4', 'rock', 16, 1, 100, 'Rock — Grunge (lourd)'),
    ('rock_eights', '4/4', 'rock', 16, 1, 120, 'Rock — Huit temps'),
    ('rock_motorik', '4/4', 'rock', 16, 1, 150, 'Rock — Motorik'),
    ('rock_driving', '4/4', 'rock,punk', 16, 1, 145, 'Rock — Nerveux'),
    ('lf2_rock_drive8', '4/4', 'rock,long', 16, 8, 138, 'Rock — Nerveux 8 mes. (variations)'),
    ('rock_purdie', '4/4', 'rock,shuffle', 12, 1, 92, 'Rock — Shuffle demi-tempo'),
    ('rk_southern', '4/4', 'rock,shuffle', 12, 1, 132, 'Rock — Southern (shuffle)'),
    ('rock_stadium', '4/4', 'rock', 16, 1, 82, 'Rock — Stade'),
    ('rock_surf', '4/4', 'rock', 16, 1, 170, 'Rock — Surf'),
    ('rock_toms', '4/4', 'rock', 16, 1, 100, 'Rock — Toms'),
    ('rock_floortom', '4/4', 'rock', 16, 1, 96, 'Rock — Toms tribal'),
    ('rock_twist', '4/4', 'rock', 16, 1, 130, 'Rock — Twist (60s)'),
    ('sig_back_black', '4/4', 'signature,rock', 16, 2, 94, 'AC/DC — Back in Black'),
    ('sig_do_i_wanna', '4/4', 'signature,rock', 16, 1, 85, 'Arctic Monkeys — Do I Wanna Know?'),
    ('sig_loser', '4/4', 'signature,rock', 16, 2, 92, 'Beck — Loser'),
    ('sig_stayin_alive', '4/4', 'signature,funk,disco', 16, 1, 104, "Bee Gees — Stayin' Alive"),
    ('sig_first_date', '4/4', 'signature,punk,rock', 16, 1, 152, 'Blink-182 — First Date'),
    ('sig_sunshine', '4/4', 'signature,rock', 16, 1, 116, 'Cream — Sunshine of Your Love'),
    ('take_five', '5/4', 'signature,jazz,odd', 15, 1, 170, 'Dave Brubeck — Take Five (5/4)'),
    ('sig_fireball', '4/4', 'signature,rock', 16, 1, 160, 'Deep Purple — Fireball'),
    ('sig_hmns_verse', '4/4', 'signature,rock,metal', 16, 2, 88, 'Filter — Hey Man Nice Shot (couplet)'),
    ('sig_hmns_chorus', '4/4', 'signature,rock,metal', 16, 2, 88, 'Filter — Hey Man Nice Shot (refrain)'),
    ('sig_everlong', '4/4', 'signature,rock', 16, 2, 158, 'Foo Fighters — Everlong'),
    ('sig_lemon_tree', '4/4', 'signature,pop,shuffle', 12, 1, 143, "Fool's Garden — Lemon Tree"),
    ('sig_bamboleo', '4/4', 'signature,flamenco,latin', 16, 1, 104, 'Gipsy Kings — Bamboléo'),
    ('sig_radar_love', '4/4', 'signature,rock', 16, 2, 116, 'Golden Earring — Radar Love'),
    ('sig_cold_sweat', '4/4', 'signature,funk', 16, 2, 112, 'James Brown — Cold Sweat'),
    ('funk_funkydrummer', '4/4', 'signature,funk', 16, 2, 100, 'James Brown — Funky Drummer'),
    ('sig_folsom', '4/4', 'signature,country', 16, 1, 112, 'Johnny Cash — Folsom Prison Blues'),
    ('sig_gtbt', '4/4', 'signature,rock', 16, 1, 94, 'Led Zeppelin — Good Times Bad Times'),
    ('sig_kashmir', '4/4', 'signature,rock', 16, 2, 80, 'Led Zeppelin — Kashmir'),
    ('sig_rock_and_roll', '4/4', 'signature,rock', 16, 1, 170, 'Led Zeppelin — Rock and Roll'),
    ('sig_levee', '4/4', 'signature,rock', 16, 2, 71, 'Led Zeppelin — When the Levee Breaks'),
    ('sig_enter_sandman', '4/4', 'signature,metal', 16, 2, 123, 'Metallica — Enter Sandman'),
    ('sig_billie_jean', '4/4', 'signature,pop', 16, 1, 117, 'Michael Jackson — Billie Jean'),
    ('sig_teen_spirit', '4/4', 'signature,rock', 16, 2, 117, 'Nirvana — Smells Like Teen Spirit'),
    ('sig_50ways', '4/4', 'signature,pop', 16, 2, 100, 'Paul Simon — 50 Ways to Leave Your Lover'),
    ('sig_air_tonight', '4/4', 'signature,rock,pop', 16, 2, 96, 'Phil Collins — In the Air Tonight'),
    ('sig_money', '7/4', 'signature,rock,odd', 21, 1, 120, 'Pink Floyd — Money (7/4)'),
    ('sig_bites_dust', '4/4', 'signature,rock,funk', 16, 2, 110, 'Queen — Another One Bites the Dust'),
    ('sig_rock_you', '4/4', 'signature,rock', 16, 1, 81, 'Queen — We Will Rock You'),
    ('sig_no_one_knows', '4/4', 'signature,rock,shuffle', 12, 2, 170, 'Queens of the Stone Age — No One Knows'),
    ('sig_give_it_away', '4/4', 'signature,funk', 16, 2, 100, 'Red Hot Chili Peppers — Give It Away'),
    ('sig_tom_sawyer', '4/4', 'signature,rock', 16, 2, 88, 'Rush — Tom Sawyer'),
    ('sig_yyz', '5/4', 'signature,rock,odd', 20, 1, 100, 'Rush — YYZ'),
    ('sig_oye_como_va', '4/4', 'signature,latin', 16, 1, 120, 'Santana — Oye Como Va'),
    ('sig_spoonman', '7/4', 'signature,rock,odd', 28, 1, 132, 'Soundgarden — Spoonman'),
    ('sig_aja', '4/4', 'signature,jazz', 16, 2, 118, 'Steely Dan — Aja (Steve Gadd)'),
    ('sig_superstition', '4/4', 'signature,funk,soul', 16, 2, 100, 'Stevie Wonder — Superstition'),
    ('sig_toxicity', '6/8', 'signature,metal', 12, 1, 174, 'System of a Down — Toxicity'),
    ('sig_come_together', '4/4', 'signature,rock', 16, 2, 82, 'The Beatles — Come Together'),
    ('sig_break_through', '4/4', 'signature,rock,latin', 16, 1, 176, 'The Doors — Break On Through'),
    ('sig_message_bottle', '4/4', 'signature,rock,reggae', 16, 2, 150, 'The Police — Message in a Bottle'),
    ('sig_walking_moon', '4/4', 'signature,reggae', 16, 2, 106, 'The Police — Walking on the Moon'),
    ('sig_honky_tonk', '4/4', 'signature,rock', 16, 1, 112, 'The Rolling Stones — Honky Tonk Women'),
    ('sig_sympathy', '4/4', 'signature,rock,latin', 16, 1, 116, 'The Rolling Stones — Sympathy for the Devil'),
    ('sig_be_my_baby', '4/4', 'signature,pop,soul', 16, 1, 128, 'The Ronettes — Be My Baby'),
    ('sig_seven_nation', '4/4', 'signature,rock', 16, 1, 124, 'The White Stripes — Seven Nation Army'),
    ('sig_my_generation', '4/4', 'signature,rock', 16, 2, 192, 'The Who — My Generation'),
    ('sig_amen', '4/4', 'signature,funk,soul', 16, 4, 136, 'The Winstons — Amen, Brother (Amen break)'),
    ('sig_46and2', '4/4', 'signature,metal', 16, 2, 96, 'Tool — Forty Six & 2'),
    ('sig_africa', '4/4', 'signature,pop,afro', 16, 1, 92, 'TOTO — Africa'),
    ('sig_hold_line', '4/4', 'signature,rock,shuffle', 12, 1, 96, 'TOTO — Hold the Line'),
    ('sig_rosanna', '4/4', 'signature,rock,shuffle', 12, 2, 87, 'TOTO — Rosanna'),
    ('sig_sunday_bloody', '4/4', 'signature,rock', 16, 1, 102, 'U2 — Sunday Bloody Sunday'),
    ('sig_hot_teacher', '4/4', 'signature,rock,shuffle', 12, 1, 140, 'Van Halen — Hot for Teacher'),
    ('sig_la_grange', '4/4', 'signature,blues,shuffle', 12, 1, 160, 'ZZ Top — La Grange'),
    ('af_afrobeats', '4/4', 'afro,world', 16, 1, 104, 'Afro — Afrobeats (Nigeria)'),
    ('af_amapiano', '4/4', 'afro,house', 16, 1, 112, 'Afro — Amapiano'),
    ('af_coupedecale', '4/4', 'afro,world', 16, 1, 128, 'Afro — Coupé-décalé'),
    ('af_highlife', '4/4', 'afro,world', 16, 1, 120, 'Afro — Highlife'),
    ('af_soukous', '4/4', 'afro,world', 16, 1, 132, 'Afro — Rumba congolaise / soukous'),
    ('afrobeat', '4/4', 'afro,world', 16, 1, 110, 'Afrobeat'),
    ('lf2_afrobeat8', '4/4', 'afro,world,long', 16, 8, 112, 'Afrobeat 8 mes. (variations)'),
    ('lf_blues12', '4/4', 'blues,shuffle,long', 12, 12, 100, 'Blues — 12 mesures (shuffle)'),
    ('blues_128', '12/8', 'blues', 12, 1, 60, 'Blues — 12/8'),
    ('bl_boogie', '4/4', 'blues,shuffle', 12, 1, 140, 'Blues — Boogie'),
    ('bl_delta', '4/4', 'blues,folk', 12, 1, 90, 'Blues — Delta (stomp & claps)'),
    ('bl_jump', '4/4', 'blues,jazz', 12, 1, 160, 'Blues — Jump (swing)'),
    ('bl_slow128', '12/8', 'blues', 12, 1, 54, 'Blues — Lent 12/8'),
    ('lf_bl_slow12', '12/8', 'blues,long', 12, 12, 56, 'Blues — Lent 12/8 (12 mes.)'),
    ('lf2_slow128_8', '12/8', 'blues,long', 12, 8, 56, 'Blues — Lent 12/8 8 mes. (variations)'),
    ('bl_minor68', '6/8', 'blues', 12, 1, 60, 'Blues — Mineur lent (6/8)'),
    ('bl_rockstraight', '4/4', 'blues,rock', 16, 1, 112, 'Blues — Rock (croches droites)'),
    ('bl_rumba', '4/4', 'blues,latin', 16, 1, 100, 'Blues — Rumba blues'),
    ('lf_bl_shuffle4', '4/4', 'blues,shuffle', 12, 4, 104, 'Blues — Shuffle 4 mes. (variations)'),
    ('lf2_shuffle8', '4/4', 'blues,shuffle,long', 12, 8, 104, 'Blues — Shuffle 8 mes. (variations)'),
    ('bl_chicago', '4/4', 'blues,shuffle', 12, 1, 110, 'Blues — Shuffle Chicago'),
    ('bl_halftime', '4/4', 'blues,shuffle', 12, 1, 80, 'Blues — Shuffle demi-tempo'),
    ('bl_slowshuffle', '4/4', 'blues,shuffle', 12, 1, 72, 'Blues — Shuffle lent'),
    ('bl_texas', '4/4', 'blues,shuffle', 12, 1, 120, 'Blues — Shuffle Texas'),
    ('lf_bl_texas12', '4/4', 'blues,shuffle,long', 12, 12, 124, 'Blues — Texas shuffle (12 mes.)'),
    ('shuffle', '4/4', 'blues,shuffle', 12, 1, 96, 'Shuffle'),
    ('el_breakbeat', '4/4', 'breakbeat,dance', 16, 1, 128, 'Breakbeat (big beat)'),
    ('br_baiao', '4/4', 'brazil,latin', 16, 1, 112, 'Brésil — Baião'),
    ('br_arrasta', '4/4', 'brazil,latin', 16, 1, 140, 'Brésil — Forró arrasta-pé (rapide)'),
    ('br_partido', '4/4', 'brazil,latin', 16, 1, 98, 'Brésil — Partido alto'),
    ('br_sambareggae', '4/4', 'brazil,latin', 16, 1, 104, 'Brésil — Samba-reggae (axé)'),
    ('br_xote', '4/4', 'brazil,latin', 16, 1, 88, 'Brésil — Xote'),
    ('ce_ballad', '6/8', 'celtic,folk,ballad', 12, 1, 120, 'Celtique — Ballade (6/8)'),
    ('ce_jig', '6/8', 'celtic,folk', 12, 1, 174, 'Celtique — Jig (6/8)'),
    ('ce_punk', '4/4', 'celtic,punk', 16, 1, 184, 'Celtique — Punk celtique'),
    ('ce_reel', '4/4', 'celtic,folk', 16, 1, 200, 'Celtique — Reel (rapide)'),
    ('ce_slipjig', '9/8', 'celtic,folk,odd', 18, 1, 165, 'Celtique — Slip jig (9/8)'),
    ('ch_ballad', '4/4', 'chanson,ballad', 16, 1, 70, 'Chanson — Ballade (cross-stick)'),
    ('ch_polka', '2/4', 'chanson', 8, 1, 120, 'Chanson — Polka / flonflon (2/4)'),
    ('ch_slow128', '12/8', 'chanson,ballad', 12, 1, 64, 'Chanson — Slow (12/8)'),
    ('ch_musette', '3/4', 'chanson,waltz', 12, 1, 184, 'Chanson — Valse musette'),
    ('ch_discofox', '4/4', 'chanson,dance', 16, 1, 128, 'Variété — Disco-fox (schlager)'),
    ('ch_varpop', '4/4', 'chanson,pop', 16, 1, 118, 'Variété — Pop française (années 80)'),
    ('co_ballad', '4/4', 'country,ballad', 16, 1, 76, 'Country — Ballade (cross-stick)'),
    ('co_polka', '4/4', 'country', 16, 1, 120, 'Country — Polka / bluegrass'),
    ('co_shuffle', '4/4', 'country,shuffle', 12, 1, 116, 'Country — Shuffle'),
    ('lf_co8', '4/4', 'country,long', 16, 8, 124, 'Country — Train 8 mes. (variations)'),
    ('country_train', '4/4', 'country', 16, 1, 120, 'Country — Train beat'),
    ('co_twostep', '4/4', 'country', 16, 1, 130, 'Country — Two-step'),
    ('lf2_country16', '4/4', 'country,long', 16, 16, 126, 'Country — Two-step 16 mes. (variations)'),
    ('dh_dembow', '4/4', 'dancehall,reggae', 16, 1, 104, 'Dancehall — Dem Bow (riddim)'),
    ('dh_modern', '4/4', 'dancehall,reggae', 16, 1, 98, 'Dancehall — Moderne'),
    ('dh_ragga', '4/4', 'dancehall,reggae', 16, 1, 92, 'Ragga — Digital (années 90)'),
    ('lf2_disco8', '4/4', 'disco,funk,dance,long', 16, 8, 118, 'Disco 8 mes. (variations)'),
    ('house_dnb', '4/4', 'dnb,dance', 16, 1, 174, 'Drum & bass'),
    ('el_liquid_dnb', '4/4', 'dnb,dance', 16, 2, 174, 'Drum & bass — Liquid (2 mes.)'),
    ('el_dubstep', '4/4', 'dubstep,dance', 16, 1, 140, 'Dubstep (demi-tempo)'),
    ('fl_buleria', '12/8', 'flamenco,latin', 12, 1, 110, 'Flamenco — Bulería (compás de 12)'),
    ('fl_rumba', '4/4', 'flamenco,latin', 16, 1, 104, 'Flamenco — Rumba catalane'),
    ('fl_rumbagitane', '4/4', 'flamenco,latin', 16, 1, 128, 'Flamenco — Rumba gitane (rapide)'),
    ('fl_sevillanas', '3/4', 'flamenco,latin,waltz', 12, 1, 190, 'Flamenco — Sevillanas (3/4)'),
    ('fl_tangos', '4/4', 'flamenco,latin', 16, 1, 110, 'Flamenco — Tangos (4/4)'),
    ('fo_cajon', '4/4', 'folk', 16, 1, 96, 'Folk — Acoustique (cajón)'),
    ('lf2_folk8', '4/4', 'folk,long', 16, 8, 96, 'Folk — Acoustique 8 mes. (variations)'),
    ('fo_brushes', '4/4', 'folk,ballad', 16, 1, 72, 'Folk — Balais (ballade)'),
    ('fo_waltz', '3/4', 'folk,waltz', 12, 1, 96, 'Folk — Valse (balais)'),
    ('funk_disco', '4/4', 'funk,disco,dance', 16, 1, 120, 'Disco — Four on the floor'),
    ('funk_basic', '4/4', 'funk', 16, 1, 104, 'Funk — Basique'),
    ('funk_halftime', '4/4', 'funk', 16, 1, 98, 'Funk — Demi-tempo'),
    ('funk_sixteenth', '4/4', 'funk', 16, 1, 100, 'Funk — Doubles-croches'),
    ('funk_ghost', '4/4', 'funk', 16, 1, 96, 'Funk — Ghost notes'),
    ('lf_funk8', '4/4', 'funk,long', 16, 8, 104, 'Funk — Groove (8 mes.)'),
    ('lf2_funk16', '4/4', 'funk,long', 16, 16, 102, 'Funk — Groove 16 mes. (variations)'),
    ('funk_newjack', '4/4', 'funk,soul', 16, 1, 108, 'Funk — New jack swing'),
    ('fk_meters', '4/4', 'funk', 16, 1, 96, 'Funk — New Orleans (Meters)'),
    ('funk_pfunk', '4/4', 'funk', 16, 1, 102, 'Funk — P-funk (sur le 1)'),
    ('funk_secondline', '4/4', 'funk,world', 16, 2, 96, 'Funk — Second line'),
    ('funk_soul', '4/4', 'funk,soul', 16, 1, 112, 'Soul — Detroit 60s'),
    ('go_ballad128', '12/8', 'gospel,ballad', 12, 1, 62, 'Gospel — Ballade 12/8'),
    ('go_shout', '4/4', 'gospel', 16, 1, 150, 'Gospel — Shout (rapide)'),
    ('hh_drill', '4/4', 'hiphop,trap', 16, 1, 142, 'Drill'),
    ('hiphop_boom', '4/4', 'hiphop', 16, 1, 90, 'Hip-hop — Boom bap'),
    ('hh_boombap2', '4/4', 'hiphop', 16, 2, 90, 'Hip-hop — Boom bap (2 mes.)'),
    ('lf2_boombap8', '4/4', 'hiphop,long', 16, 8, 90, 'Hip-hop — Boom bap 8 mes. (variations)'),
    ('hh_gfunk', '4/4', 'hiphop', 16, 1, 92, 'Hip-hop — G-funk'),
    ('hh_lofi2', '4/4', 'hiphop,lofi', 16, 2, 78, 'Hip-hop — Lo-fi (2 mes.)'),
    ('lf2_lofi8', '4/4', 'hiphop,lofi,long', 16, 8, 76, 'Hip-hop — Lo-fi 8 mes. (variations)'),
    ('hiphop_modern', '4/4', 'hiphop,trap', 16, 1, 130, 'Hip-hop — Moderne'),
    ('hiphop_oldschool', '4/4', 'hiphop', 16, 1, 100, 'Hip-hop — Old school'),
    ('hiphop_lofi', '4/4', 'hiphop,lofi', 16, 1, 78, 'Lo-fi'),
    ('hiphop_trap', '4/4', 'hiphop,trap', 16, 1, 140, 'Trap'),
    ('hh_traprolls', '4/4', 'hiphop,trap', 16, 2, 140, 'Trap — Hi-hat rolls (2 mes.)'),
    ('lf2_trap8', '4/4', 'hiphop,trap,long', 16, 8, 140, 'Trap 8 mes. (variations)'),
    ('house_deep', '4/4', 'house', 16, 1, 120, 'Deep house'),
    ('house_garage', '4/4', 'house,garage', 16, 1, 132, 'Garage'),
    ('el_afrohouse', '4/4', 'house,afro,dance', 16, 1, 122, 'House — Afro house'),
    ('house_classic', '4/4', 'house,dance', 16, 1, 124, 'House — Classique'),
    ('lf_house16', '4/4', 'house,dance,long', 16, 16, 124, 'House — Montée (16 mes.)'),
    ('el_techhouse', '4/4', 'house,techno,dance', 16, 1, 125, 'House — Tech house'),
    ('lf2_house8', '4/4', 'house,dance,long', 16, 8, 124, 'House 8 mes. (variations)'),
    ('jz_afro68', '6/8', 'jazz,latin', 12, 1, 110, 'Jazz — Afro-cubain 6/8'),
    ('jz_brushballad', '4/4', 'jazz,ballad', 12, 1, 60, 'Jazz — Ballade aux balais'),
    ('jz_bebop', '4/4', 'jazz', 12, 1, 220, 'Jazz — Bebop (rapide)'),
    ('lf_jz_blues12', '4/4', 'jazz,blues,long', 12, 12, 132, 'Jazz — Blues 12 mes. (swing)'),
    ('jazz_swing', '4/4', 'jazz', 12, 1, 140, 'Jazz — Swing'),
    ('lf_jazz8', '4/4', 'jazz,long', 12, 8, 140, 'Jazz — Swing (8 mes.)'),
    ('lf2_jazz16', '4/4', 'jazz,long', 12, 16, 150, 'Jazz — Swing 16 mes. (variations)'),
    ('jz_twobeat', '4/4', 'jazz', 12, 1, 180, 'Jazz — Two-beat (New Orleans)'),
    ('jazz_waltz', '3/4', 'jazz,waltz', 12, 1, 160, 'Jazz — Valse'),
    ('lf2_jazzwaltz8', '3/4', 'jazz,waltz,long', 9, 8, 150, 'Jazz — Valse 8 mes. (variations)'),
    ('mn_bossa', '4/4', 'manouche,jazz,latin', 16, 1, 128, 'Jazz manouche — Bossa manouche'),
    ('mn_pompe', '4/4', 'manouche,jazz', 12, 1, 200, 'Jazz manouche — La pompe (swing)'),
    ('mn_slow', '4/4', 'manouche,jazz,ballad', 12, 1, 116, 'Jazz manouche — Swing lent (balais)'),
    ('mn_valse', '3/4', 'manouche,jazz,waltz', 12, 1, 180, 'Jazz manouche — Valse manouche'),
    ('bossa', '4/4', 'latin,jazz', 16, 1, 130, 'Bossa nova'),
    ('lf2_bossa8', '4/4', 'latin,jazz,long', 16, 8, 128, 'Bossa nova 8 mes. (variations)'),
    ('chacha', '4/4', 'latin', 16, 1, 120, 'Cha-cha'),
    ('lt_bachata', '4/4', 'latin', 16, 1, 128, 'Latin — Bachata'),
    ('lt_bolero', '4/4', 'latin', 16, 1, 84, 'Latin — Boléro'),
    ('lat_cumbia', '4/4', 'latin', 16, 1, 95, 'Latin — Cumbia'),
    ('lt_habanera', '4/4', 'latin', 16, 1, 116, 'Latin — Habanera / tango'),
    ('lat_mambo', '4/4', 'latin', 16, 1, 104, 'Latin — Mambo'),
    ('lat_merengue', '4/4', 'latin', 16, 1, 130, 'Latin — Merengue'),
    ('lat_rumba', '4/4', 'latin', 16, 2, 98, 'Latin — Rumba (clave 3-2)'),
    ('lat_songo', '4/4', 'latin', 16, 1, 100, 'Latin — Songo'),
    ('salsa', '4/4', 'latin', 16, 1, 96, 'Salsa'),
    ('samba', '4/4', 'latin', 16, 1, 100, 'Samba'),
    ('lf2_samba8', '4/4', 'latin,brazil,long', 16, 8, 104, 'Samba 8 mes. (variations)'),
    ('mt_blast', '4/4', 'metal', 16, 1, 180, 'Metal — Blast beat'),
    ('mt_breakdown', '4/4', 'metal', 16, 1, 120, 'Metal — Breakdown (demi-tempo)'),
    ('metal_double', '4/4', 'metal', 16, 1, 160, 'Metal — Double pédale'),
    ('mt_gallop', '4/4', 'metal', 16, 2, 150, 'Metal — Gallop (2 mes.)'),
    ('lf2_metal8', '4/4', 'metal,long', 16, 8, 150, 'Metal — Gallop 8 mes. (variations)'),
    ('mt_thrash', '4/4', 'metal', 16, 1, 175, 'Metal — Thrash (skank)'),
    ('nw_cold', '4/4', 'newwave,rock', 16, 1, 120, 'Cold wave — Boîte à rythmes'),
    ('nw_dancepunk', '4/4', 'newwave,punk,dance', 16, 1, 120, 'Dance-punk (cloche)'),
    ('nw_dancerock', '4/4', 'newwave,rock,dance', 16, 1, 128, 'New wave — Dance-rock'),
    ('nw_pop80', '4/4', 'newwave,pop', 16, 1, 116, 'New wave — Pop 80s (toms électroniques)'),
    ('nw_postpunk', '4/4', 'newwave,rock', 16, 1, 140, 'Post-punk — Toms (sec)'),
    ('groove_78', '7/8', 'odd,world', 14, 1, 130, 'Groove 7/8'),
    ('groove_68', '6/8', 'pop,ballad', 12, 1, 70, 'Groove 6/8'),
    ('pop_80s', '4/4', 'pop', 16, 1, 110, 'Pop — 80s (caisse gated)'),
    ('pop_motown', '4/4', 'pop,soul', 16, 1, 122, 'Pop — backbeat soul 60s'),
    ('pop_ballad', '4/4', 'pop,ballad', 16, 1, 72, 'Pop — Ballade'),
    ('lf_pp_ballad8', '4/4', 'pop,ballad,long', 16, 8, 72, 'Pop — Ballade 8 mes. (variations)'),
    ('pop_basic', '4/4', 'pop', 16, 1, 116, 'Pop — Basique'),
    ('pop_clap', '4/4', 'pop', 16, 1, 118, 'Pop — Claps'),
    ('pop_dance', '4/4', 'pop,dance', 16, 1, 124, 'Pop — Dance'),
    ('lf2_pop_dance8', '4/4', 'pop,dance,long', 16, 8, 122, 'Pop — Dance 8 mes. (variations)'),
    ('pop_doowop', '12/8', 'pop,ballad', 12, 1, 72, 'Pop — Doo-wop (12/8)'),
    ('lf_pop8', '4/4', 'pop,long', 16, 8, 116, 'Pop — Groove 8 mes. (variations)'),
    ('lf2_pop16', '4/4', 'pop,long', 16, 16, 112, 'Pop — Groove 16 mes. (variations)'),
    ('pop_modern', '4/4', 'pop', 16, 1, 100, 'Pop — Moderne'),
    ('pop_future', '4/4', 'pop', 16, 1, 150, 'Pop — Moderne (demi-tempo)'),
    ('pop_reggaeton', '4/4', 'pop,latin,dance', 16, 1, 95, 'Pop — Reggaeton (dembow)'),
    ('pp_shuffle', '4/4', 'pop,shuffle', 12, 1, 108, 'Pop — Shuffle léger'),
    ('lf2_pop_shuffle8', '4/4', 'pop,shuffle,long', 12, 8, 108, 'Pop — Shuffle léger 8 mes. (variations)'),
    ('pop_synthpop', '4/4', 'pop,dance', 16, 1, 120, 'Pop — Synthpop'),
    ('punk', '4/4', 'punk,rock', 16, 1, 180, 'Punk'),
    ('pk_dbeat', '4/4', 'punk,metal', 16, 1, 165, 'Punk — D-beat'),
    ('pk_hardcore', '4/4', 'punk,rock', 16, 2, 185, 'Punk — Hardcore (2 mes.)'),
    ('pk_skate', '4/4', 'punk,rock', 16, 1, 200, 'Punk — Skate (rapide)'),
    ('lf2_punk8', '4/4', 'punk,rock,long', 16, 8, 178, 'Punk 8 mes. (variations)'),
    ('rnb_90s', '4/4', 'rnb', 16, 1, 88, 'R&B — 90s (demi-tempo)'),
    ('rnb_slowjam', '4/4', 'rnb,ballad', 16, 1, 66, 'R&B — Slow jam'),
    ('mg_chaabi', '6/8', 'maghreb,world', 12, 1, 180, 'Chaâbi (6/8)'),
    ('mg_gnawa', '12/8', 'maghreb,world', 12, 1, 96, 'Gnawa (12/8, qraqeb)'),
    ('mg_maqsum', '4/4', 'maghreb,world', 16, 1, 104, 'Maghreb — Maqsoum (darbouka)'),
    ('mg_rai', '4/4', 'maghreb,world', 16, 1, 100, 'Raï — Pop raï'),
    ('mg_raib', '4/4', 'maghreb,rnb', 16, 1, 96, "Raï'n'B"),
    ('reggae_onedrop', '4/4', 'reggae', 16, 1, 74, 'Reggae — One drop'),
    ('lf_rg4', '4/4', 'reggae', 16, 4, 76, 'Reggae — One drop 4 mes. (variations)'),
    ('lf2_reggae8', '4/4', 'reggae,long', 16, 8, 76, 'Reggae — One drop 8 mes. (variations)'),
    ('reg_rockers', '4/4', 'reggae', 16, 1, 76, 'Reggae — Rockers'),
    ('rg_rocksteady', '4/4', 'reggae', 16, 1, 80, 'Reggae — Rocksteady'),
    ('reggae_steppers', '4/4', 'reggae', 16, 1, 78, 'Reggae — Steppers'),
    ('lf2_steppers8', '4/4', 'reggae,long', 16, 8, 80, 'Reggae — Steppers 8 mes. (variations)'),
    ('rb_rocknroll', '4/4', 'rockabilly,rock,shuffle', 12, 1, 168, "Rock'n'roll — 50s (shuffle)"),
    ('rb_straight', '4/4', 'rockabilly,rock', 16, 1, 166, "Rock'n'roll — Croches droites"),
    ('rb_jive', '4/4', 'rockabilly,shuffle', 12, 1, 172, "Rock'n'roll — Jive (swing 50s)"),
    ('rb_slow128', '12/8', 'rockabilly,ballad', 12, 1, 66, "Rock'n'roll — Slow 12/8 (années 50)"),
    ('rb_slap', '4/4', 'rockabilly,rock', 16, 1, 180, 'Rockabilly — Caisse claire en croches'),
    ('ska', '4/4', 'ska,reggae', 16, 1, 150, 'Ska'),
    ('lf_so4', '4/4', 'soul', 16, 4, 100, 'Soul — Groove 4 mes. (variations)'),
    ('lf2_soul8', '4/4', 'soul,long', 16, 8, 114, 'Soul — Groove 8 mes. (variations)'),
    ('so_stax', '4/4', 'soul', 16, 1, 104, 'Soul — Memphis 60s'),
    ('so_neo', '4/4', 'soul,rnb', 12, 1, 84, 'Soul — Néo-soul (swing lâche)'),
    ('so_northern', '4/4', 'soul', 16, 1, 128, 'Soul — Northern (rapide)'),
    ('house_tech', '4/4', 'techno,dance', 16, 1, 130, 'Techno'),
    ('el_techno', '4/4', 'techno,dance', 16, 2, 132, 'Techno — Driving (2 mes.)'),
    ('el_trance', '4/4', 'trance,dance', 16, 1, 138, 'Trance (uplifting)'),
    ('th_dusty', '4/4', 'triphop,hiphop', 16, 1, 88, 'Trip-hop — Break poussiéreux'),
    ('th_bristol', '4/4', 'triphop,hiphop', 16, 1, 80, 'Trip-hop — Lent (Bristol)'),
    ('th_dark', '4/4', 'triphop,hiphop', 16, 1, 72, 'Trip-hop — Sombre (demi-tempo)'),
    ('waltz', '3/4', 'waltz', 12, 1, 120, 'Valse'),
    ('lf2_waltz8', '3/4', 'waltz,long', 12, 8, 112, 'Valse 8 mes. (variations)'),
    ('zk_calypso', '4/4', 'zouk,latin', 16, 1, 110, 'Calypso'),
    ('zk_kizomba', '4/4', 'zouk,latin', 16, 1, 88, 'Kizomba'),
    ('zk_kompa', '4/4', 'zouk,latin', 16, 1, 116, 'Kompa (Haïti)'),
    ('zk_soca', '4/4', 'zouk,latin,dance', 16, 1, 156, 'Soca (Trinidad)'),
    ('zk_zouk', '4/4', 'zouk,latin', 16, 1, 124, 'Zouk — Béton (rapide)'),
    ('zk_love', '4/4', 'zouk,latin,ballad', 16, 1, 88, 'Zouk — Zouk love (lent)'),
]
BUILTIN_IDS = {g[0] for g in BUILTIN_GROOVES}
RESERVED_IDS = BUILTIN_IDS | {"accomp_only"}     # « accomp_only » = motif muet interne


# ---------------------------------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------------------------------

class Report:
    def __init__(self, name):
        self.name, self.errors, self.warnings, self.notes, self.info = name, [], [], [], None

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}" if where else msg)

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}" if where else msg)

    def note(self, where, msg):
        self.notes.append(f"{where}: {msg}" if where else msg)


def is_int(v):
    """Entier JSON (l'app accepte aussi 120.0, pas 120.5)."""
    if isinstance(v, bool):
        return False
    return isinstance(v, int) or (isinstance(v, float) and math.isfinite(v) and v.is_integer())


def is_num(v):
    return (isinstance(v, (int, float)) and not isinstance(v, bool)) and math.isfinite(v)


def _no_constants(name):
    raise ValueError(f"valeur {name} interdite en JSON")


def load_json(path, rep):
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        rep.warn("", "fichier commençant par un BOM UTF-8 : préfère de l'UTF-8 sans BOM")
        raw = raw[3:]
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        rep.err("", "le fichier n'est pas en UTF-8")
        return None
    try:
        return json.loads(text, parse_constant=_no_constants)
    except (json.JSONDecodeError, ValueError) as e:
        rep.err("", f"JSON invalide : {e}")
        return None


def check_enum(rep, where, value, allowed, nullable=False):
    if value is None:
        if not nullable:
            rep.err(where, "null interdit ici")
        return False
    if not isinstance(value, str) or value not in allowed:
        rep.err(where, f"valeur inconnue {value!r} (attendu : {', '.join(allowed)})")
        return False
    return True


# ---------------------------------------------------------------------------------------------------
# .sprhythm
# ---------------------------------------------------------------------------------------------------

PATTERN_KEYS = ["id", "name", "styles", "signature", "stepsPerBar", "bars", "bpm", "lanes", "fill"]


def check_lanes(rep, where, lanes, length, required_hit):
    if not isinstance(lanes, dict):
        rep.err(where, "doit être un objet { voix: \"grille\" }")
        return 0
    known, hits = 0, 0
    for voice, grid in lanes.items():
        w = f"{where}.{voice}"
        if not isinstance(grid, str):
            rep.err(w, "la grille doit être une chaîne (ex. \"X...x...\")")
            continue
        if voice not in DRUM_VOICES:
            rep.warn(w, f"voix inconnue, IGNORÉE par l'app (voix : {', '.join(DRUM_VOICES)})")
            continue
        known += 1
        grid = grid.replace(SEPARATOR, "")
        bad = sorted(set(grid) - DSL_CHARS)
        if bad:
            rep.err(w, f"caractères {''.join(bad)!r} : l'app les SUPPRIME sans rien jouer (seuls A X x m o g "
                       "pour frapper, . - ou espace pour un silence, | pour séparer les temps)")
        if len(grid) != length:
            hint = " — attention, l'ESPACE compte comme un pas de silence (sépare avec « | »)" if " " in grid else ""
            rep.err(w, f"{len(grid)} pas au lieu de {length}{hint}")
        hits += sum(1 for c in grid if c in "AXxmog")
    if required_hit and known == 0:
        rep.err(where, "aucune voix reconnue : l'app écarterait ce motif")
    elif required_hit and hits == 0:
        rep.warn(where, "aucune frappe : le motif est muet")
    return known


def validate_rhythm(path, rep, user_ids):
    data = load_json(path, rep)
    if data is None:
        return
    if not isinstance(data, dict):
        rep.err("", "la racine doit être un objet { \"version\": 1, \"patterns\": [ … ] }")
        return
    for k in ("version", "patterns"):
        if k not in data:
            rep.err("", f"clé « {k} » manquante : TOUT le fichier serait refusé")
    if "version" in data and not is_int(data["version"]):
        rep.err("version", "doit être un entier (1)")
    pats = data.get("patterns")
    if not isinstance(pats, list) or not pats:
        if "patterns" in data:
            rep.err("patterns", "doit être une liste non vide")
        return
    seen = set()
    summary = []
    rep.info = summary
    for i, p in enumerate(pats):
        where = f"patterns[{i}]"
        if not isinstance(p, dict):
            rep.err(where, "doit être un objet")
            continue
        for k in PATTERN_KEYS:
            if k not in p:
                rep.err(where, f"clé « {k} » manquante : TOUT le fichier serait refusé "
                               "(mettre \"fill\": {} ou \"styles\": [] si vide)")
        extra = [k for k in p if k not in PATTERN_KEYS]
        if extra:
            rep.warn(where, f"clés ignorées par l'app : {', '.join(extra)}")
        pid = p.get("id")
        if not isinstance(pid, str) or not pid.strip():
            rep.err(f"{where}.id", "chaîne non vide exigée")
        else:
            where = f"patterns[{i}] ({pid})"
            if pid in RESERVED_IDS:
                rep.err(f"{where}.id", "identifiant d'un groove INTÉGRÉ : le rythme importé serait ignoré sans un mot")
            if pid in seen:
                rep.err(f"{where}.id", "identifiant en double dans le fichier (seul le premier compterait)")
            seen.add(pid)
            if not re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", pid):
                rep.warn(f"{where}.id", "préfère minuscules, chiffres, « _ », « - » ou « . » (ex. perso_pop_2mes)")
            if not pid.startswith(("perso", "user", "my")):
                rep.warn(f"{where}.id", "préfixe conseillé « perso_ » pour ne jamais croiser un futur groove intégré")
            user_ids[pid] = (p.get("signature", "?"), p.get("bars", 1), p.get("stepsPerBar", 16))
        if "name" in p and (not isinstance(p["name"], str) or not p["name"].strip()):
            rep.err(f"{where}.name", "chaîne non vide exigée")
        styles = p.get("styles")
        if "styles" in p:
            if not isinstance(styles, list) or not all(isinstance(s, str) for s in styles):
                rep.err(f"{where}.styles", "liste de chaînes exigée")
            elif not styles:
                rep.warn(f"{where}.styles", "vide : le motif sera rangé dans la rubrique « — »")
        sig = p.get("signature")
        sig_ok = "signature" in p and check_enum(rep, f"{where}.signature", sig, list(SIGNATURES))
        steps, bars, bpm = p.get("stepsPerBar"), p.get("bars"), p.get("bpm")
        steps_ok = is_int(steps) and 1 <= steps <= 96
        if "stepsPerBar" in p and not steps_ok:
            rep.err(f"{where}.stepsPerBar", "entier de 1 à 96 exigé (16 en 4/4 binaire, 12 en ternaire…)")
        bars_ok = is_int(bars) and 1 <= bars <= 64
        if "bars" in p and not bars_ok:
            rep.err(f"{where}.bars", "entier de 1 à 64 exigé")
        if "bpm" in p:
            if not is_int(bpm):
                rep.err(f"{where}.bpm", "entier exigé (pas de décimale)")
            elif not 30 <= bpm <= 300:
                rep.warn(f"{where}.bpm", "hors de la plage du curseur de l'app (30…300)")
        if sig_ok and steps_ok:
            per_quarter = steps / SIGNATURES[sig]
            if abs(per_quarter - round(per_quarter)) > 1e-9:
                rep.warn(f"{where}.stepsPerBar", f"{steps} pas en {sig} ne tombent pas sur la noire "
                                                 f"({per_quarter:g} pas par noire) : vérifie la grille")
        length = steps * bars if (steps_ok and bars_ok) else -1
        if "lanes" in p:
            check_lanes(rep, f"{where}.lanes", p["lanes"], length, True)
        if "fill" in p:
            if isinstance(p["fill"], dict) and not p["fill"]:
                rep.warn(f"{where}.fill", "vide : le break sera muet")
            check_lanes(rep, f"{where}.fill", p["fill"], steps if steps_ok else -1, False)
        voices = [v for v in (p.get("lanes") or {}) if v in DRUM_VOICES] if isinstance(p.get("lanes"), dict) else []
        cat = (styles[0] if isinstance(styles, list) and styles and isinstance(styles[0], str) else "—")
        summary.append(f"rythme « {p.get('name', '?')} » ({pid}) · {sig} · {steps} pas × {bars} mes. · {bpm} BPM · "
                       f"rubrique {cat} · voix : {', '.join(voices) or 'aucune'} · break : "
                       f"{'oui' if isinstance(p.get('fill'), dict) and p['fill'] else 'muet'}")


# ---------------------------------------------------------------------------------------------------
# .spsong (RhythmPreset)
# ---------------------------------------------------------------------------------------------------

SONG_KEYS = ["id", "name", "bpm", "patternID", "kit", "soundFont", "variant", "autoBreakBars", "autoEndBars",
             "loopProgram", "endProgramWithFill", "program", "accompEnabled", "accompInstrument",
             "accompVariation", "accompPhrasing", "accompProgression", "rhythmVolume", "accompVolume",
             "accompFX", "launchHit", "introStyle", "clickMode", "signatureRaw", "clickVoiceRaw",
             "subdivision", "swing", "clickPatternPerBeat", "clickPatternSteps", "songStyleID",
             "songVariantID", "songKey", "songVersion", "songPhases", "mutedParts", "updatedAt"]
NULL_IS_PLAIN = {"patternID", "soundFont", "autoBreakBars", "autoEndBars", "launchHit", "introStyle", "songStyleID",
                 "songVariantID", "songKey", "songVersion", "songPhases", "mutedParts"}   # null y veut dire « aucun »
DRUM_PARTS = [(1, "grosse caisse"), (2, "caisse claire"), (4, "charley"), (8, "cymbales"), (16, "toms"), (32, "autres")]
SUBDIVISIONS = (1, 2, 3, 4, -2, -4)      # -2 / -4 = un clic tous les 2 / 4 temps
FX_KEYS = {"modMode": (0, 9, "int"), "modRate": (0.1, 20, "num"), "modDiv": (0, 11, "int"),
           "modDepth": (0, 1, "num"), "modMix": (0, 1, "num"), "delayOn": None,
           "delayMs": (1, 2000, "num"), "delayDiv": (0, 11, "int"), "delayFeedback": (0, 90, "num"),
           "delayMix": (0, 100, "num"), "reverbType": (-1, 8, "int"), "reverbMix": (0, 100, "num")}
# Phrasés et mesure. L'app place ses « temps » sur la CROCHE en x/8 (6 en 6/8, 12 en 12/8), sur la noire ailleurs.
PHR_BEAT = {"quarters", "bassRoot", "bassRootFifth", "bassArp", "bassWalking", "bassWalk8"}      # un par temps
PHR_WIDE = {"halves", "popOneThree"}                                                             # tous les 2 temps / temps 1 et 3
PHR_HALF = {"eighths", "arpUp", "arpUpDown", "alberti", "picking", "arpCascade", "arpWide", "fingerstyle", "pedalTone",
            "riffPower", "bassRootOctave", "bassPump", "bassDisco", "bassRiff16", "arpEvolve8", "arpEvolve16",
            "arpDown", "arpDownUp", "arpThirds", "arpConverge", "arpDiverge", "arpThumb", "arpTop", "arpOctaves", "arpDyads",
            "arpBallad", "arpOffbeat", "arpPhrase2", "arpRandom"}   # deux par temps
PHR_TRIPLET = {"arpTriplet", "arpTripletUpDown", "chuckBerry"}                                                       # triolets du temps
PHR_QUARTERS_OF_BAR = {"popBallad", "popDev2", "popDev3", "rockDev4", "jazzDev1", "jazzDev3", "jazzDev5"}   # mesure coupée en 4
STEP_KEYS = ["id", "patternID", "variant", "bars", "playBreakAtEnd", "bpm", "hitAtStart"]


def check_uuid(rep, where, v):
    try:
        uuid.UUID(str(v))
        if not isinstance(v, str):
            raise ValueError
    except ValueError:
        rep.err(where, "doit être un UUID en texte (ou être retiré : l'app en tire un neuf)")


def check_type(rep, where, v, kind, lo=None, hi=None, nullable=False, soft_range=False):
    """kind : bool | int | num | str. Rend True si le type est bon."""
    if v is None:
        if nullable:
            return False
        rep.err(where, "null interdit ici (retire la clé pour la valeur par défaut)")
        return False
    ok = {"bool": isinstance(v, bool), "int": is_int(v), "num": is_num(v), "str": isinstance(v, str)}[kind]
    if not ok:
        rep.err(where, {"bool": "true/false exigé", "int": "entier exigé", "num": "nombre exigé",
                        "str": "texte exigé"}[kind] + f" (reçu {json.dumps(v, ensure_ascii=False)[:40]})")
        return False
    if lo is not None and not (lo <= v <= hi):
        (rep.warn if soft_range else rep.err)(where, f"hors plage {lo}…{hi}")
    return True


ACCOMP_ONLY = "accomp_only"     # motif MUET de l'app : les accords seuls, sans batterie


def without_nulls(rep, where, obj, quiet=()):
    """null = clé absente pour l'app (valeur par défaut) : on le dit, puis on valide sans elle."""
    for k, v in obj.items():
        if v is None and k not in quiet:
            rep.note(f"{where}{k}", "null : l'app prend la valeur par défaut")
    return {k: v for k, v in obj.items() if v is not None}


def groove_shape(pid, user_ids):
    """(mesure, nombre de mesures, pas par mesure) d'un groove connu, sinon None."""
    for gr in BUILTIN_GROOVES:
        if gr[0] == pid:
            return gr[1], gr[4], gr[3]
    return user_ids.get(pid)


def groove_is_ternary(pid, user_ids):
    """Grille dont le nombre de pas par noire est impair : le swing n'y décale rien (il règle le toucher)."""
    shape = groove_shape(pid, user_ids)
    if not shape or shape[0] not in SIGNATURES or not is_int(shape[2]):
        return False
    return max(1, round(shape[2] / SIGNATURES[shape[0]])) % 2 == 1


def phrasing_fit(phr, sig, ternary):
    """(niveau, explication) si le phrasé tombe à côté de la mesure du groove, sinon None. Niveau : "warn" ou "note"."""
    if phr in ("sustained", "popDev1") or phr in PHR_BEAT:
        return None
    if sig.endswith("/8"):
        good = {"6/8": "quarters (6 croches), popDev3 (2 accords), sustained ; basse : bassRoot, bassArp",
                "12/8": "quarters (12 croches), popDev2 / popBallad (4 par mesure), popDev3 (2), sustained ; basse : bassRoot",
                }.get(sig, "quarters (une par croche), sustained ; basse : bassRoot")
        if phr == "popDev3" and sig == "6/8" or phr in PHR_QUARTERS_OF_BAR and sig == "12/8":
            return None
        if phr in PHR_HALF:
            return "note", f"en {sig}, le temps du phrasé est la croche : il joue des DOUBLES-croches, deux fois plus serré. Posé : {good}"
        return "warn", f"en {sig}, ce phrasé tombe à côté des temps (son temps est la croche, pas la pointée). Prends : {good}"
    if ternary:
        if phr in PHR_WIDE or phr in PHR_TRIPLET or phr in PHR_QUARTERS_OF_BAR and sig == "4/4":
            return None
        return "note", ("groove ternaire : ce phrasé garde des croches DROITES contre le shuffle. Dans les triolets : "
                        "chuckBerry, arpTriplet ; neutres : quarters, halves, popOneThree, sustained")
    if sig in ("4/4", "2/4"):
        return None
    if phr in PHR_TRIPLET:
        return "warn", f"triolets contre un groove {sig} binaire. Prends : quarters, eighths, arpUp, sustained"
    if phr in PHR_WIDE or phr in PHR_HALF or phr in ("arp16", "arpUpDown16", "travis", "riffGallop", "riffRock16", "skankReggae"):
        return None
    return "warn", f"phrasé écrit pour 4 temps, étiré sur une mesure {sig} : il tombe à côté. Prends : quarters, eighths, arpUp, sustained"


def check_meter(rep, data, steps, user_ids):
    """Ce qui a été pensé en 4/4 et sonne autrement ailleurs : phrasé, décompte, version light."""
    ids = list(dict.fromkeys([s.get("patternID") for s in steps] or [data.get("patternID")]))
    shapes = [(x, groove_shape(x, user_ids)) for x in ids if isinstance(x, str)]
    shapes = [(x, sh[0]) for x, sh in shapes if sh and sh[0] in SIGNATURES]
    if data.get("accompEnabled") is True:
        said = set()
        for x, sig in shapes:
            fit = phrasing_fit(data.get("accompPhrasing", "quarters"), sig, groove_is_ternary(x, user_ids))
            if fit and fit not in said:
                said.add(fit)
                (rep.warn if fit[0] == "warn" else rep.note)("accompPhrasing", f"groove « {x} » : {fit[1]}")
    if shapes and data.get("introStyle") == "count" and shapes[0][1].endswith("/8"):
        clicks = {"6/8": "3 coups, comme un 3/4", "12/8": "6 coups"}.get(shapes[0][1], "des noires")
        rep.warn("introStyle", f"en {shapes[0][1]}, « count » compte des NOIRES ({clicks}), pas les temps pointés : prends "
                               "« cymbals » (croches qui montent) ou aucune intro")
    used = [(s.get("patternID"), s.get("variant")) for s in steps] or [(data.get("patternID"), data.get("variant"))]
    if any(v == "light" and x == y and sig in ("6/8", "12/8") for x, v in used for y, sig in shapes):
        rep.note("variant", "« light » en 6/8 ou 12/8 éclaircit un charley en croches vers des noires, à cheval sur les temps "
                            "pointés : « base » est plus sûr pour le couplet")


def check_long_grooves(rep, data, steps, user_ids):
    """Un groove de N mesures avance avec le compteur de mesures du MORCEAU, pas de la ligne."""
    at = 0
    total = sum(int(s.get("bars", 4)) for s in steps if is_int(s.get("bars", 4)))
    for i, s in enumerate(steps):
        shape = groove_shape(s.get("patternID"), user_ids)
        n = int(shape[1]) if shape and is_int(shape[1]) else 1
        if n > 1 and (at % n or (data.get("loopProgram", True) and total % n)):
            why = (f"la ligne commence à la mesure {at + 1}" if at % n
                   else f"le programme en boucle fait {total} mesures")
            (rep.note if n == 2 else rep.warn)(
                f"program[{i}].patternID", f"groove de {n} mesures, mais {why} : il serait joué à partir du milieu de sa "
                                           f"phrase (cale les lignes d'avant sur un multiple de {n})")
        at += int(s.get("bars", 4)) if is_int(s.get("bars", 4)) else 0


def groove_known(pid, user_ids):
    return pid in BUILTIN_IDS or pid in user_ids or pid == ACCOMP_ONLY


def check_program_end_and_hits(rep, data, steps):
    """La fin et les coups d'annonce, comme le séquenceur de l'app (construction et lecture du programme)."""
    if not steps:
        return
    the_end = [i for i, s in enumerate(steps) if s.get("variant") == "theEnd"]
    proper_end = data.get("endProgramWithFill") is True and data.get("loopProgram", True) is False
    for i in the_end:
        rep.warn(f"program[{i}].variant", "« theEnd » dans une ligne : chaque mesure de la ligne rejoue la chute, sans "
                                          "accords, et le programme continue derrière. Pour finir : loopProgram false + "
                                          "endProgramWithFill true (la dernière mesure devient la chute)")
    if the_end and proper_end:
        rep.warn("endProgramWithFill", "DOUBLE FIN : une ligne « theEnd » ET la fin automatique — garde seulement la "
                                       "fin automatique")
    if proper_end and steps[-1].get("playBreakAtEnd") is True:
        rep.note(f"program[{len(steps) - 1}].playBreakAtEnd", "sans effet : la dernière mesure est remplacée par la chute")
    for i, s in enumerate(steps):
        if s.get("variant") == "fill2":
            (rep.warn if s.get("bars", 4) != 1 else rep.note)(
                f"program[{i}].variant", "« fill2 » = le Break 2 : il serait rejoué à CHAQUE mesure de la ligne (1 mesure au "
                                         "plus) ; le break normal s'écrit playBreakAtEnd sur la ligne d'avant")
        if s.get("variant") in ("fill2", "variante2"):
            rep.note(f"program[{i}].variant", "jouée, mais absente du menu « Version » du module Accompagnement")
    launch = data.get("launchHit")
    for i, s in enumerate(steps):
        if s.get("hitAtStart") is not True:
            continue
        w = f"program[{i}].hitAtStart"
        bars = s.get("bars", 4)
        if is_int(bars) and bars == 1 and s.get("playBreakAtEnd") is True:
            rep.warn(w, "ignoré : la seule mesure de la ligne est un break, et un break ne reçoit jamais de coup")
            continue
        if launch is not None:
            prev = steps[i - 1] if i > 0 else None
            auto = (prev is None or prev.get("variant", "base") != s.get("variant", "base")
                    or prev.get("playBreakAtEnd") is True)
            if auto:
                rep.note(w, f"inutile : avec launchHit « {launch} », cette ligne reçoit déjà son coup "
                            "(1re ligne, version qui change, ou ligne après un break)")
    if launch is None and any(s.get("hitAtStart") is True for s in steps):
        rep.note("launchHit", "null : les lignes hitAtStart joueront un crash, et il n'y aura aucun coup automatique ailleurs")


def song_summary(data, user_ids, loop_bars, chords):
    """Quelques lignes lisibles : ce que l'app jouera."""
    g = data.get
    program = [s for s in g("program") if isinstance(s, dict)] if isinstance(g("program"), list) else []
    pid = g("patternID")

    def sig_of(x):
        shape = groove_shape(x, user_ids)
        return (shape[0] + (f", {shape[1]} mes." if shape[1] != 1 else "")) if shape else "?"

    if g("clickMode") is True:
        return [f"réglage de MÉTRONOME « {g('name', '?')} » · {g('bpm', 100)} BPM · {g('signatureRaw', '4/4')} · "
                f"clic {g('clickVoiceRaw', 'classic')}"]
    drums = BUNDLED_SOUNDFONT if g("soundFont") == BUNDLED_SOUNDFONT else (g("soundFont") or f"kit {g('kit', 'tr909')}")
    lines = [f"accompagnement « {g('name', '?')} » · {g('bpm', 100)} BPM · groove "
             + (("accomp_only (muet : accords seuls)" if pid == ACCOMP_ONLY else f"{pid} ({sig_of(pid)})")
                if pid else "aucun") + f" · batterie {drums}"
             + (f" · swing {round(g('swing') * 100)} %" if is_num(g("swing")) and g("swing") > 0 else " · jeu strict (swing 0)")]
    muted = int(max(0, min(63, g("mutedParts")))) if is_num(g("mutedParts")) else 0
    if muted:
        lines.append("éléments de la batterie coupés : " + ", ".join(n for b, n in DRUM_PARTS if muted & b))
    if program:
        total = sum((s.get("bars", 4) if is_int(s.get("bars", 4)) else 0) for s in program)
        parts = " · ".join(f"{s.get('variant', 'base')} {s.get('bars', 4)}" + (" +break" if s.get("playBreakAtEnd") else "")
                           for s in program)
        grooves = sorted({str(s.get("patternID")) for s in program})
        lines.append(f"programme : {len(program)} ligne(s) = {total} mesures [{parts}] · grooves : {', '.join(grooves)}")
        if g("loopProgram", True) is not False:
            end = "programme en boucle (pas de fin)"
        elif g("endProgramWithFill") is True:
            end = f"une fois, la mesure {total} devient la chute « the end » puis arrêt"
        else:
            end = "une fois, arrêt net après la dernière mesure (sans chute)"
    else:
        end = (f"live, {g('autoEndBars')} mesures puis une mesure de chute" if g("autoEndBars")
               else "live en boucle (pas de fin)")
        if g("autoBreakBars"):
            end += f" · break toutes les {g('autoBreakBars')} mesures"
    if g("accompEnabled") is True:
        names = " ".join(chords[:16]) + (" …" if len(chords) > 16 else "")
        lines.append(f"accords : {len(chords)} (loopBars {loop_bars}) · {g('accompInstrument', 'piano')} / "
                     f"{g('accompPhrasing', 'quarters')} · {names}")
    else:
        lines.append("accords : coupés (accompEnabled n'est pas true)")
    extra = [x for x in (f"intro {g('introStyle')}" if g("introStyle") else "",
                         f"coups d'annonce {g('launchHit')}" if g("launchHit") else "") if x]
    lines.append(f"fin : {end}" + (f" · {', '.join(extra)}" if extra else ""))
    return lines


def validate_song(path, rep, user_ids):
    data = load_json(path, rep)
    if data is None:
        return
    if not isinstance(data, dict):
        rep.err("", "la racine doit être un objet (un seul accompagnement par fichier .spsong)")
        return
    extra = [k for k in data if k not in SONG_KEYS]
    if extra:
        rep.warn("", f"clés ignorées par l'app : {', '.join(extra)}")
    data = without_nulls(rep, "", data, NULL_IS_PLAIN)
    g = data.get
    if "id" in data:
        check_uuid(rep, "id", data["id"])
    if "name" not in data:
        rep.warn("name", "absent : l'accompagnement s'appellerait « ? »")
    elif check_type(rep, "name", data["name"], "str") and not data["name"].strip():
        rep.err("name", "nom vide")
    if "bpm" not in data:
        rep.warn("bpm", "absent : 100 BPM")
    elif "bpm" in data:
        check_type(rep, "bpm", data["bpm"], "num", 30, 300, soft_range=True)
    if "patternID" in data and data["patternID"] is not None:
        if check_type(rep, "patternID", data["patternID"], "str") and not groove_known(data["patternID"], user_ids):
            rep.warn("patternID", f"« {data['patternID']} » n'est ni un groove intégré ni un rythme validé avec ce fichier : "
                                  "il doit être importé AVANT (.sprhythm), sinon pas de batterie")
    if "kit" in data:
        check_enum(rep, "kit", data["kit"], KITS)
    if "soundFont" in data and data["soundFont"] is not None:
        if check_type(rep, "soundFont", data["soundFont"], "str") and data["soundFont"] != BUNDLED_SOUNDFONT:
            rep.warn("soundFont", f"seul « {BUNDLED_SOUNDFONT} » est embarqué ; un autre nom doit être une banque "
                                  "importée par l'utilisateur, sinon repli sur le kit synthétisé")
    if "variant" in data:
        check_enum(rep, "variant", data["variant"], VARIANTS)
    for k in ("autoBreakBars", "autoEndBars"):
        if k in data and data[k] is not None:
            check_type(rep, k, data[k], "int", 1, 256)
    for k in ("loopProgram", "endProgramWithFill", "accompEnabled", "clickMode"):
        if k in data:
            check_type(rep, k, data[k], "bool")
    # Programme (boîte à rythmes)
    prog_bars = 0
    program = g("program", [])
    if "program" in data:
        if program is None or not isinstance(program, list):
            rep.err("program", "liste exigée ([] = pas de programme)")
            program = []
        for i, s in enumerate(program):
            w = f"program[{i}]"
            if not isinstance(s, dict):
                rep.err(w, "objet exigé")
                continue
            ex = [k for k in s if k not in STEP_KEYS]
            if ex:
                rep.warn(w, f"clés ignorées : {', '.join(ex)}")
            if s.get("patternID", "") is not None:
                s = program[i] = without_nulls(rep, f"{w}.", s)
            if "id" in s:
                check_uuid(rep, f"{w}.id", s["id"])
            if "patternID" not in s:
                rep.err(w, "« patternID » est OBLIGATOIRE dans une ligne de programme : tout le fichier serait refusé")
            elif check_type(rep, f"{w}.patternID", s["patternID"], "str") and not groove_known(s["patternID"], user_ids):
                rep.warn(f"{w}.patternID", f"« {s['patternID']} » inconnu : à importer avant (.sprhythm), sinon "
                                            "l'app SAUTE cette ligne et les accords se décalent")
            if "variant" in s:
                check_enum(rep, f"{w}.variant", s["variant"], VARIANTS)
            if "bars" in s:
                if check_type(rep, f"{w}.bars", s["bars"], "int", 1, 256):
                    prog_bars += s["bars"]
            else:
                prog_bars += 4
            if "bpm" in s:
                check_type(rep, f"{w}.bpm", s["bpm"], "num", 30, 300, soft_range=True)
            else:
                rep.warn(f"{w}.bpm", "absent : 100 BPM pour cette ligne (le tempo du programme est celui des lignes)")
            for k in ("playBreakAtEnd", "hitAtStart"):
                if k in s:
                    check_type(rep, f"{w}.{k}", s[k], "bool")
        if program and g("endProgramWithFill") and g("loopProgram", True):
            rep.warn("endProgramWithFill", "n'agit que si loopProgram vaut false")
        check_program_end_and_hits(rep, data, [s for s in program if isinstance(s, dict)])
        check_long_grooves(rep, data, [s for s in program if isinstance(s, dict)], user_ids)
    if not program and g("variant") == "theEnd":
        rep.warn("variant", "« theEnd » en live rejouerait la chute à chaque mesure : pour finir, utilise autoEndBars")
    elif not program and g("variant") == "fill2":
        rep.warn("variant", "« fill2 » en live rejouerait le Break 2 à chaque mesure : pour des breaks réguliers, autoBreakBars")
    # Accompagnement
    inst = g("accompInstrument", "piano")
    inst_ok = "accompInstrument" not in data or check_enum(rep, "accompInstrument", inst, list(INSTRUMENTS))
    if "accompVariation" in data:
        check_type(rep, "accompVariation", data["accompVariation"], "int", 0, 64)
    phr = g("accompPhrasing", "quarters")
    if "accompPhrasing" in data and check_enum(rep, "accompPhrasing", phr, PHRASINGS_MELODIC + PHRASINGS_BASS) and inst_ok:
        bass = INSTRUMENTS.get(inst) == "bass"
        if bass != (phr in PHRASINGS_BASS):
            rep.err("accompPhrasing", f"« {phr} » ne va pas avec « {inst} » : "
                                      + ("une basse prend un phrasé bass…" if bass else "les phrasés bass… sont réservés aux basses"))
    if not g("clickMode"):
        check_meter(rep, data, [s for s in program if isinstance(s, dict)], user_ids)
    loop_bars = None
    chord_names = []
    if "accompProgression" in data:
        pr = data["accompProgression"]
        w = "accompProgression"
        if not isinstance(pr, dict):
            rep.err(w, "objet { loopBars, chords } exigé")
        else:
            for k in ("loopBars", "chords"):
                if k not in pr:
                    rep.err(w, f"clé « {k} » OBLIGATOIRE ici : tout le fichier serait refusé")
            if "loopBars" in pr and check_type(rep, f"{w}.loopBars", pr["loopBars"], "int", 1, 256):
                loop_bars = pr["loopBars"]
            chords = pr.get("chords")
            if "chords" in pr:
                if not isinstance(chords, list) or not chords:
                    rep.err(f"{w}.chords", "liste non vide exigée")
                else:
                    for j, c in enumerate(chords):
                        cw = f"{w}.chords[{j}]"
                        if not isinstance(c, dict) or "root" not in c or "quality" not in c:
                            rep.err(cw, "objet { \"root\": 0…11, \"quality\": … } exigé (les deux clés)")
                            continue
                        okr = check_type(rep, f"{cw}.root", c["root"], "int", 0, 11)
                        okq = check_enum(rep, f"{cw}.quality", c["quality"], QUALITIES)
                        if okr and okq and 0 <= c["root"] <= 11:
                            chord_names.append(NOTE_NAMES[int(c["root"])] + SYMBOL[c["quality"]])
                    if loop_bars is not None and len(chords) != loop_bars:
                        rep.err(f"{w}", f"loopBars = {loop_bars} mais {len(chords)} accords : il faut UN accord par mesure")
    elif g("accompEnabled"):
        rep.warn("accompProgression", "absent : grille par défaut = 4 mesures de Do majeur")
    if g("accompEnabled") is False and "accompProgression" in data:
        rep.warn("accompEnabled", "false : la grille d'accords ne sera pas jouée")
    if program and g("accompEnabled") and loop_bars is not None and prog_bars != loop_bars:
        rep.warn("accompProgression.loopBars", f"le programme dure {prog_bars} mesures et la grille {loop_bars} : "
                                                "les accords ne retomberont pas sur les sections (fais coïncider les deux)")
    for k in ("rhythmVolume", "accompVolume"):
        if k in data:
            check_type(rep, k, data[k], "num", 0, 1)
    if "accompFX" in data:
        fx = data["accompFX"]
        if not isinstance(fx, dict):
            rep.err("accompFX", "objet exigé")
        else:
            for k, v in without_nulls(rep, "accompFX.", fx).items():
                if k not in FX_KEYS:
                    rep.warn(f"accompFX.{k}", "clé ignorée")
                elif FX_KEYS[k] is None:
                    check_type(rep, f"accompFX.{k}", v, "bool")
                else:
                    lo, hi, kind = FX_KEYS[k]
                    check_type(rep, f"accompFX.{k}", v, kind, lo, hi)
    if "launchHit" in data:
        check_enum(rep, "launchHit", data["launchHit"], LAUNCH_HITS, nullable=True)
    if "introStyle" in data:
        check_enum(rep, "introStyle", data["introStyle"], INTRO_STYLES, nullable=True)
    # Métronome (clickMode)
    if "signatureRaw" in data and check_type(rep, "signatureRaw", data["signatureRaw"], "str") \
            and data["signatureRaw"] not in SIGNATURES:
        rep.warn("signatureRaw", "mesure inconnue : ignorée par le Métronome")
    if "clickVoiceRaw" in data and check_type(rep, "clickVoiceRaw", data["clickVoiceRaw"], "str") \
            and data["clickVoiceRaw"] not in CLICK_VOICES:
        rep.warn("clickVoiceRaw", f"timbre inconnu (connus : {', '.join(CLICK_VOICES)})")
    if "subdivision" in data:
        if check_type(rep, "subdivision", data["subdivision"], "int") and data["subdivision"] not in SUBDIVISIONS:
            rep.warn("subdivision", "1 noires, 2 croches, 3 triolets, 4 doubles, -2 / -4 = un clic tous les 2 / 4 temps ; "
                                    "toute autre valeur devient 1")
    # Swing : celui du groove (accompagnement) ou du clic (Métronome)
    if "swing" in data and check_type(rep, "swing", data["swing"], "num", 0, 0.6, soft_range=True) and not g("clickMode"):
        ids = [s.get("patternID") for s in program if isinstance(s, dict)] or [g("patternID")]
        if data["swing"] > 0.15 and all(groove_is_ternary(x, user_ids) for x in ids):
            rep.note("swing", "groove déjà ternaire : au-delà de 0.15 le swing n'y change plus rien")
    if not g("clickMode") and not g("swing") and g("patternID") != ACCOMP_ONLY:
        rep.note("swing", "0 ou absent : batterie jouée strictement comme écrite — 0.1 à 0.15 donne un toucher naturel")
    if "mutedParts" in data:
        if not is_num(data["mutedParts"]):
            rep.warn("mutedParts", "nombre attendu : ignoré par l'app (toute la batterie est jouée)")
        elif not 0 <= data["mutedParts"] <= 63:
            rep.warn("mutedParts", "hors 0…63 : ramené dans la plage par l'app")
        elif int(data["mutedParts"]) == 63:
            rep.warn("mutedParts", f"63 = tout est coupé, la batterie est muette (accords seuls : \"{ACCOMP_ONLY}\")")
    if "clickPatternPerBeat" in data and check_type(rep, "clickPatternPerBeat", data["clickPatternPerBeat"], "int"):
        if data["clickPatternPerBeat"] not in (1, 2, 4):
            rep.warn("clickPatternPerBeat", "1, 2 ou 4 attendu")
    if "clickPatternSteps" in data:
        st = data["clickPatternSteps"]
        if not isinstance(st, list) or not all(is_int(x) and x >= 0 for x in st):
            rep.err("clickPatternSteps", "liste d'entiers ≥ 0 exigée")
    if g("clickMode") and (program or g("accompEnabled")):
        rep.warn("clickMode", "true : réglage du MÉTRONOME (clic) — le groove et les accords ne seront pas joués "
                              "par le module Accompagnement")
    # Auto Song (facultatif)
    if "songStyleID" in data and data["songStyleID"] is not None:
        if check_type(rep, "songStyleID", data["songStyleID"], "str") and data["songStyleID"] not in AUTOSONG_STYLES:
            rep.warn("songStyleID", f"style Auto Song inconnu (connus : {', '.join(AUTOSONG_STYLES)})")
    if "songVariantID" in data and data["songVariantID"] is not None:
        check_type(rep, "songVariantID", data["songVariantID"], "str")
    if "songKey" in data and data["songKey"] is not None:
        check_type(rep, "songKey", data["songKey"], "int", 0, 11)
    if "songVersion" in data and data["songVersion"] is not None:
        check_type(rep, "songVersion", data["songVersion"], "int", 0, 2)
    if "songPhases" in data and data["songPhases"] is not None:
        ph = data["songPhases"]
        if not isinstance(ph, list):
            rep.err("songPhases", "liste exigée")
        else:
            for i, x in enumerate(ph):
                w = f"songPhases[{i}]"
                if not isinstance(x, dict) or "bars" not in x:
                    rep.err(w, "objet { \"section\": …, \"bars\": n } exigé (« bars » obligatoire)")
                    continue
                check_type(rep, f"{w}.bars", x["bars"], "int", 0, 64)
                if x.get("section") is not None:
                    check_enum(rep, f"{w}.section", x["section"], SECTIONS)
            if len(ph) > 8:
                rep.warn("songPhases", "l'Auto Song n'affiche que 8 phases")
    if "updatedAt" in data:
        if not is_num(data["updatedAt"]):
            rep.err("updatedAt", "nombre exigé (secondes depuis le 1er janvier 2001) — un texte de date fait "
                                 "refuser le fichier : retire plutôt la clé")
    if not g("clickMode"):
        if not program and g("patternID") is None:
            rep.err("patternID", "absent ou null en mode live : le module Accompagnement garderait le groove chargé avant "
                                 "et un pad du soundboard ne jouerait RIEN (« Accompagnement introuvable »). "
                                 f"Accords sans batterie : \"patternID\": \"{ACCOMP_ONLY}\" ; sinon un groove")
        elif program and g("patternID") is None:
            rep.note("patternID", "null : sans effet sur le programme, mais mets le groove de la 1re ligne (repli du mode live)")
        if not program and g("variant") == "intro":
            rep.warn("variant", "« intro » en live rejoue la mesure d'annonce à chaque mesure : pour une annonce, introStyle")
        elif not program and g("variant") == "refrain":
            rep.note("variant", "« refrain » en boucle : crash sur le 1 de CHAQUE mesure (voulu ?)")
        if g("soundFont") == BUNDLED_SOUNDFONT and "kit" not in data:
            rep.note("kit", "absent : si la banque manque, repli sur la synthèse 909 — mets \"kit\": \"acoustic\"")
    if "accompProgression" not in data:
        loop_bars, chord_names = 4, ["C"] * 4
    rep.info = song_summary(data, user_ids, loop_bars, chord_names)


# ---------------------------------------------------------------------------------------------------
# ChordPro (même lecture que l'app)
# ---------------------------------------------------------------------------------------------------

LETTERS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
NOTE_NAMES = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
SYMBOL = {"maj": "", "min": "m", "dom7": "7", "maj7": "maj7", "min7": "m7", "dim": "dim", "aug": "aug",
          "sus4": "sus4", "sus2": "sus2", "six": "6", "nine": "9"}


def cp_chord(raw):
    """Recopie de la lecture d'un symbole d'accord par l'app (`ChordProImporter.chord`)."""
    s = raw.strip()
    if not s:
        return None
    s = s.split("/", 1)[0]
    if not s or s[0].upper() not in LETTERS:
        return None
    pc, i = LETTERS[s[0].upper()], 1
    while i < len(s) and s[i] in "#♯b♭":
        pc += 1 if s[i] in "#♯" else -1
        i += 1
    pc %= 12
    sfx = s[i:]
    low = sfx.lower()
    if low in ("", "5", "major"):
        q = "maj"
    elif low.startswith(("maj7", "maj9")) or sfx.startswith(("M7", "Δ")):
        q = "maj7"
    elif low == "maj":
        q = "maj"
    elif low.startswith(("dim", "°", "m7b5", "m7♭5", "ø")) or low == "o":
        q = "dim"
    elif low.startswith(("aug", "+")):
        q = "aug"
    elif low.startswith("sus2"):
        q = "sus2"
    elif low.startswith("sus"):
        q = "sus4"
    elif low.startswith("m"):
        q = "min7" if ("7" in low or "9" in low) else "min"
    elif low.startswith("6"):
        q = "six"
    elif low.startswith("9"):
        q = "nine"
    elif "7" in low or low.startswith(("11", "13")):
        q = "dom7"
    else:
        q = "maj"
    return pc, q


def validate_chordpro(path, rep):
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
        rep.warn("", "pas en UTF-8 : lu en Latin-1 (préfère l'UTF-8)")
    title, bpm, chords = None, None, []
    has_lyrics = False
    for n, line in enumerate(text.splitlines(), 1):
        t = line.strip()
        if t.startswith("#"):
            continue
        if t.startswith("{"):
            inner = t.strip("{}")
            if ":" in inner:
                k, v = (x.strip() for x in inner.split(":", 1))
                k = k.lower()
                if k in ("title", "t") and title is None and v:
                    title = v
                if k == "tempo":
                    try:
                        b = float(v)
                        if 30 <= b <= 300:
                            bpm = b
                        else:
                            rep.warn(f"ligne {n}", "{tempo} hors 30…300 : ignoré")
                    except ValueError:
                        rep.warn(f"ligne {n}", "{tempo} doit être un nombre seul (ex. {tempo: 92})")
            continue
        if t:
            has_lyrics = True
        for sym in re.findall(r"\[([^\]]*)\]", t):
            c = cp_chord(sym)
            if c is None:
                rep.warn(f"ligne {n}", f"[{sym}] n'est pas un accord : ignoré")
                continue
            sfx = re.sub(r"^[A-Ga-g][#♯b♭]*", "", sym.strip().split("/", 1)[0])
            if re.fullmatch(r"[a-z]{2,}", sfx) and not sfx.startswith(("sus", "maj", "min", "dim", "aug", "add")):
                rep.warn(f"ligne {n}", f"[{sym}] ressemble à un MOT mais sera lu comme l'accord "
                                       f"{NOTE_NAMES[c[0]]}{SYMBOL[c[1]]} : mets les sections en {{comment: …}}")
            if not chords or chords[-1] != c:
                chords.append(c)
    if not chords:
        rep.err("", "aucun accord [X] lisible : l'import serait refusé")
        return
    if title is None:
        rep.warn("", "pas de {title: …} : le nom sera celui du fichier")
    if bpm is None:
        rep.warn("", "pas de {tempo: …} : 90 BPM")
    if len(chords) > 16:
        rep.warn("", f"{len(chords)} accords : l'accompagnement n'en garde que les 16 premiers")
    names = " ".join(NOTE_NAMES[r] + SYMBOL[q] for r, q in chords[:16])
    rep.info = f"{title or path.stem} · {int(bpm or 90)} BPM · {min(16, len(chords))} mesure(s) : {names}"
    if not has_lyrics:
        rep.warn("", "aucune ligne de paroles : seuls les accords comptent pour l'accompagnement")


# ---------------------------------------------------------------------------------------------------

RHYTHM_EXT = {".sprhythm", ".scrhythm", ".json"}   # .scrhythm : ancien nom, encore lu par l'app
SONG_EXT = {".spsong", ".scsong"}   # .scsong : ancien nom, encore lu par l'app
CHORDPRO_EXT = {".cho", ".crd", ".pro", ".chopro", ".chordpro", ".txt"}


def sniff_json(path):
    """Un .json peut être un rythme (comme .sprhythm) ou un accompagnement (comme .spsong)."""
    try:
        d = json.loads(path.read_bytes().decode("utf-8-sig"))
    except (ValueError, UnicodeDecodeError):
        return "rhythm"          # l'erreur de lecture sera dite par le validateur des rythmes
    if isinstance(d, dict) and "patterns" in d:
        return "rhythm"
    if isinstance(d, dict) and any(k in d for k in ("accompProgression", "program", "patternID", "accompEnabled")):
        return "song"
    return None


def list_grooves(words=()):
    words = [w.lower() for w in words]
    found = [g for g in BUILTIN_GROOVES if all(w in f"{g[0]} {g[1]} {g[2]} {g[6]}".lower() for w in words)]
    print(f"{len(found)} grooves intégrés sur {len(BUILTIN_GROOVES)} "
          "(id · mesure · pas×mesures · tempo conseillé · styles · nom)")
    for gid, sig, styles, steps, bars, bpm, name in found:
        print(f"{gid:22} {sig:5} {steps:>2}×{bars:<2} {bpm:>3} BPM  {styles:28} {name}")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 1
    if argv[0] == "--list-grooves":
        list_grooves(argv[1:])
        return 0
    paths = [Path(a) for a in argv]
    user_ids = {}       # id d'un rythme perso validé dans la même commande → sa mesure
    reports = []
    # Les rythmes d'abord : un accompagnement peut s'appuyer sur eux.
    for p in sorted(paths, key=lambda x: 0 if x.suffix.lower() in RHYTHM_EXT else 1):
        rep = Report(str(p))
        if not p.is_file():
            rep.err("", "fichier introuvable")
        elif p.suffix.lower() == ".json":
            kind = sniff_json(p)
            if kind == "rhythm":
                validate_rhythm(p, rep, user_ids)
            elif kind == "song":
                validate_song(p, rep, user_ids)
            else:
                rep.err("", "ce .json n'est ni un rythme (clé « patterns ») ni un accompagnement")
        elif p.suffix.lower() in RHYTHM_EXT:
            validate_rhythm(p, rep, user_ids)
        elif p.suffix.lower() in SONG_EXT:
            validate_song(p, rep, user_ids)
        elif p.suffix.lower() in CHORDPRO_EXT:
            validate_chordpro(p, rep)
        else:
            rep.err("", "extension inconnue (.sprhythm, .spsong ou ChordPro .cho)")
        reports.append(rep)
    failed = False
    for rep in reports:
        status = "ERREUR" if rep.errors else ("OK (avec avertissements)" if rep.warnings else "OK")
        print(f"{status} — {rep.name}")
        if rep.info and not rep.errors:      # le résumé n'a de sens que pour un fichier importable
            for line in (rep.info if isinstance(rep.info, list) else [rep.info]):
                print(f"  {line}")
        for e in rep.errors:
            print(f"  ✗ {e}")
        for w in rep.warnings:
            print(f"  ⚠ {w}")
        for n in rep.notes:
            print(f"  ℹ {n}")
        failed |= bool(rep.errors)
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    sys.exit(main(sys.argv[1:]))
