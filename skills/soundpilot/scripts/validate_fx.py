#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérifie des fichiers d'effets SoundPilot (`.fx`, `.fxpack`/`.zip`) AVANT de les importer.

    python validate_fx.py [--allow-unknown] mon-son.fx [autre.fx pack.fxpack ...]
    python validate_fx.py --list gary moore     cherche un son d'usine (nom, matériel, rubrique, id) ;
                                                sans mot : les rubriques

Pour partir d'un son trouvé : "base": "<id>" dans l'effet (fx-presets.md §2), l'app complète ses réglages.
`--list` lit catalog.json, à garder à côté de ce script ; la vérification s'en passe.

Python 3 standard, aucune dépendance.

Code de sortie 0 = aucune ERREUR : SoundSetGo lira tout le fichier et appliquera CHAQUE réglage
écrit (une valeur hors plage sera bornée, un baffle inconnu remplacé : relis les ALERTES).
Code 1 = au moins une ERREUR : fichier refusé, ou réglage que l'app ignorera sans prévenir.

Trois niveaux de message :
  ERREUR  le fichier sera refusé, ou un réglage sera ignoré sans prévenir (le son ne sera
          pas celui que tu as décrit) — y compris une CLÉ INCONNUE (faute de frappe probable :
          l'app l'ignore en silence). `--allow-unknown` la rétrograde en ALERTE, pour les
          clés écrites exprès (champ d'une version plus récente de l'app) ;
  ALERTE  à relire (valeur hors plage — SoundSetGo la bornera —, baffle inconnu, réglage qui
          ne voyage pas, piège de niveau…) ;
  info    remarque utile (son d'usine qui sera remplacé, effet réglé mais inaudible…).

Les listes embarquées (amplis, baffles, rubriques, champs) reflètent SoundSetGo à la date
du 2026-12-10 (version 1.4). Un id d'ampli inconnu fait retomber l'app sur le premier ampli de la liste :
c'est une erreur, pas un détail.
"""
import difflib
import io
import json
import math
import os
import sys
import unicodedata
import zipfile

# ─────────────────────────────────────────────────────────────────────────────
# Référentiels
# ─────────────────────────────────────────────────────────────────────────────

AMPS = {
    # id : (famille, nom affiché, type de saturation d'usine)
    "fenderTwin": ("guitare", "US Clean '65", "clean"),
    "fenderDeluxe": ("guitare", "US Blackface Vibrato", "overdrive"),
    "fenderBassmanG": ("guitare", "Tweed '59", "overdrive"),
    "voxAC30": ("guitare", "Brit Class-A 30", "overdrive"),
    "hiwattDR103": ("guitare", "Brit Custom 100", "clean"),
    "rolandJC120": ("guitare", "Jazz Clean 120", "clean"),
    "marshallJTM45": ("guitare", "Brit Crunch 45", "overdrive"),
    "marshallPlexi": ("guitare", "Brit Plexi 100", "overdrive"),
    "orangeRV": ("guitare", "Citrus Verb 50", "distortion"),
    "dumbleODS": ("guitare", "D-Style Overdrive", "overdrive"),
    "marshallJCM800": ("guitare", "Brit 800", "distortion"),
    "marshallJCM900": ("guitare", "Brit 900", "distortion"),
    "friedmanBE100": ("guitare", "Hot-Rod Brit 100", "distortion"),
    "soldanoSLO": ("guitare", "Solo Lead 100", "distortion"),
    "mesaMarkIV": ("guitare", "Cali Lead IV", "distortion"),
    "mesaDualRecto": ("guitare", "Cali Recto Dual", "metal"),
    "mesaTripleRecto": ("guitare", "Cali Recto Triple", "metal"),
    "peavey5150": ("guitare", "Panama Lead 120", "metal"),
    "bognerUber": ("guitare", "German Über 120", "metal"),
    "diezelVH4": ("guitare", "German Metal IV", "metal"),
    "ampegSVT": ("basse", "Classic Tube 300", "overdrive"),
    "ampegB15": ("basse", "Flip-Top '64", "clean"),
    "fenderBassmanB": ("basse", "US Tweed Bass", "clean"),
    "gk800rb": ("basse", "Cali Solid 800", "overdrive"),
    "markbass": ("basse", "Little Italy 500", "clean"),
    "mesaBass400": ("basse", "Cali Bass 400", "overdrive"),
    "aguilarDB751": ("basse", "NYC Hybrid 750", "overdrive"),
    "traceElliot": ("basse", "Brit Green Bass", "clean"),
    "orangeAD200": ("basse", "Citrus Bass 200", "overdrive"),
    "darkglass": ("basse", "Nordic Drive 900", "distortion"),
    "directFRFR": ("synthé", "Direct / FRFR", "clean"),
    "synthKeys": ("synthé", "Synthé / Clavier", "clean"),
    "djFRFR": ("synthé", "DJ / Sono (full-range)", "clean"),
    "voiceNeutral": ("voix", "Voix — Neutre", "clean"),
    "voiceClear": ("voix", "Voix — Clarté", "clean"),
    "voiceWarm": ("voix", "Voix — Chaude", "clean"),
    "voiceRadio": ("voix", "Voix — Radio / Broadcast", "clean"),
    "voiceBright": ("voix", "Voix — Brillante / Air", "clean"),
    "drumNeutral": ("batterie", "Tranche — Neutre", "clean"),
    "drumPunch": ("batterie", "Tranche — Punch (console anglaise)", "clean"),
    "drumWarm": ("batterie", "Tranche — Chaude (transfo vintage)", "boost"),
    "drumAir": ("batterie", "Tranche — Air (overheads)", "clean"),
    "drumTape": ("batterie", "Tranche — Bande (saturation douce)", "overdrive"),
}

CABS = {
    "modern412": "Modern 4×12 (serré)",
    "vintage412": "Vintage 4×12 (25 W)",
    "american212": "American 2×12 (open back)",
    "british112": "British 1×12 (alnico)",
    "tweed112": "Tweed 1×12 (combo)",
    "jazz212": "Clean 2×12 (transistor)",
    "bass810": "Bass 8×10 (rock)",
    "bass115": "Bass 1×15 (vintage)",
    "flat": "Plein-bande (FRFR / DI)",
}

GUITAR_CATS = ["clean", "cleanRock", "jazzRock", "funkSoul", "classicRock", "metal", "grunge",
               "popPunk", "lead", "ambient", "bass", "bassFromGuitar", "electro", "midiSynth", "polySynth"]
VOICE_CATS = ["voice", "voiceEQ", "voiceEnhancer", "voiceVocoder", "voiceSynth",
              "voiceHarmonizer", "voiceFun", "voiceLofi"]
DRUM_CATS = ["drumKick", "drumSnare", "drumHiHat", "drumToms", "drumOverheads", "drumRide",
             "drumCrash", "drumRoom", "drumPad", "drumPercussion", "drumKit"]
CATEGORIES = GUITAR_CATS + VOICE_CATS + DRUM_CATS + ["user"]

# Alias acceptés à l'import (après minuscules, sans « - », « _ », espaces).
CATEGORY_ALIASES = {
    "rock": "classicRock", "classic": "classicRock", "pop": "cleanRock",
    "jazz": "jazzRock", "blues": "jazzRock", "jazzblues": "jazzRock",
    **{k: "funkSoul" for k in ["funk", "soul", "disco", "reggae", "ska", "dub", "rnb", "r&b",
                               "groove", "neosoul", "motown"]},
    **{k: "midiSynth" for k in ["midi", "synthmidi", "gsynth", "guitarsynth"]},
    **{k: "polySynth" for k in ["poly", "synthpoly", "directsynth", "sondirect"]},
    "alt": "grunge", "alternative": "grunge", "indie": "grunge", "punk": "popPunk",
    "solo": "lead", "shred": "lead", "basse": "bass",
    **{k: "ambient" for k in ["ambiances", "ambientfx", "special", "specials", "speciaux", "spéciaux",
                              "specialfx", "ambiancesetspeciaux"]},
    **{k: "bassFromGuitar" for k in ["bassedepuisguitare", "guitartobass", "guitarbass", "g2b"]},
    "synth": "electro", "synthe": "electro", "electronic": "electro",
    **{k: "voice" for k in ["vocal", "voix", "chant", "vocals"]},
    "eq": "voiceEQ", "vocaleq": "voiceEQ", "enhancer": "voiceEnhancer", "exciter": "voiceEnhancer",
    "vocoder": "voiceVocoder", "vocodeur": "voiceVocoder",
    **{k: "voiceHarmonizer" for k in ["harmonizer", "harmoniser", "harmoniseur", "harmony"]},
    "fun": "voiceFun", "voicefx": "voiceFun", "lofi": "voiceLofi", "lowfi": "voiceLofi",
    **{k: "voiceSynth" for k in ["voicemidi", "chantmidi", "singsynth"]},
    **{k: "drumKick" for k in ["kick", "grossecaisse", "bassdrum"]},
    "snare": "drumSnare", "caisseclaire": "drumSnare",
    **{k: "drumHiHat" for k in ["hihat", "hh", "charleston", "charley"]},
    **{k: "drumToms" for k in ["tom", "toms", "floortom"]},
    **{k: "drumOverheads" for k in ["overheads", "overhead", "oh", "cymbales", "cymbals"]},
    "ride": "drumRide",
    **{k: "drumCrash" for k in ["crash", "clash", "splash", "china"]},
    **{k: "drumRoom" for k in ["room", "ambiance", "ambience"]},
    **{k: "drumPad" for k in ["pad", "epad", "module"]},
    **{k: "drumPercussion" for k in ["percussion", "percussions", "percu", "congas", "cajon"]},
    **{k: "drumKit" for k in ["kit", "batterie", "drums", "drum", "fullkit"]},
    "mine": "user", "meseffets": "user", "custom": "user",
}

MOD_SOURCES = ["lfoSine", "lfoTri", "lfoSaw", "lfoRamp", "lfoSquare", "lfoRandom", "stepSeq", "envFollower"]
MOD_DESTS = ["driveGain", "driveMix", "driveTone", "filtCutoff", "filtReso", "modRate", "modDepth",
             "modMix", "dlyMix", "dlyFb", "rvbMix", "cleanBoostDb", "pitchMix", "powerAmt",
             "powerPresence", "powerDepth", "pitchPedal"]
# « Guitare → instrument » / « Voix → instrument » (bloc guitarSynth)
GS_VOICES = ["leadsaw", "leadsquare", "organ", "church", "pad", "strings", "synstrings", "choir",
             "piano", "epiano", "vibes", "brass", "trumpet", "trombone", "tuba", "sax", "tenorsax",
             "flute", "bass", "pluck", "drums", "perc"]
GS_CHORDS = ["single", "octave", "power", "major", "minor", "dom7", "min7", "maj7", "sus4", "sus2",
             "add9", "six", "min6", "dom9", "min9", "sus7", "dim", "dim7", "halfDim", "aug"]
GS_STRING_GUITARS = ["fx", "dry", "off"]
ARP_PHRASINGS = ["sustained", "halves", "quarters", "eighths", "popOneThree", "arpUp", "arpUpDown",
                 "arp16", "arpUpDown16", "arpTriplet", "arpCascade", "arpWide", "alberti",
                 "arpDown", "arpDownUp", "arpThirds", "arpConverge", "arpDiverge", "arpThumb", "arpTop",
                 "arpOctaves", "arpDyads", "arpBallad", "arpHarp", "arpDown16", "arpTripletUpDown",
                 "arpSextuplet", "arpDouble", "arpSyncopated", "arpGallop", "arpOffbeat", "arpTrance",
                 "arpPhrase2", "arpPhrase4", "arpBuild4", "arpRandom",
                 "picking", "travis", "fingerstyle", "pedalTone", "compBossa", "skankReggae",
                 "stabsFunk", "houseStab", "popBallad", "chuckBerry", "riffPower", "riffGallop",
                 "arpEvolve8", "arpEvolve16", "riffRock16", "popDev1", "popDev2", "popDev3",
                 "popDev4", "popDev5", "rockDev1", "rockDev2", "rockDev3", "rockDev4", "rockDev5",
                 "jazzDev1", "jazzDev2", "jazzDev3", "jazzDev4", "jazzDev5", "funkDev1", "funkDev2",
                 "funkDev3", "funkDev4", "funkDev5", "reggaeDev1", "reggaeDev2", "reggaeDev3",
                 "reggaeDev4", "reggaeDev5", "bassRoot", "bassRootFifth", "bassWalking",
                 "bassRootOctave", "bassArp", "bassPump", "bassFunk", "bassDisco", "bassReggae",
                 "bassWalk8", "bassRiff16"]
ARP_SCALES = ["chord", "major", "minor", "pentaMajor", "penta", "blues", "dorian", "mixolydian",
              "harmMinor", "wholeTone"]
DRIVE_TYPES = ["clean", "boost", "overdrive", "distortion", "fuzz", "metal"]   # rang = driveOverride

# « level » : point de départ GROSSIER par saturation (pas une statistique de la banque) et bornes d'alerte larges.
LEVEL_HINT = {"clean": 7, "boost": 3, "overdrive": 0, "distortion": -8, "fuzz": -8, "metal": -15}
LEVEL_ALERT = (-25, 21)

# Identifiants des 1032 SONS D'USINE (2026-12-10) : un .fx qui porte l'un d'eux le REMPLACE
# (surcharge) au lieu de créer un son neuf.
FACTORY_IDS = set("""
soundpilot-blues bbking clapton-clean knopfler srv hendrix-clean mayer rolandjazz country
soundpilot-cleanrock cr-stairway cr-rooster cr-dontcry cr-stillloving cr-myfriends cr-comeasyouare
cr-sayitaintso cr-santeria cr-nothingelse cr-wishyou cr-wonderwall cr-patience cr-black
cr-underbridge cr-hotelcali cr-everybreath cr-message cr-streets cr-withorwithout cr-fadetoblack
cr-tearsinheaven cr-morethanwords cr-behindblue cr-timeslikethese cr-champagne cr-otherside
cr-freefallin cr-goodriddance cr-dustinwind cr-sultans soundpilot-jazzrock jr-metheny jr-carlton
jr-robbenford jr-scofield jr-mikestern jr-ritenour jr-benson jr-joepass jr-wes jr-martino
jr-rosenwinkel jr-holdsworth jr-dimeola jr-jeffbeck jr-steelydan jr-gambale jr-henderson jr-khan
jr-bullock jr-krantz fusion-fifth fusion-leslie soundpilot-classicrock santana slash acdc zeppelin
stones brianmay soundpilot-lead queen-friends queen-wewillrock evh hendrix-fuzz octavia neilyoung
theedge brownface-harmtrem tonebender-britfuzz gilmour garymoore satriani vai ericjohnson
soundpilot-metal ratm metallica pantera pantera-cowboys sepultura slayer megadeth maiden sabbath
lambofgod tool bogner-djent metalzone thrash dual-recto-5150 hm2-buzzsaw doom-sludge
soundpilot-grunge nirvana-teen nirvana-come aliceinchains aic-manbox soundgarden pearljam stp
pumpkins foofighters pixies pixies-mind-lead lead-pingpong lead-dualamp soundpilot-punk weezer
offspring greenday blink182 rhcp strokes muse arctic indiepop indie-klon-jangle soundpilot-bass
motown flea lemmy geddy harris cliff wes benson grantgreen larrycarlton robbenford bonamassa
petergreen albertking freddieking buddyguy chetatkins voodoo cream-sunshine freebird townshend
blackmore thinlizzy boston aerosmith zztop zztop-lagrange zztop-lagrange-rond tompetty clapton-woman
santana-europa yngwie petrucci paulgilbert randyrhoads zakkwylde guthrie nuno andytimmons crossroads
vai-love gnr-lead hotelcalifornia pinkfloyd-money allman topgun-anthem slipknot soad korn deftones
gojira meshuggah inflames trivium a7x disturbed rammstein judaspriest anthrax machinehead killswitch
radiohead nin qotsa jackwhite janes mudhoney bush beck-loser beck-souljerk-verse
beck-souljerk-chorus southpark-end sum41 ramones sexpistols clash cardigans-game
cardigans-game-gimmick paramore falloutboy mcr oasis oasis-supersonic-lead oasis-supersonic-rythm
thecure californication bootsy larrygraham marcusmiller wooten chic rocco verdine markking
stanleyclarke flea-slap thundercat joedart talwilkenfeld nathaneast pino jpj entwistle mccartney
waters chrissquire jackbruce claypool tim-ratm mikedirnt sting tinaweymouth nikkisixx krist
matt-freeman trujillo ellefson rexbrown alexwebster geezer jaco roncarter mingus carolkaye duckdunn
astonbarrett robbieshakespeare dubbass synthbass suicidal stp-interstate stp-plush weezer-blue
pumpkins-cherub sublime soundgarden-bhs sloy gnr-paradise gnr-welcome direstraits-money
filter-heyman pixies-mind stp-bigbang garymoore-parisienne gnr-youcouldbemine gnr-sweetchild
nirvana-inbloom nirvana-lithium whitestripes-sna offspring-comeout greenday-basket acdc-thunder
acdc-thunder-rythm radiohead-creep ratm-knowyourenemy ratm-killing joanjett-ilrnr gnr-ycbm-rythm
ramones-blitzkrieg whitestripes-sna-solo trust-antisocial frampton-showmeway joewalsh-rockymountain
bonjovi-prayer aerosmith-sweetemotion zapp-morebounce tya-goinghome clawfinger-truth
reef-placeyourhands funk-nilerodgers funk-jimmynolen funk-prince-kiss funk-almckay funk-corywong
papooz-annwants papooz-greenjuice papooz-nightsketches soul-cropper-dockofbay soul-hodges-letsstay
soul-motown-mygirl soul-dangelo-brownsugar disco-beegees-stayinalive disco-kc-getdowntonight
disco-mj-dontstop disco-jamiroquai-cannedheat reggae-marley-stiritup reggae-juniormarvin-isthislove
reggae-ranglin-ska reggae-dub-blackark midi-drums midi-piano-major midi-epiano midi-flute-guitar
midi-organ-delay poly-pad poly-lead-square poly-organ poly-subbass poly-strings poly-pulse
poly-pulse-8 poly-shimmer poly-vowel poly-freeze-drone poly-8bit poly-bells-shifter
poly-harmony-thirds poly-reverse-swell poly-phaser-sweep poly-flanger-jet poly-univibe-psy
poly-harmtrem poly-gated-80s poly-supersaw poly-autowah-funk poly-cascade pinkfloyd-shineon
smiths-howsoon trower-bridge deeppurple-smoke deeppurple-smoke-solo ccr-bayou rush-spiritofradio
vanhalen-unchained heart-barracuda police-walkingmoon srv-coldshot setzer-rockabilly isley-thatlady
rhcp-higherground filter-heyman-bass gnr-ycbm-bass blur-girlsboys duff deedee adamclayton johndeacon
cliffwilliams genesimmons newsted soundpilot-electro dp-around dp-dafunk dp-robotrock dp-onemore
dp-harderbetter justice-genesis stardust modjo cassius prydz-callon techno-detroit techno-berlin
techno-acid techno-minimal techno-hard techno-dub techno-industrial trance-uplift psytrance goa
rave-hoover rave-stab dubstep-wobble brostep-growl riddim reese neurofunk liquid-dnb trap-808
trap-lead boombap lofi-hiphop phonk drill gfunk synthwave-lead retrowave-pad outrun vaporwave
darksynth dub-siren dub-echo steppers chip-lead chip-arp chip-sub ambient-pad cinematic-drone
shimmer dj-riser dj-telephone dj-megaphone dj-filtersweep robot cylon vocoder-ish fm-bell supersaw
pluck acid-303 squarelead subbass bleep ringstab autowah-funk wah-crybaby wah-vox wah-funk wah-bass
wah-fuzz wah-cocked kirk-wah shaft mayfield clapton-wah schenker-wah srv-wah ped-bluesbreaker
ped-timmy ped-odr1 ped-sd1 ped-od1 ped-distplus ped-guvnor ped-ratturbo ped-shredmaster
ped-metalzone ped-hm2 ped-fuzzface-ge ped-muff-triangle ped-maestrofz wdf-ts wdf-rat wdf-muff
comp-opto comp-bus bass-nyc750 bass-tweed bass-cali400 bass-citrus200 bass-britgreen wobble-slow
crush-lofi deephouse techhouse futurehouse discohouse ukgarage afrohouse melodictechno hardstyle
gabber schranz futurebass jungle jumpup ukdrill-melodic italodisco eurodance synthpop newwave fmbass
arp-techno hoover-rave pluck-trance saw-stab organ-house idm-glitch drone-dark newage-pad dj-impact
dj-downlifter dj-gatetrance dj-sidechain dj-noise-riser trap-bell soundpilot-voice voice-clear
voice-warm voice-vocorobot voice-vocochoir voice-choir-minor voice-choir-sus4 voice-choir-organ
voice-choir-brass voice-choir-flute voice-choir-aah voice-choir-bells voice-choir-wide
voice-choir-8bit voice-choir-80s voice-choir-ghost voice-choir-drone voice-choir-midi
voice-choir-epiano voice-choir-cello voice-choir-accordion voice-choir-pwm voice-choir-wobble
voice-choir-church voice-choir-tuba voice-choir-vibes voice-choir-theremin voice-choir-kazoo
voice-choir-ooh voice-midi-piano-dry voice-midi-organ-dry voice-midi-sax-dry voice-midi-trumpet-dry
voice-midi-bass-dry voice-midi-nylon-dry voice-midi-piano-hall voice-midi-epiano-trem
voice-midi-strings-slow voice-midi-cello voice-midi-flute-echo voice-midi-panflute-penta
voice-midi-organ-blues voice-midi-glock-major voice-midi-lead-saw voice-midi-theremin
voice-midi-beatbox voice-midi-plus-piano voice-midi-plus-strings voice-midi-plus-choir
voice-midi-plus-bass voice-midi-piano-major voice-midi-piano-minor-dry voice-midi-organ-m7
voice-midi-pad-maj7 voice-midi-choir-major voice-midi-brass-fifths voice-midi-strings-sus4
voice-midi-epiano-dom7-dry voice-midi-arp-piano voice-midi-arp-nylon-dry voice-midi-arp-synth-16
voice-midi-arp-harp voice-midi-arp-epiano-alberti voice-midi-arp-bass-eighths
voice-midi-arp-pad-evolve voice-tune-soft voice-tune-hard voice-tune-trap voice-fastcars-superstars
voice-double-wall voice-female voice-male voice-child voice-giant-formant voice-choir-stack
voice-choir-gospel voice-live-pro voice-ott voice-stutter voice-reverse-swell voice-cloud
voice-wide-stage voice-autopan voice-duckecho voice-broadcast voice-pop voice-rock voice-rap
voice-intimate voice-double voice-slapback voice-hall voice-stadium voice-gospel voice-deess
voice-lowcut voice-air voice-deep voice-monster voice-high voice-chipmunk voice-fifth voice-robot
voice-vocoder voice-telephone voice-megaphone voice-lofi voice-glitch voice-cb voice-cellphone
voice-brokenspk voice-underwater voice-alien voice-cosmic voice-whisper voice-sublime voice-oldphone
voice-radio1930 voice-intercom voice-choir-octave voice-third voice-godvoice voice-transmission
voice-eq-mud voice-eq-presence voice-eq-nasal voice-eq-body voice-eq-bright voice-exciter voice-tube
voice-silk voice-wide voice-harm-third-up voice-harm-third-down voice-harm-sixth-down voice-harm-duo
voice-harm-trio voice-harm-minor voice-harm-gospel voice-harm-octaves voice-harm-detune
voice-harm-shimmer voice-darklord voice-elf voice-spectre voice-dalek voice-giant voice-cassette
voice-gramophone voice-answering voice-beck-souljerk voice-beck-souljerk-dbl voice-beck-stealbody
voice-handset voice-walkie voice-bullet voice-guitaramp voice-am-radio voice-headphones
voice-bedroom-8track voice-double-lofi midi-sitar midi-sitar-tampura midi-oud midi-qanun
midi-santour-arp midi-harp midi-harp-arp midi-violin midi-fiddle midi-cello midi-strings-tremolo
midi-pizzicato midi-ney midi-zurna midi-clarinet-taksim midi-koto midi-shamisen midi-perc-hands
orient-sitar-elec orient-sitar-fuzz orient-drone-freeze orient-oud-clean orient-hijaz-thirds
orient-violin-bow midi-erhu midi-guzheng midi-pipa-trem midi-dizi midi-sheng midi-shakuhachi
midi-japan-koto-sus4 midi-taiko orient-china-fifths orient-japan-fourths placebo-sleeping
placebo-goodbye pinkfloyd-breathe pinkfloyd-anycolour filter-takeapicture radiohead-weirdfishes
radiohead-streetspirit rhcp-underthebridge rhcp-snow swell-violin-ambient swell-violin-quick
swell-violin-fast swell-violin-arp swell-violin-bow swell-violin-chords-quick swell-violin-chords
rvb-swell-chords rvb-swell-chords-quick hold-halo hold-halo-quick hold-cathedral cloud-stardust
cloud-swarm swell-cello-slow sustainer-santana sustainer-fifth-drone acoustic-folk-sim
acoustic-nylon-sim acoustic-dobro-slide transient-funk-punch stepfilter-trance stepfilter-wah-funk
trem-square-percussion trem-ramp-swell siren-beat-1bar siren-8th-1bar siren-beat-2bars
siren-8th-2bars tapestop-dj-break tapestop-dive-whammy delay-pattern-edge delay-pattern-quad-ambient
bass-b7k-crossover bass-sansamp-classic bass-svt-di-warm bass-tonehammer-grit bass-fuzz-clean-lows
bass-synth-funk-square bass-synth-sub-dub bass-synth-saw-electro bass-fretless-jaco bass-pog-organ
bass-slap-transient bass-swell-cinematic drum-kick-punch drum-kick-jazz-feather
drum-kick-metal-click drum-kick-motown drum-kick-bonham drum-kick-808 drum-kick-disco
drum-snare-crack drum-snare-jazz-brush drum-snare-gated-80s drum-snare-bonham drum-snare-metal
drum-snare-grohl drum-snare-funky-drummer drum-snare-copeland drum-snare-ringo drum-snare-gadd
drum-snare-chad drum-snare-trap drum-snare-dub drum-snare-industrial drum-hh-crisp drum-hh-dark
drum-hh-lofi drum-hh-tony-allen drum-hh-copeland drum-hh-porcaro drum-toms-rock drum-toms-gated-80s
drum-toms-jazz-warm drum-toms-bonham drum-toms-ringo drum-toms-electro drum-oh-air drum-oh-vintage
drum-oh-ott drum-oh-wide drum-oh-smooth drum-ride-smooth drum-ride-jazz drum-ride-bright
drum-crash-bright drum-crash-smooth drum-crash-reverse drum-room-natural drum-room-crushed
drum-room-bonham drum-room-gated drum-room-lofi drum-pad-tight drum-pad-trap drum-pad-industrial
drum-pad-lofi-hiphop drum-pad-glitch drum-perc-warm drum-perc-congas drum-perc-cajon
drum-perc-shaker-air drum-kit-glue drum-kit-vintage-60s drum-kit-modern-metal drum-kit-80s-gated
drum-kit-bonham drum-kit-lofi-tape drum-kit-live-pa g2b-soundpilot g2b-motown g2b-jazz-finger
g2b-pick-rock g2b-grind g2b-modern g2b-funk-envelope g2b-dub g2b-fretless g2b-fuzz g2b-midi-finger
g2b-midi-pick g2b-midi-fretless g2b-midi-slap g2b-midi-upright g2b-midi-synth g2b-midi-acid
gogo-bass g2b-gogo voice-bullhorn voice-megaphone-stadium voice-horn-pa voice-megaphone-far
voice-cone voice-megaphone-robot voice-duo-octdown voice-duo-octup voice-duo-octdown-dirty
voice-duo-fifth voice-duo-megaphone voice-duo-telephone voice-duo-robot voice-duo-twosingers
crunch-snap-deluxe crunch-snap-ac30 crunch-snap-plexi crunch-snap-nashville crunch-snap-800
dist-snap-ts800 dist-snap-plexi dist-snap-hotrod dist-snap-slo dist-snap-rodent royalblood-kerr
royalblood-kerr-bass tingtings-notmyname tingtings-shutup wytches-gravedweller wytches-surf
angine-guitare angine-ringmod angine-basse dfa1979-keeler dfa1979-guitar blackkeys-auerbach tysegall
osees-dwyer thekills-hince bloodredshoes japandroids-king kyuss-homme kinggizzard idles fontainesdc
viagraboys mbv-shields sonicyouth dinosaurjr-mascis slowdive mogwai eits noirdesir-sergetg
telephone-bertignac m-chedid ritamitsouko-chichin phoenix-1901 lasttrain shakaponk voivod-piggy
malajube galaxie-langevin dickdale shadows-marvin linkwray-rumble duaneeddy-twang western-morricone
tameimpala-parker khruangbin-speer mdoumoctar stvincent belew-animals fripp edobrien-sustain
polyphia-henson tosin-abasi covet-yvette battles-williams mastodon ghost alcest-neige garyclarkjr
derektrucks-slide albertcollins tremonti hmns-bass hmns-bass-g2b hmns-gtr-verse hmns-gtr-chorus
hmns-voice dj-boom-filter dj-sub-drop dj-boom-cathedral dj-boom-dub dj-thunder dj-boom-crush
dj-boom-808 dj-boom-indus dj-boom-tape dj-boom-cinema dj-boom-jet dj-boom-acid dj-boom-power
dj-boom-up dj-boom-up-double dj-boom-up-crystal dj-boom-up-siren dj-boom-up-fuzz dj-boom-up-dub
midi-piano-minor midi-piano-jazz-m7 midi-piano-bright midi-piano-honky midi-piano-strings
midi-epiano-fm midi-epiano-neosoul midi-clavinet midi-harpsichord midi-vibraphone midi-marimba
midi-musicbox midi-steeldrums midi-kalimba midi-tubular-bells midi-organ-rock midi-organ-church
midi-accordion midi-harmonica midi-bass-finger midi-bass-slap midi-bass-fretless midi-bass-acid
midi-brass-section midi-trumpet midi-trumpet-muted midi-sax-alto midi-sax-tenor midi-strings-major
midi-synstrings-80s midi-choir-aah midi-pad-maj7 midi-pad-halo midi-lead-saw midi-lead-chiptune
midi-lead-fifths midi-panflute midi-ocarina midi-bagpipes midi-drums-jazz midi-drums-brush
midi-drums-808 midi-drums-electro midi-drums-room midi-drums-power midi-drums-orchestra
midi-arp-penta-saw midi-arp-dorian-epiano midi-arp-blues-organ midi-arp-pentamaj-marimba
midi-arp-mixo-harp midi-arp-harmminor-harpsi midi-arp-whole-celesta midi-arp-penta-kalimba
midi-arp-major-musicbox midi-arp-steel-penta midi-arp-sitar-orient midi-arp-acid-penta
midi-arp-dorian-pad midi-arp-trance midi-comp-reggae-organ midi-comp-bossa-nylon
midi-comp-house-piano midi-comp-funk-clav midi-comp-brass-funk midi-comp-ballad-piano
midi-comp-banjo-travis voice-char-gigachad voice-char-trailer voice-char-radiohost
voice-timbre-male-1 voice-timbre-male-2 voice-timbre-male-3 voice-timbre-female-1
voice-timbre-female-2 voice-timbre-female-3 voice-live-fchoir-thirds voice-live-fchoir-ooh
voice-live-mchoir voice-live-harm-up voice-live-duo-fem-octave voice-live-duo-male-octave
voice-stage-wedge voice-stage-iem
""".split())

# Champs de PERFORMANCE : effacés à l'import (ils décrivent l'installation de l'auteur).
PERFORMANCE = ["savedOutputVolume", "savedInputGainDb", "savedBoostEngaged",
               "savedBoostLevelDb", "savedBoostGainDb", "savedBoostType"]

# ─── Schéma des réglages ─────────────────────────────────────────────────────
# (type, min, max) — min/max = plage CONSEILLÉE (curseurs de l'app) ; hors plage = ALERTE
# (l'app borne). Types : num (nombre), int (entier), bool, str, ou un ensemble de valeurs
# entières autorisées (enum), ou de textes autorisés (choice). None = pas de borne.
N, I, B, S = "num", "int", "bool", "str"


def rng(t, lo=None, hi=None):
    return (t, lo, hi)


def enum(*vals):
    return ("enum", set(vals), None)


def choice(vals):
    """Texte à prendre dans une liste (instrument, accord, phrasé…)."""
    return ("choice", list(vals), None)


PARAMS = {
    # identité (ceux du niveau effet l'emportent)
    "id": rng(S), "name": rng(S), "gear": rng(S), "category": rng(S), "isUser": rng(B),
    "updatedAt": rng(S), "notes": rng(S),
    # ampli
    "ampID": rng(S), "ampGainDb": rng(N, -6, 24), "ampBass": rng(N, -12, 12), "ampMid": rng(N, -12, 12),
    "ampTreble": rng(N, -12, 12), "ampPresence": rng(N, -12, 12), "ampCab": rng(N, -12, 12),
    "circuitTone": rng(B), "tubeModel": rng(B),
    # compresseur
    "comp": rng(N, 0, 1), "compType": enum(0, 1, 2, 3, 4),
    # saturation
    "driveOverride": enum(None, 0, 1, 2, 3, 4, 5), "drive": rng(N, 0, 1), "driveMix": rng(N, 0, 1),
    "eqMidBoost": rng(B), "driveBias": rng(N, 0, 1), "driveTone": rng(N, 0, 1),
    "driveTight": rng(N, 0, 1), "driveDyn": rng(N, 0, 1), "sagScale": rng(N, 0, 2),
    "driveVoice": rng(I, 0, 25), "boostDb": rng(N, 0, 18), "boostType": enum(0, 1, 2, 3),
    "wdfPedal": enum(0, 1, 2, 3, 4), "chainRoute": enum(0, 1, 2),
    # baffle / étage de puissance
    "cabID": rng(S), "cabIDB": rng(S), "cabBlend": rng(N, 0, 1), "cabWidth": rng(N, 0, 1),
    "cabOn": rng(B), "powerAmt": rng(N, 0, 1), "powerPresence": rng(N, 0, 1),
    "powerDepth": rng(N, 0, 1), "spkImpAmt": rng(N, 0, 1), "preOutDb": rng(N, -24, 0),
    # modulation
    "modMode": enum(*range(0, 11)), "modRate": rng(N, 0.05, 20), "modDepth": rng(N, 0, 1),
    "modMix": rng(N, 0, 1), "modFeedback": rng(N, 0, 0.95), "modDiv": rng(I, 0, 11),
    # delay
    "delayMs": rng(N, 0, 2000), "delayFeedback": rng(N, 0, 95), "delayMix": rng(N, 0, 100),
    "delayToneHz": rng(N, 800, 12000), "dlyModeled": rng(B), "delayWow": rng(N, 0, 1),
    "delaySat": rng(N, 0, 1), "delayKind": enum(0, 1, 2, 3), "delayPing": rng(B),
    "delayDual": enum(0, 1, 2, 3, 4), "delayDualMix": rng(N, 0, 1), "delayDiv": rng(I, 0, 11),
    "mixSchema": rng(I, 1, 2), "tempoSchema": rng(I, 0, 1),
    "toneSchema": rng(I, 0, 1),
    # réverbe
    "reverbPreset": enum(*range(-1, 13)), "reverbMix": rng(N, 0, 100), "rvbModeled": rng(B),
    "rvbType": enum(0, 1, 2, 3), "rvbDecay": rng(N, 0, 1), "rvbTone": rng(N, 0, 1),
    "rvbPredelayMs": rng(N, 0, 120), "rvbShimmer": rng(N, 0, 1), "rvbGate": rng(N, 0, 1),
    "rvbPreDiv": rng(I, 0, 11), "roomIR": rng(S), "rvbSwellMs": rng(N, 0, 3000),
    # nappe tenue qui suit les accords
    "ahLevel": rng(N, 0, 1), "ahFadeMs": rng(N, 60, 1500), "ahSens": rng(N, 0, 1),
    # EQ / gate / bruit / utilitaires
    "eqOn": rng(B), "eqLowDb": rng(N, -12, 12), "eqMidHz": rng(N, 200, 5000),
    "eqMidDb": rng(N, -12, 12), "eqMidQ": rng(N, 0.3, 5), "eqHighDb": rng(N, -12, 12),
    "gateOn": rng(B), "gateThreshDb": rng(N, -70, 0), "gateRange": rng(N, 0, 1),
    "gateRelMs": rng(N, 1, 300), "gateRelDiv": rng(I, 0, 11),
    "noiseReductionOn": rng(B), "noiseReductionAmount": rng(N, 0, 1),
    "gestureNROn": rng(B), "gestureNRAmount": rng(N, 0, 1), "strongNR": rng(B), "nrAdaptive": rng(B),
    "cleanBoostDb": rng(N, 0, 24), "polarityInv": rng(B), "limiterDb": rng(N, 0, 18),
    "level": rng(N, -24, 24),
    "geqOn": rng(B), "geqBands": ("list10", -12, 12), "loCutHz": rng(N, 20, 400),
    "hiCutHz": rng(N, 2000, 20000),
    "lofiPreset": enum(*range(-1, 22)), "lofiMix": rng(N, 0, 100),
    # routage
    "stageOrder": ("intlist", 1, 12), "mutedStages": ("intlist", 1, 13),
    # entrée / captures
    "inZOn": rng(B), "inZPickup": enum(0, 1, 2, 3), "inZLoadK": rng(N, 0, 1000),
    "inZCablePF": rng(N, 100, 1000), "namMakeupDb": rng(N, -24, 24), "namMorph": rng(N, 0, 1),
    "namBMakeupDb": rng(N, -24, 24), "captureInDb": rng(N, -24, 12),
    "namModel": rng(S), "namModelB": rng(S), "lstmModel": rng(S),
    "pedalNamModel": rng(S), "pedalNamOn": rng(B), "pedalNamMakeupDb": rng(N, -24, 24),
    # capodastre
    "capoOn": rng(B), "capoFrets": rng(I, -12, 12), "capoFromTuningID": rng(S), "capoToTuningID": rng(S),
    # sous-objets
    "electro": ("obj", "electro", None), "voice": ("obj", "voice", None),
    "instr": ("obj", "instr", None), "laneB": ("obj", "laneB", None),
    "setup": ("obj", "setup", None), "guitarSynth": ("obj", "guitarSynth", None),
    "modifiers": ("objlist", "modifier", None), "pedals": ("any", None, None),
}
for k in PERFORMANCE:
    PARAMS[k] = rng(B) if k == "savedBoostEngaged" else (rng(I) if k == "savedBoostType" else rng(N))

SUB = {
    "electro": {
        "octOn": rng(B), "octMix": rng(N, 0, 1), "ringOn": rng(B), "ringFreq": rng(N, 20, 1200),
        "ringMix": rng(N, 0, 1), "ringMode": enum(0, 1), "crushOn": rng(B), "crushBits": rng(N, 1, 16),
        "crushDown": rng(N, 1, 50), "filtOn": rng(B), "filtCutoff": rng(N, 80, 7000),
        "filtReso": rng(N, 0, 1), "filtLFORate": rng(N, 0, 20), "filtLFODiv": rng(I, 0, 11),
        "filtLFODepth": rng(N, 0, 1), "filtEnvAmt": rng(N, 0, 1), "filtMode": enum(0, 1, 2),
        "wahType": enum(0, 1, 2, 3, 4, 5), "pitchSemi": rng(I, -24, 24), "pitchMix": rng(N, 0, 1),
        "pitchSemi2": rng(I, -24, 24), "pitchMix2": rng(N, 0, 1), "pitchFine": rng(N, -100, 100),
        "pitchFine2": rng(N, -100, 100), "pitchHarm": enum(0, 1), "pitchKey": rng(I, 0, 12),
        "pitchScale": enum(0, 1, 2, 3, 4), "pitchDeg": enum(0, -7, -5, -4, -3, -2, 2, 3, 4, 5, 7),
        "pitchDeg2": enum(0, -7, -5, -4, -3, -2, 2, 3, 4, 5, 7), "freezeOn": rng(B),
        "freezeLevel": rng(N, 0, 1),
    },
    "voice": {
        "lowCutOn": rng(B), "lowCutHz": rng(N, 20, 1000), "deEssOn": rng(B), "deEssFreq": rng(N, 3000, 10000),
        "deEssAmt": rng(N, 0, 1), "pitchOn": rng(B), "pitchCents": rng(N, -1200, 1200),
        "vocOn": rng(B), "vocCarrier": enum(0, 1, 2), "vocNote": rng(I, 24, 96), "vocChord": enum(*range(0, 10)),
        "vocMix": rng(N, 0, 1), "vocNoise": rng(N, 0, 1), "vocTone": rng(N, 0, 1), "vocWave": enum(*range(0, 22)),
        "afbOn": rng(B), "afbSens": rng(N, 0, 1), "afbDepth": rng(N, 0, 1), "afbDuck": rng(N, 0, 1),
        "tuneOn": rng(B), "tuneSpeed": rng(N, 0, 1), "tuneAmt": rng(N, 0, 1), "tuneKey": rng(I, 0, 12),
        "tuneScale": enum(*range(0, 9)), "voFormant": rng(N, -12, 12),
        "dblOn": rng(B), "dblVoices": enum(1, 2, 3, 4), "dblSpread": rng(N, 5, 40), "dblDetune": rng(N, 0, 1),
        "dblMix": rng(N, 0, 1), "dblWidth": rng(N, 0, 1),
        "choirOn": rng(B), "choirDeg1": enum(0, -7, -5, -4, -3, -2, 2, 3, 4, 5, 7),
        "choirDeg2": enum(0, -7, -5, -4, -3, -2, 2, 3, 4, 5, 7), "choirDeg3": enum(0, -7, -5, -4, -3, -2, 2, 3, 4, 5, 7),
        "choirMix": rng(N, 0, 1), "choirWidth": rng(N, 0, 1), "choirHuman": rng(N, 0, 1),
        "riderOn": rng(B), "riderTargetDb": rng(N, -30, -6), "riderRangeDb": rng(N, 3, 18), "riderSpeed": rng(N, 0, 1),
        "breathOn": rng(B), "breathAmt": rng(N, 0, 1), "plosOn": rng(B), "plosAmt": rng(N, 0, 1),
        "excOn": rng(B), "excFreqHz": rng(N, 1500, 8000), "excAmt": rng(N, 0, 1),
        "mbOn": rng(B), "mbAmt": rng(N, 0, 1), "mbUp": rng(N, 0, 1), "mbSpeed": rng(N, 0, 1),
        "stutOn": rng(B), "stutSliceMs": rng(N, 20, 2000), "stutCycleMs": rng(N, 100, 8000), "stutCount": rng(I, 1, 32),
        "stutMix": rng(N, 0, 1), "stutDecay": rng(N, 0, 1), "rvbReverse": rng(B), "revChunkMs": rng(N, 100, 1500),
        "dlyDuck": rng(N, 0, 1), "cloudOn": rng(B), "cloudGrainMs": rng(N, 20, 400), "cloudDensity": rng(N, 2, 60),
        "cloudSpread": rng(N, 0, 1), "cloudMix": rng(N, 0, 1), "cloudSpanMs": rng(N, 100, 3000),
        "wideOn": rng(B), "wideMode": enum(0, 1, 2), "wideAmt": rng(N, 0, 1), "wideRateHz": rng(N, 0.05, 8),
    },
    "instr": {
        "swellOn": rng(B), "swellAttackMs": rng(N, 50, 1500), "swellSens": rng(N, 0, 1),
        "trsOn": rng(B), "trsAttack": rng(N, -1, 1), "trsSustain": rng(N, -1, 1),
        "fbkOn": rng(B), "fbkHarm": enum(0, 1, 2, 3), "fbkLevel": rng(N, 0, 1), "fbkOnsetMs": rng(N, 100, 2000),
        "acsOn": rng(B), "acsBody": enum(0, 1, 2, 3), "acsAmt": rng(N, 0, 1), "acsTone": rng(N, 0, 1),
        "filtSeq": enum(*range(0, 6)), "filtSeqSteps": rng(I, 2, 16), "filtSeqRateHz": rng(N, 0.5, 40),
        "filtSeqDiv": rng(I, 0, 11), "modShape": enum(0, 1, 2, 3, 4),
        "tapeStopOn": rng(B), "tapeStopMode": enum(0, 1), "tapeStopMs": rng(N, 200, 3000),
        "dlyPattern": enum(*range(0, 6)), "dlyPatternMix": rng(N, 0, 1),
        "xoverHz": rng(N, 0, 400), "xoverLowDb": rng(N, -12, 6),
        "bsyOn": rng(B), "bsyWave": enum(0, 1, 2, 3), "bsyOct": enum(-1, 0, 1), "bsyCutoff": rng(N, 100, 4000),
        "bsyReso": rng(N, 0, 1), "bsyEnv": rng(N, 0, 1), "bsyDecayMs": rng(N, 50, 1000), "bsyMix": rng(N, 0, 1),
        "diType": enum(0, 1, 2, 3, 4), "diDrive": rng(N, 0, 1), "diBlend": rng(N, 0, 1), "diPresence": rng(N, -1, 1),
        "octMode": enum(0, 1), "octUpMix": rng(N, 0, 1), "frlOn": rng(B), "frlAmt": rng(N, 0, 1),
    },
    "laneB": {
        "on": rng(B), "blend": rng(N, 0, 1), "width": rng(N, 0, 1), "driveType": enum(0, 1, 2, 3, 4, 5),
        "driveGain": rng(N, 0, 1), "cabID": rng(S), "cabVoice": enum(0, 1, 2), "ampID": rng(S),
    },
    "setup": {"pickup": enum(0, 1, 2, 3, 4), "coil": enum(0, 1, 2, 3), "tone": rng(N, 0, 10)},
    "modifier": {
        "id": rng(S), "enabled": rng(B), "source": rng(S), "dest": rng(S), "rateHz": rng(N, 0, 40),
        "rateDiv": rng(I, 0, 11), "low": rng(N, 0, 1), "high": rng(N, 0, 1), "startPhase": rng(N, 0, 1),
        "steps": ("numlist", 0, 1), "retrig": rng(B), "cycles": rng(I, 0, 1000),
    },
    "guitarSynth": {
        "on": rng(B), "plugin": rng(B), "voice": choice(GS_VOICES), "variation": rng(I, 0, 64), "drumKit": rng(I, 0, 64),
        "chord": choice(GS_CHORDS),
        "perString": rng(B), "stringChords": ("strlist", GS_CHORDS, None),
        "stringVoices": ("strlist", GS_VOICES + ["guitar"], None),
        "stringGuitars": ("strlist", GS_STRING_GUITARS, None), "stringTransposes": ("intlist", -48, 48),
        "modMode": enum(*range(0, 11)), "modRate": rng(N, 0.05, 20), "modDepth": rng(N, 0, 1), "modMix": rng(N, 0, 1),
        "delayOn": rng(B), "delayMs": rng(N, 0, 2000), "delayFeedback": rng(N, 0, 95), "delayMix": rng(N, 0, 100),
        "modDiv": rng(I, 0, 11), "delayDiv": rng(I, 0, 11), "reverbType": rng(I, -1, 12), "reverbMix": rng(N, 0, 100),
        "volumeDb": rng(N, -24, 18), "transpose": rng(I, -48, 48), "sensitivity": rng(N, 0, 1), "sustain": rng(N, 0, 1),
        "bend": rng(B), "attackLevel": rng(N, 0, 1), "retrigger": rng(N, 0, 1), "stickyStrings": rng(B),
        "autoLevels": rng(B), "solo": rng(B), "arpOn": rng(B), "arpPhrasing": choice(ARP_PHRASINGS), "arpLength": rng(I, 0, 11),
        "arpStart": rng(I, 0, 3), "arpLatch": rng(B), "arpTakeNow": rng(B), "arpLoop": rng(B), "arpSpeed": rng(N, 0.25, 4),
        "arpSync": rng(I, 0, 1),
        "noteSnap": choice(("off", "bar", "beats2", "beat", "half", "third", "quarter", "sixth", "eighth")),
        "arpScale": choice(ARP_SCALES),
        "arpNotes": rng(I, 0, 12),
        "arpVariation": choice(("none", "octave", "mirror", "inversion", "fill", "shuffle", "breath", "arc")),
        "arpGate": choice(("staccato", "short", "normal", "long", "held")),
        "arpSwing": choice(("straight", "light", "triplet")),
        "arpFigure": ("any", None, None), "arpPreset": rng(S),   # arpège écrit note par note (check_figure)
        "scaleKey": rng(I, 0, 11), "scaleKind": rng(I, 0, 8), "palmMute": rng(B), "rhythm": rng(B), "stringPairs": rng(B),
        "drumMap": ("intlist", 27, 87), "percMap": ("intlist", 27, 87),
    },
}

ALLOW_UNKNOWN = False   # --allow-unknown : clé inconnue = ALERTE au lieu d'ERREUR

DOC_KEYS = {"format", "formatVersion", "generator", "createdAt", "author", "pack", "defaultCategory", "effects"}
EFFECT_STR = ["id", "name", "gear", "category", "scope", "notes", "replaces", "base"]
EFFECT_KEYS = set(EFFECT_STR) | {"tags", "params", "adjust"}

# ─────────────────────────────────────────────────────────────────────────────


class Report:
    def __init__(self, label):
        self.label = label
        self.lines = []
        self.errors = 0
        self.warnings = 0
        self.infos = 0

    def err(self, where, msg):
        self.errors += 1
        self.lines.append(f"  ERREUR  {where}: {msg}")

    def warn(self, where, msg):
        self.warnings += 1
        self.lines.append(f"  ALERTE  {where}: {msg}")

    def unknown(self, where, msg):
        """Clé inconnue : ERREUR (l'app l'ignore en silence), ALERTE avec --allow-unknown."""
        if ALLOW_UNKNOWN:
            self.warn(where, msg)
        else:
            self.err(where, msg + " (--allow-unknown si c'est voulu)")

    def info(self, where, msg):
        self.infos += 1
        self.lines.append(f"  info    {where}: {msg}")


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def suggest(key, known):
    m = difflib.get_close_matches(key, list(known), n=1, cutoff=0.72)
    if not m:
        low = {k.lower(): k for k in known}
        if key.lower() in low:
            m = [low[key.lower()]]
    return f" (voulais-tu « {m[0]} » ?)" if m else ""


def norm_category(raw):
    if not isinstance(raw, str) or not raw.strip():
        return None
    key = raw.strip().lower().replace("-", "").replace("_", "").replace(" ", "")
    for c in CATEGORIES:
        if c.lower() == key:
            return c
    return CATEGORY_ALIASES.get(key)


def check_value(r, where, key, spec, v):
    """Vérifie une valeur contre son type. Retourne False si l'app l'IGNORERA (type faux)."""
    t, lo, hi = spec
    if t == "any":
        return True
    if t == "enum":
        if v is None and None in lo:
            return True
        if not is_int(v):
            if is_num(v) and float(v).is_integer():
                r.info(where, f"« {key} » est un entier : {v} est accepté, écris plutôt {int(v)}")
                v = int(v)
            else:
                r.err(where, f"« {key} » doit être un entier parmi {sorted(x for x in lo if x is not None)} — "
                             f"valeur {json.dumps(v)} IGNORÉE par l'app (défaut utilisé)")
                return False
        if v not in lo:
            r.err(where, f"« {key} » = {v} n'existe pas (valeurs : {sorted(x for x in lo if x is not None)}) — "
                         f"l'app prendra une autre valeur (défaut, ou la plus proche)")
            return False
        return True
    if t == "choice":
        if not isinstance(v, str):
            r.err(where, f"« {key} » doit être un texte (pas {json.dumps(v)}) — IGNORÉ par l'app")
            return False
        if v not in lo:
            r.err(where, f"« {key} » = « {v} » n'existe pas{suggest(v, lo)} — IGNORÉ par l'app. "
                         f"Valeurs : {', '.join(lo)}")
            return False
        return True
    if t == B:
        if not isinstance(v, bool):
            r.err(where, f"« {key} » doit valoir true ou false (pas {json.dumps(v)}) — IGNORÉ par l'app")
            return False
        return True
    if t == S:
        if not isinstance(v, str):
            r.err(where, f"« {key} » doit être un texte (pas {json.dumps(v)}) — IGNORÉ par l'app")
            return False
        return True
    if t in (N, I):
        if not is_num(v):
            r.err(where, f"« {key} » doit être un nombre (pas {json.dumps(v)}) — IGNORÉ par l'app")
            return False
        if t == I and not is_int(v):
            if float(v).is_integer():
                r.info(where, f"« {key} » est un entier : {v} est accepté, écris plutôt {int(v)}")
            else:
                r.err(where, f"« {key} » doit être un ENTIER (pas {v}) — IGNORÉ par l'app")
                return False
        if lo is not None and v < lo - 1e-9 or hi is not None and v > hi + 1e-9:
            r.warn(where, f"« {key} » = {v} hors de la plage conseillée [{lo} … {hi}] (l'app bornera)")
        return True
    if t in ("intlist", "numlist", "strlist", "list10"):
        if not isinstance(v, list):
            r.err(where, f"« {key} » doit être un tableau — IGNORÉ par l'app")
            return False
        for i, x in enumerate(v):
            ok = (isinstance(x, str) if t == "strlist" else (is_int(x) if t == "intlist" else is_num(x)))
            if not ok:
                r.err(where, f"« {key}[{i}] » = {json.dumps(x)} : mauvais type — TOUT le tableau est ignoré par l'app")
                return False
            if t == "strlist" and lo is not None and x not in lo:
                r.err(where, f"« {key}[{i}] » = « {x} » n'existe pas{suggest(x, lo)} — valeurs : {', '.join(lo)}")
                return False
            if t != "strlist" and lo is not None and (x < lo or x > hi):
                r.warn(where, f"« {key}[{i}] » = {x} hors plage [{lo} … {hi}]")
        if t == "list10" and len(v) != 10:
            r.warn(where, f"« {key} » doit compter 10 bandes (31 Hz … 16 kHz), il en a {len(v)}")
        return True
    return True


def check_object(r, where, obj, schema, label):
    """Vérifie un sous-objet tolérant (clé par clé). Retourne les clés valides."""
    good = {}
    for k, v in obj.items():
        if k not in schema:
            r.unknown(where, f"clé inconnue « {label}{k} »{suggest(k, schema)} — ignorée par l'app")
            continue
        if check_value(r, where, label + k, schema[k], v):
            good[k] = v
    return good


def check_guitar_synth(r, where, gs, effect_cat):
    """Bloc « Guitare → instrument » : les tableaux par corde et par case ont une taille fixe."""
    for k in ("stringChords", "stringVoices", "stringGuitars", "stringTransposes"):
        if gs.get(k) and len(gs[k]) != 7:
            r.err(where, f"« guitarSynth.{k} » compte {len(gs[k])} entrée(s) : il en faut 7 (corde grave → aiguë), "
                         f"sinon le tableau est ignoré")
    for k in ("drumMap", "percMap"):
        if gs.get(k) and len(gs[k]) != 105:
            r.err(where, f"« guitarSynth.{k} » compte {len(gs[k])} entrée(s) : il en faut 105 (7 cordes × 15 cases), "
                         f"ou [] pour la carte d'usine")
    if "on" not in gs or (not gs["on"] and effect_cat in ("midiSynth", "voiceSynth", "bassFromGuitar")):
        r.warn(where, "« guitarSynth » sans « on »: true : l'instrument restera COUPÉ")
    if gs.get("on") and gs.get("plugin"):
        r.warn(where, "« guitarSynth.plugin »: true — l'instrument en plugin ne voyage pas dans le .fx : sans plugin "
                      "chargé dans le rack, c'est « voice » qui joue")
    check_figure(r, where, gs)
    if gs.get("arpNotes") == 1:
        r.info(where, "« guitarSynth.arpNotes » = 1 : l'app en prendra 2 (0 = le phrasé décide, sinon 2…12)")


def check_figure(r, where, gs):
    """« guitarSynth.arpFigure » : un arpège écrit note par note (fx-ids.md §14)."""
    f = gs.get("arpFigure")
    if f is None:
        return
    where += ".guitarSynth.arpFigure"
    if not isinstance(f, dict):
        r.err(where, "doit être un objet { beats, beatsPerBar, chord, notes } — IGNORÉ par l'app")
        return
    for k in f:
        if k not in ("beats", "beatsPerBar", "chord", "notes"):
            r.unknown(where, f"clé inconnue « {k} » — ignorée par l'app")
    chords = SUB["guitarSynth"]["chord"][1]
    beats, notes = f.get("beats"), f.get("notes")
    if not is_num(beats) or beats < 1:
        r.err(where, f"« beats » (longueur en temps) doit valoir 1 ou plus (pas {json.dumps(beats)}) — la figure sera IGNORÉE")
        return
    if beats > 128:
        r.warn(where, f"« beats » = {beats} : l'éditeur de l'app s'arrête à 32 mesures (128 temps)")
    if f.get("beatsPerBar") is not None and (not is_num(f["beatsPerBar"]) or not 1 <= f["beatsPerBar"] <= 16):
        r.warn(where, "« beatsPerBar » hors de 1…16 — l'app bornera")
    if f.get("chord") is not None and f["chord"] not in chords:
        r.err(where, f"« chord » = {json.dumps(f['chord'])} n'existe pas{suggest(str(f['chord']), chords)} — IGNORÉ par l'app")
    if not isinstance(notes, list) or not notes:
        r.warn(where, "pas de « notes » : l'arpège sera muet")
        return
    if len(notes) > 1536:
        r.err(where, f"{len(notes)} notes : l'app n'en garde que 1536")
    for i, n in enumerate(notes):
        at = f"{where}.notes[{i}]"
        if not isinstance(n, list) or len(n) < 3 or not all(is_num(x) for x in n[:4]):
            r.err(at, "une note = [début, durée, demi-tons, force], en nombres — cette note sera IGNORÉE")
            continue
        if not 0 <= n[0] <= beats * 480 - 30:
            r.err(at, f"début {n[0]} hors de la figure (0…{int(beats * 480 - 30)} tics, 480 par temps) — cette note sera IGNORÉE")
        elif n[0] + n[1] > beats * 480:
            r.warn(at, "dépasse la fin de la figure — l'app la coupera")
        if n[1] < 30:
            r.warn(at, f"durée {n[1]} : l'app en prendra 30 (un seizième de temps) ; une croche = 240")
        if not -60 <= n[2] <= 84:
            r.warn(at, f"{n[2]} demi-tons hors de −60…84 — l'app bornera")
        if len(n) > 3 and not 1 <= n[3] <= 127:
            r.warn(at, f"force {n[3]} hors de 1…127 — l'app bornera")
        for x in n[4:]:
            if x != "+" and x not in chords:
                r.err(at, f"accord {json.dumps(x)} inconnu{suggest(str(x), chords)} — la note jouera seule")
    if not gs.get("arpOn"):
        r.warn(where, "« guitarSynth.arpOn » n'est pas true : cet arpège ne jouera pas")
    if f.get("chord") and gs.get("chord", "single") != f["chord"]:
        r.info(where, f"écrit sur « {f['chord']} » mais « guitarSynth.chord » = « {gs.get('chord', 'single')} » : "
                      "mets le même, sinon l'app pliera l'arpège sur cet accord")


def check_level(r, where, p, good, amp):
    """« level » est absolu : on le compare à celui des sons d'usine de la même famille."""
    if "level" in p and "level" not in good:
        return   # mauvais type, déjà signalé
    level = good.get("level", 0)
    said = f"« level » = {level} dB" if "level" in p else "pas de « level » (donc 0 dB)"
    fam, _, kind = AMPS.get(amp, (None, None, None))
    if is_num(good.get("driveOverride")):
        kind = DRIVE_TYPES[int(good["driveOverride"])]
    if good.get("wdfPedal") and kind in ("clean", "boost", "overdrive"):
        kind = "distortion"
    lo, hi = LEVEL_ALERT
    hint = LEVEL_HINT.get(kind)
    if level < lo or level > hi or (hint is not None and abs(level - hint) > 14):
        guess = f" (point de départ grossier pour un son « {kind} » : {hint:+g})" if hint is not None else ""
        r.warn(where, f"{said} : sans doute trop {'FORT' if (hint is not None and level > hint) or level > hi else 'faible'}"
                      f"{guess}. « level » est ABSOLU : pars d'un son d'usine proche (« base », fx-presets §2)")


def check_adjust(r, where, d, spec):
    """« adjust » : des écarts ajoutés aux réglages du son de départ, nombres réglables seulement."""
    if not isinstance(d, dict):
        r.err(where, "« adjust » doit être un objet de nombres")
        return
    for k, v in d.items():
        if k not in spec:
            r.unknown(where, f"« adjust.{k} » : clé inconnue{suggest(k, spec)} — ignorée par l'app")
        elif spec[k][0] == "obj":
            check_adjust(r, where, v, SUB[spec[k][1]])
        elif spec[k][0] not in ("num", "int") or not is_num(v):
            r.err(where, f"« adjust.{k} » n'est pas un nombre réglable — IGNORÉ par l'app")


def check_params(r, where, p, effect_cat, based=False):
    if not isinstance(p, dict):
        r.err(where, "« params » doit être un objet JSON — l'effet (et tout le fichier) sera refusé")
        return
    good = {}
    for k, v in p.items():
        if k not in PARAMS:
            r.unknown(where, f"clé inconnue « {k} »{suggest(k, PARAMS)} — ignorée par l'app")
            continue
        spec = PARAMS[k]
        if spec[0] == "obj":
            if not isinstance(v, dict):
                r.err(where, f"« {k} » doit être un objet — IGNORÉ par l'app")
                continue
            good[k] = check_object(r, where, v, SUB[spec[1]], k + ".")
            if spec[1] == "setup" and not all(x in v for x in ("pickup", "coil", "tone")):
                r.err(where, "« setup » exige les TROIS clés pickup, coil et tone, sinon il est ignoré")
            if spec[1] == "guitarSynth":
                check_guitar_synth(r, where, good[k], effect_cat)
            continue
        if spec[0] == "objlist":
            if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
                r.err(where, f"« {k} » doit être un tableau d'objets — TOUS les modulateurs seront ignorés")
                continue
            mods = []
            for i, m in enumerate(v):
                mods.append(check_object(r, where, m, SUB["modifier"], f"{k}[{i}]."))
                if "source" in m and m["source"] not in MOD_SOURCES:
                    r.err(where, f"« {k}[{i}].source » = {json.dumps(m['source'])} inconnu "
                                 f"(remplacé par lfoSine) — valeurs : {', '.join(MOD_SOURCES)}")
                if "dest" in m and m["dest"] not in MOD_DESTS:
                    r.err(where, f"« {k}[{i}].dest » = {json.dumps(m['dest'])} inconnu "
                                 f"(remplacé par filtCutoff) — valeurs : {', '.join(MOD_DESTS)}")
                if is_num(m.get("low")) and is_num(m.get("high")) and m["low"] > m["high"]:
                    r.info(where, f"« {k}[{i}] » : low > high, le balayage est inversé (voulu ?)")
            good[k] = mods
            continue
        if k in PERFORMANCE:
            r.warn(where, f"« {k} » est un réglage de PERFORMANCE de l'auteur : effacé à l'import, inutile")
            continue
        if check_value(r, where, k, spec, v):
            good[k] = v

    g = good.get
    # — ampli / baffle —
    amp = g("ampID")
    if "ampID" in good and amp not in AMPS:
        r.err(where, f"ampli inconnu « {amp} »{suggest(amp, AMPS)} — l'app prendrait « fenderTwin » à la place")
        amp = None
    if "ampID" not in p and not based:
        r.info(where, "pas d'« ampID » : l'ampli par défaut est marshallPlexi (Brit Plexi, crunch)")
        amp = "marshallPlexi"
    for ck in ("cabID", "cabIDB"):
        c = g(ck)
        if isinstance(c, str) and c and c not in CABS:
            r.warn(where, f"baffle « {c} » ({ck}) inconnu des baffles d'usine{suggest(c, CABS)} — "
                          f"sans IR importée de cet id, l'app prend « modern412 »")
    if g("laneB"):
        lb = g("laneB")
        if isinstance(lb.get("ampID"), str) and lb["ampID"] and lb["ampID"] not in AMPS:
            r.err(where, f"laneB.ampID « {lb['ampID']} » inconnu{suggest(lb['ampID'], AMPS)}")
        if isinstance(lb.get("cabID"), str) and lb["cabID"] and lb["cabID"] not in CABS:
            r.warn(where, f"laneB.cabID « {lb['cabID']} » inconnu des baffles d'usine")
    if based:     # la suite juge un son ENTIER : ici, le reste vient du son de départ
        return

    fam = AMPS.get(amp, (None,))[0] if amp else None
    if effect_cat:
        if effect_cat in VOICE_CATS and fam not in (None, "voix"):
            r.warn(where, f"rubrique voix « {effect_cat} » mais ampli « {amp} » ({fam}) : "
                          f"pour la voix, prends un profil voice* (voiceNeutral, voiceClear…)")
        if fam == "voix" and effect_cat not in VOICE_CATS + ["user"]:
            r.warn(where, f"ampli voix « {amp} » rangé dans « {effect_cat} » : choisis une rubrique voix")
        if effect_cat == "bass" and fam not in (None, "basse"):
            r.info(where, f"rubrique « bass » avec un ampli {fam} : un ampli basse (ampegSVT…) sonne plus juste")
        if effect_cat == "bassFromGuitar" and not good.get("guitarSynth") \
                and not (g("capoOn") is True and is_num(g("capoFrets")) and g("capoFrets") <= -12):
            r.warn(where, "rubrique « bassFromGuitar » sans « capoOn »: true + « capoFrets »: -12 (ni bloc "
                          "« guitarSynth ») : la guitare ne descendra pas d'une octave")
        if effect_cat == "bassFromGuitar" and not good.get("guitarSynth") and fam not in (None, "basse"):
            r.info(where, f"rubrique « bassFromGuitar » avec un ampli {fam} : prends un ampli basse (ampegB15, ampegSVT…)")
        if effect_cat in ("midiSynth", "voiceSynth") and not good.get("guitarSynth"):
            r.warn(where, f"rubrique « {effect_cat} » sans bloc « guitarSynth » : aucun instrument ne jouera")
        if effect_cat in DRUM_CATS and fam not in (None, "batterie"):
            r.warn(where, f"rubrique batterie avec un ampli {fam} : prends une tranche drum* (drumNeutral…)")

    # — pièges du dosage des effets temporels —
    if any(k in p for k in ("delayMix", "delayFeedback", "reverbMix")):
        ms = p.get("mixSchema")
        if ms is None:
            r.err(where, "delayMix / delayFeedback / reverbMix posés SANS « mixSchema »: 2 — l'app les "
                         "relirait comme un vieux patch et les baisserait : ajoute \"mixSchema\": 2")
        elif ms != 2:
            r.warn(where, f"« mixSchema » = {ms} : seule la valeur 2 garde tes % tels quels")
    elif "mixSchema" not in p:
        r.info(where, "pas de « mixSchema » : sans effet ici, mais écris toujours \"mixSchema\": 2 (règle simple, sans risque)")
    if (is_int(p.get("delayDiv")) and p["delayDiv"] > 0 or is_int(p.get("modDiv")) and p["modDiv"] > 0) \
            and p.get("tempoSchema") != 1:
        r.err(where, "delayDiv / modDiv posés SANS « tempoSchema »: 1 — l'app les lirait dans l'ANCIENNE "
                     "numérotation (une croche pointée deviendrait autre chose) : ajoute \"tempoSchema\": 1")

    # — sens de la tonalité du drive —
    if is_num(g("driveTone")) and p.get("toneSchema") != 1:
        ov = g("driveOverride")
        kind = DRIVE_TYPES[ov] if is_num(ov) else AMPS.get(amp, (None, None, None))[2]
        if kind in ("distortion", "fuzz", "metal") and not g("wdfPedal"):
            if abs(g("driveTone") - 0.5) > 1e-9:
                r.err(where, f"driveTone posé SANS « toneSchema »: 1 sur une saturation {kind} — l'app le lirait À "
                             f"L'ENVERS ({g('driveTone')} deviendrait {round(1 - g('driveTone'), 3)}, sombre ↔ brillant) : "
                             f"ajoute \"toneSchema\": 1 (0 = sombre … 1 = brillant)")
        else:
            r.info(where, "pas de « toneSchema » : sans effet ici, mais écris toujours \"toneSchema\": 1 avec driveTone")

    # — effets réglés mais inaudibles / réglages piégeux —
    if is_num(g("reverbMix")) and g("reverbMix") > 0.5 and not g("rvbModeled") and g("reverbPreset", -1) < 0:
        r.warn(where, "reverbMix > 0 mais ni « rvbModeled »: true ni « reverbPreset » ≥ 0 : réverbe COUPÉE")
    if is_num(g("delayMix")) and g("delayMix") > 0.5 and "delayMs" not in p \
            and not (is_int(g("delayDiv")) and g("delayDiv") > 0):
        r.info(where, "delayMix posé sans « delayMs » (défaut 0) : delay coupé — c'est voulu ?")
    if g("modMode", 0) and is_num(g("modMix")) and g("modMix") <= 0.01:
        r.info(where, "modulation choisie mais « modMix » = 0 : inaudible")
    if g("noiseReductionOn") is True:
        r.warn(where, "« noiseReductionOn »: true — la réduction de bruit MANGE les traînes (delay, réverbe, "
                      "notes tenues) ; laisse false sauf raison précise")
    if is_int(g("lofiPreset")) and g("lofiPreset") >= 0:
        r.warn(where, "« lofiPreset » = Mac / iPad seulement : SANS EFFET sur PC (Windows) — préfère "
                      "electro.crushOn ou un passe-bande (loCutHz / hiCutHz)")
    check_level(r, where, p, good, amp)
    if g("limiterDb") and g("limiterDb") > 6:
        r.warn(where, f"« limiterDb » = {g('limiterDb')} : pousse fort dans le limiteur, le son s'écrase")
    rb = g("rvbType")
    if rb == 3 and g("rvbModeled"):
        r.info(where, "rvbType 3 = salle réelle (IR) : sans « roomIR », c'est la salle choisie dans l'app")
    if (is_num(g("rvbShimmer")) and g("rvbShimmer") > 0 or is_num(g("rvbGate")) and g("rvbGate") > 0) \
            and not (g("rvbModeled") and rb in (1, 2)):
        r.info(where, "rvbShimmer / rvbGate n'agissent que sur la réverbe MODÉLISÉE plaque (1) ou salle (2)")
    sw = g("rvbSwellMs")
    if is_num(sw) and sw > 0:
        if not (g("rvbModeled") and rb in (1, 2)):
            r.info(where, "rvbSwellMs (réverbe qui gonfle) n'agit que sur la réverbe MODÉLISÉE plaque (1) ou salle (2)")
        if sw < 100:
            r.info(where, f"« rvbSwellMs » = {sw} : l'app prendra 100 ms (0 = coupé, sinon 100…3000)")
    if (g("ahFadeMs", 250) != 250 or g("ahSens", 0.5) != 0.5) and not g("ahLevel"):
        r.info(where, "ahFadeMs / ahSens posés sans « ahLevel » > 0 : nappe tenue coupée")
    if (g("delayDual") or g("delayKind") == 3) and not g("dlyModeled"):
        r.info(where, "delayDual / delayKind 3 (inversé) n'agissent qu'avec « dlyModeled »: true")
    e = good.get("electro") or {}
    if e.get("pitchHarm") == 1 and not (e.get("pitchDeg") or e.get("pitchDeg2")):
        r.info(where, "harmoniseur diatonique (pitchHarm 1) sans degré (pitchDeg / pitchDeg2) : muet")
    if any(m.get("dest") == "pitchPedal" for m in (good.get("modifiers") or [])) and not e.get("pitchSemi"):
        r.warn(where, "un modulateur vise « pitchPedal » mais electro.pitchSemi = 0 : rien ne glissera")
    v = good.get("voice") or {}
    if v.get("vocOn") and fam not in (None, "voix"):
        r.info(where, "vocodeur sur un ampli non-voix : il marche, mais il est pensé pour le rack voix")
    if g("setup") and fam not in (None, "guitare", "basse"):
        r.info(where, "« setup » (réglage de guitare conseillé) n'a de sens que pour une guitare")


def check_document(r, doc, factory_ids):
    if isinstance(doc, list):
        r.warn("fichier", "ancien format (tableau de presets brut) : accepté, mais NE PAS en produire — "
                          "utilise l'enveloppe {\"format\": \"soundpilot.fx\", \"effects\": [...]}")
        for i, p in enumerate(doc):
            check_params(r, f"preset[{i}]", p, norm_category(p.get("category")) if isinstance(p, dict) else None)
        return
    if not isinstance(doc, dict):
        r.err("fichier", "le JSON doit être un objet")
        return
    if "presets" in doc and "format" not in doc:
        r.warn("fichier", "ancien format {version, presets} : accepté, mais NE PAS en produire")
        if "version" not in doc:
            r.err("fichier", "l'ancien format exige « version » — sans elle il est refusé")
        for i, p in enumerate(doc.get("presets") or []):
            check_params(r, f"presets[{i}]", p, None)
        return
    fmt = doc.get("format")
    if fmt not in ("soundpilot.fx", "soundcheck.fx"):
        r.err("fichier", f"« format » doit valoir \"soundpilot.fx\" (trouvé {json.dumps(fmt)}) — fichier REFUSÉ")
        return
    if fmt == "soundcheck.fx":
        r.warn("fichier", "ancien marqueur \"soundcheck.fx\" : encore lu, mais écris \"soundpilot.fx\"")
    for k in doc:
        if k not in DOC_KEYS:
            r.unknown("fichier", f"clé d'en-tête inconnue « {k} »{suggest(k, DOC_KEYS)} — ignorée")
    for k in ("generator", "author", "pack", "defaultCategory", "createdAt"):
        if k in doc and doc[k] is not None and not isinstance(doc[k], str):
            r.warn("fichier", f"« {k} » devrait être un texte — ignoré")
    if "formatVersion" in doc and not is_int(doc["formatVersion"]):
        r.warn("fichier", "« formatVersion » devrait être l'entier 1")
    dcat = doc.get("defaultCategory")
    fallback = "user"
    if isinstance(dcat, str):
        nc = norm_category(dcat)
        if nc is None:
            r.warn("fichier", f"« defaultCategory » = « {dcat} » inconnue{suggest(dcat, CATEGORIES)} → « user »")
        else:
            fallback = nc
    effects = doc.get("effects")
    if not isinstance(effects, list):
        r.err("fichier", "« effects » (tableau) manquant — fichier REFUSÉ")
        return
    if not effects:
        r.err("fichier", "« effects » est vide — l'app refuse un fichier sans effet")
        return
    seen = set()
    for i, e in enumerate(effects):
        where = f"effects[{i}]"
        if not isinstance(e, dict):
            r.err(where, "un effet doit être un objet — TOUT le fichier sera refusé")
            continue
        if isinstance(e.get("name"), str) and e["name"].strip():
            where = f"effects[{i}] « {e['name'].strip()} »"
        for k in e:
            if k not in EFFECT_KEYS:
                r.unknown(where, f"clé inconnue « {k} »{suggest(k, EFFECT_KEYS)} au niveau de l'effet "
                              f"(les réglages vont DANS « params »)" + (" — c'est un réglage !" if k in PARAMS else ""))
        for k in EFFECT_STR:
            if k in e and e[k] is not None and not isinstance(e[k], str):
                r.err(where, f"« {k} » doit être un texte — avec un autre type, TOUT le fichier est refusé")
        if "tags" in e and e["tags"] is not None and not (isinstance(e["tags"], list) and all(isinstance(t, str) for t in e["tags"])):
            r.err(where, "« tags » doit être un tableau de textes — sinon TOUT le fichier est refusé")
        eid = e.get("id") if isinstance(e.get("id"), str) else None
        if not (eid and eid.strip()) and isinstance(e.get("params"), dict) and isinstance(e["params"].get("id"), str):
            eid = e["params"]["id"]   # l'app retombe sur params.id
        if not eid or not eid.strip():
            r.warn(where, "pas d'« id » : l'effet sera toujours « nouveau » (republier = doublon). "
                          "Donne un id stable et préfixé (monsite.crunch-jtm)")
        else:
            eid = eid.strip()
            if eid in seen:
                r.info(where, f"id « {eid} » déjà vu dans ce fichier : le second MET À JOUR le premier")
            seen.add(eid)
            if eid in factory_ids:
                r.info(where, f"id « {eid} » = un SON D'USINE : l'import le remplacera (surcharge) — "
                              f"choisis un id préfixé pour créer un son neuf")
            elif "." not in eid and ":" not in eid:
                r.info(where, f"id « {eid} » sans préfixe : préfère « auteur.nom-du-son » (évite les collisions)")
        if isinstance(e.get("replaces"), str) and e["replaces"] in factory_ids:
            r.info(where, f"« replaces » vise le son d'usine « {e['replaces']} » : il sera remplacé")
        cat = None
        if "category" in e and isinstance(e["category"], str):
            cat = norm_category(e["category"])
            if e["category"].strip().lower() == "favorites":
                r.warn(where, "« favorites » n'est pas une rubrique (c'est la vue des étoiles) → " + fallback)
            elif cat is None:
                r.warn(where, f"rubrique « {e['category']} » inconnue{suggest(e['category'], CATEGORIES)} → « {fallback} »")
            elif e["category"].strip().lower() in ("ambiance", "ambience"):
                r.warn(where, f"« {e['category']} » range le son dans « drumRoom » (micros d'ambiance de batterie) : "
                              f"pour une nappe de guitare, écris « ambient »")
        cat = cat or fallback
        if isinstance(e.get("scope"), str) and e["scope"] not in ("guitar", "voice", "synth", "drums"):
            r.info(where, f"« scope » = {json.dumps(e['scope'])} : accepté (texte libre, ignoré par l'app) ; "
                          f"usage : guitar (guitare ET basse), voice, synth, drums")
        base = e["base"].strip() if isinstance(e.get("base"), str) else None
        if base and base not in factory_ids:
            r.warn(where, f"« base » : « {base} » n'est pas un son d'usine{suggest(base, factory_ids)}. Si ce n'est pas un son de "
                          f"l'utilisateur, l'effet ne sera PAS importé")
        if e.get("adjust") is not None:
            if base:
                check_adjust(r, where, e["adjust"], PARAMS)
            else:
                r.err(where, "« adjust » ne sert qu'avec « base » — ignoré par l'app")
        if "params" not in e or e["params"] is None:
            if not base:
                r.warn(where, "pas de « params » : son par défaut (ampli Plexi neutre), rarement voulu")
            continue
        check_params(r, where, e["params"], cat, based=bool(base))


def check_bytes(label, data, factory_ids, reports):
    if len(data) > 32 * 1024 * 1024:
        r = Report(label)
        r.err("fichier", "plus de 32 Mo : refusé")
        reports.append(r)
        return
    if data[:4] == b"PK\x03\x04":
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
        except zipfile.BadZipFile:
            r = Report(label)
            r.err("fichier", "ZIP illisible")
            reports.append(r)
            return
        names = []
        for n in z.namelist():
            base = n.rsplit("/", 1)[-1]
            if n.startswith("__MACOSX/") or not base or base.startswith("."):
                continue
            if base.lower().rsplit(".", 1)[-1] in ("fx", "json", "scfx") and "." in base:
                names.append(n)
        if not names:
            r = Report(label)
            r.err("fichier", "pack sans aucun .fx / .json / .scfx exploitable — refusé")
            reports.append(r)
            return
        for n in sorted(names, key=str.lower):
            check_bytes(f"{label} › {n}", z.read(n), factory_ids, reports)
        return
    r = Report(label)
    reports.append(r)
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        r.err("fichier", "pas du texte UTF-8")
        return
    twice = []

    def pairs(items):
        seen = set()
        for k, _ in items:
            if k in seen and k not in twice:
                twice.append(k)
            seen.add(k)
        return dict(items)

    try:
        doc = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as ex:
        r.err("fichier", f"JSON invalide ligne {ex.lineno} colonne {ex.colno} : {ex.msg} "
                         f"(pas de virgule finale, pas de commentaires, guillemets droits \")")
        return
    for k in twice:
        r.warn("fichier", f"clé « {k} » écrite DEUX FOIS dans le même objet : une seule valeur comptera, garde la bonne")
    check_document(r, doc, factory_ids)


def plain(text):
    """Minuscules sans accents, pour chercher."""
    return "".join(c for c in unicodedata.normalize("NFD", str(text).lower()) if not unicodedata.combining(c))


def read_bank():
    """Les sons d'usine (catalog.json), à côté de ce script, ou None en le disant."""
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "catalog.json"), encoding="utf-8") as f:
            return json.load(f)["presets"]
    except (OSError, ValueError, KeyError):
        print("catalog.json absent ou illisible : il doit être dans le même dossier que validate_fx.py")
        return None


def list_sounds(words):
    bank = read_bank()
    if bank is None:
        return 1
    if not words:
        for c in CATEGORIES:
            n = sum(p["cat"] == c for p in bank)
            if n:
                print(f"{c}  ({n} sons)")
        print("\nEnsuite : --list metal, --list gary moore, --list voix chaude")
        return 0
    wanted = plain(" ".join(words)).split()
    category = norm_category(" ".join(words))
    found = [p for p in bank if all(w in plain(f"{p['id']} {p['name']} {p['sub']} {p['cat']}") for w in wanted)]
    found += [p for p in bank if p["cat"] == category and p not in found]
    for p in found[:80]:
        print(f"{p['id']}  —  {p['name']}  [{p['cat']}]  {p['sub']}")
    if len(found) > 80:
        print(f"… {len(found) - 80} autres : ajoute un mot")
    if not found:
        print("aucun son : essaie un seul mot (artiste, effet, style), ou --list sans mot pour les rubriques")
    return 0 if found else 1


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(argv) >= 2 else 1
    if argv[1] == "--list":
        return list_sounds(argv[2:])
    factory_ids = FACTORY_IDS
    reports = []
    global ALLOW_UNKNOWN
    paths = [a for a in argv[1:] if a != "--allow-unknown"]
    ALLOW_UNKNOWN = len(paths) != len(argv) - 1
    for path in paths:
        try:
            with open(path, "rb") as f:
                data = f.read()
        except OSError as ex:
            r = Report(path)
            r.err("fichier", f"illisible ({ex.strerror})")
            reports.append(r)
            continue
        check_bytes(path, data, factory_ids, reports)
    total_err = 0
    if not reports:
        print(__doc__.strip())
        return 1
    for r in reports:
        verdict = "REFUSÉ / FAUX" if r.errors else ("OK avec alertes" if r.warnings else "OK")
        print(f"{r.label} : {verdict} ({r.errors} erreur(s), {r.warnings} alerte(s), {r.infos} info(s))")
        for line in r.lines:
            print(line)
        total_err += r.errors
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
