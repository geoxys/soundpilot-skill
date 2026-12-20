# Presets `.fx` — identifiants et plages

Référence à consulter **pendant** l'écriture d'un `.fx` (le format, les pièges et les points de départ sont dans
[fx-presets.md](fx-presets.md)). Une valeur absente de ces tableaux n'existe pas : ne l'invente pas.

**Lis par section, pas en entier** : §1–2 pour la rubrique et l'ampli, puis seulement les sections des effets voulus
(voix : §11 ; guitare saturée : §4), et §16 pour trouver un son de départ.

**Sommaire** — §1 Rubriques et racks · §2 Amplis (`ampID`) · §3 Baffles (`cabID`) · §4 Saturation (types,
pédales) · §5 Compresseur · §6 Modulation · §7 Delay · §8 Réverbe · §9 EQ, gate, sortie,
`setup` · §10 Électro / instrument · §11 Voix · §12 Divisions de tempo · §13 Modulateurs · §14 Guitare → instrument ·
§15 Routage · §16 Sons d'usine par style. Les **repères de dosage** (« chorus léger », « slapback »…) sont dans fx-presets.md.

## 1. Rubriques (`category`) et rack où le son apparaît

| Rack | Rubriques |
|---|---|
| **Guitare** (guitare et basse) | `clean` · `cleanRock` · `jazzRock` (jazz / blues / fusion) · `funkSoul` (funk, soul, disco, reggae) · `classicRock` · `metal` · `grunge` (alternatif) · `popPunk` · `lead` (solo) · `ambient` (« Ambiances & Spéciaux » : nappes, swells, effets spéciaux) · `bass` · `bassFromGuitar` (« Basse depuis guitare ») · `electro` · `midiSynth` (« Guitare → instrument » : la note est reconnue et rejouée, bloc `guitarSynth`) · `polySynth` (« Synthé poly (son direct) » : le son de guitare transformé, accords compris) |
| **Voix** | `voice` (chant / parole) · `voiceEQ` · `voiceEnhancer` (sublimer : doubleur, air, espace) · `voiceVocoder` · `voiceSynth` (« Voix → instrument ») · `voiceHarmonizer` · `voiceFun` · `voiceLofi` |
| **Synthé** (clavier en ligne) | `electro` (aussi visible dans le rack guitare) |
| **Batterie** (un micro par élément) | `drumKick` · `drumSnare` · `drumHiHat` · `drumToms` · `drumOverheads` · `drumRide` · `drumCrash` · `drumRoom` · `drumPad` · `drumPercussion` · `drumKit` |
| Tous | `user` (« Mes effets ») — rangé dans le rack de la **famille de l'ampli** (`ampID` voix → rack voix, etc.) |

Règle : **instrument d'abord** — une basse est toujours `bass`, quel que soit le style ; les rubriques de style (`funkSoul`, `metal`…) sont celles des guitares. `bassFromGuitar` = une **guitare** qui joue la basse : ampli basse + `"capoOn": true, "capoFrets": -12` (ou un bloc `guitarSynth`) ; le capodastre du musicien revient au son suivant. Alias acceptés (casse et tirets libres) : `rock`→`classicRock`, `blues`/`jazz`→`jazzRock`,
`funk`/`soul`/`disco`/`reggae`/`dub`→`funkSoul`, `punk`→`popPunk`, `solo`/`shred`→`lead`, `special`/`speciaux`→`ambient`, `g2b`→`bassFromGuitar`, `synth`→`electro`,
`midi`→`midiSynth`, `poly`→`polySynth`, `voix`/`vocal`/`chant`→`voice`, `vocoder`→`voiceVocoder`,
`harmonizer`→`voiceHarmonizer`, `lofi`→`voiceLofi`, `kick`/`snare`/`hihat`/`toms`/`kit`→rubriques batterie.
⚠️ `ambiance` ne mène **pas** à `ambient` mais à `drumRoom` (micros d'ambiance de batterie). `favorites` **n'est pas** une
rubrique.

**Cohérence ampli ↔ rubrique** : un son de voix utilise un ampli `voice*` ; une basse un ampli basse ; la
batterie une tranche `drum*` ; un clavier `synthKeys` / `directFRFR` / `djFRFR`.

---

## 2. Amplis (`ampID`)

Le type de saturation d'usine est celui qu'impose l'ampli si `driveOverride` est absent.
⚠️ Un `ampID` inconnu fait retomber l'app sur **`fenderTwin`** (US Clean '65).

| `ampID` | Nom affiché | Famille | Saturation d'usine | Caractère |
|---|---|---|---|---|
| `fenderTwin` | US Clean '65 | guitare | clean | clair, brillant |
| `fenderDeluxe` | US Blackface Vibrato | guitare | overdrive | limite de crunch, chaud |
| `fenderBassmanG` | Tweed '59 | guitare | overdrive | crunch chaud (tweed) |
| `voxAC30` | Brit Class-A 30 | guitare | overdrive | crunch carillonnant |
| `hiwattDR103` | Brit Custom 100 | guitare | clean | clair, punchy, énorme marge |
| `rolandJC120` | Jazz Clean 120 | guitare | clean | clair très brillant, transistor |
| `marshallJTM45` | Brit Crunch 45 | guitare | overdrive | crunch, médiums en avant (JTM45) |
| `marshallPlexi` | Brit Plexi 100 | guitare | overdrive | crunch rock, médiums — **défaut si `ampID` absent** |
| `orangeRV` | Citrus Verb 50 | guitare | distortion | drive sombre, gras (Rockerverb) |
| `dumbleODS` | D-Style Overdrive | guitare | overdrive | drive fusion, médiums |
| `marshallJCM800` | Brit 800 | guitare | distortion | hard rock / punk (JCM800) |
| `marshallJCM900` | Brit 900 | guitare | distortion | drive brillant (JCM900) |
| `friedmanBE100` | Hot-Rod Brit 100 | guitare | distortion | fort gain moderne (BE-100) |
| `soldanoSLO` | Solo Lead 100 | guitare | distortion | lead (SLO-100) |
| `mesaMarkIV` | Cali Lead IV | guitare | distortion | lead / thrash, punchy (Mark IV / IIC+) |
| `mesaDualRecto` | Cali Recto Dual | guitare | metal | metal creusé |
| `mesaTripleRecto` | Cali Recto Triple | guitare | metal | metal creusé, + gain |
| `peavey5150` | Panama Lead 120 | guitare | metal | metal punchy |
| `bognerUber` | German Über 120 | guitare | metal | metal profond (Überschall) |
| `diezelVH4` | German Metal IV | guitare | metal | metal moderne (VH4) |
| `ampegSVT` | Classic Tube 300 | basse | overdrive | basse rock, grain |
| `ampegB15` | Flip-Top '64 | basse | clean | basse vintage ronde (soul 60s) |
| `fenderBassmanB` | US Tweed Bass | basse | clean | basse chaude |
| `gk800rb` | Cali Solid 800 | basse | overdrive | basse brillante, slap (800RB) |
| `markbass` | Little Italy 500 | basse | clean | basse moderne neutre |
| `mesaBass400` | Cali Bass 400 | basse | overdrive | basse grain punchy |
| `aguilarDB751` | NYC Hybrid 750 | basse | overdrive | basse chaude à grain |
| `traceElliot` | Brit Green Bass | basse | clean | basse brillante, médiums |
| `orangeAD200` | Citrus Bass 200 | basse | overdrive | basse grasse, profonde |
| `darkglass` | Nordic Drive 900 | basse | distortion | basse saturée moderne |
| `directFRFR` | Direct / FRFR | synthé | clean | pleine bande neutre, sans baffle |
| `synthKeys` | Synthé / Clavier | synthé | clean | clavier, légèrement chaud |
| `djFRFR` | DJ / Sono (full-range) | synthé | clean | sono, grave appuyé |
| `voiceNeutral` | Voix — Neutre | voix | clean | profil plat |
| `voiceClear` | Voix — Clarté | voix | clean | présence 3 kHz |
| `voiceWarm` | Voix — Chaude | voix | clean | grave, doux |
| `voiceRadio` | Voix — Radio / Broadcast | voix | clean | parole, médium 2,5 kHz |
| `voiceBright` | Voix — Brillante / Air | voix | clean | aigu aéré |
| `drumNeutral` | Tranche — Neutre | batterie | clean | tranche de console plate |
| `drumPunch` | Tranche — Punch (console anglaise) | batterie | clean | attaque, batterie rock |
| `drumWarm` | Tranche — Chaude (transfo vintage) | batterie | boost | rond, coloré |
| `drumAir` | Tranche — Air (overheads) | batterie | clean | cymbales, aigu ouvert |
| `drumTape` | Tranche — Bande (saturation douce) | batterie | overdrive | colle, crêtes arrondies |

## 3. Baffles (`cabID`, `cabIDB` = 2ᵉ micro)

`""` (vide, défaut) = **baffle automatique** choisi d'après l'ampli — c'est souvent le mieux.

| `cabID` | Baffle |
|---|---|
| `modern412` | Modern 4×12 (serré) — metal, high gain |
| `vintage412` | Vintage 4×12 (25 W) — classic rock |
| `american212` | American 2×12 dos ouvert — clean US |
| `british112` | British 1×12 (alnico) — Class-A, brillant |
| `tweed112` | Tweed 1×12 combo — blues, tweed |
| `jazz212` | Clean 2×12 (transistor) — clean transistor, funk |
| `bass810` | Bass 8×10 (rock) |
| `bass115` | Bass 1×15 vintage |
| `flat` | Plein-bande (FRFR / DI) — synthé, voix, acoustique |

Deux micros : `cabIDB` + `cabBlend` (0 = A seul … 1 = B seul) + `cabWidth` (0 mono … 1 = A à gauche, B à droite).
Une **IR importée** par l'utilisateur a un id qui lui est propre : ne l'invente pas.

## 4. Saturation

| Champ | Valeurs |
|---|---|
| `driveOverride` | `0` clean · `1` boost · `2` overdrive · `3` distortion · `4` fuzz · `5` metal — absent/`null` = celui de l'ampli |
| `driveVoice` (voicing de pédale) | `0` auto · `1` Green Screamer · `4` Transparent Gold · `7` Brit Blues OD · `8` Transparent II · `9` Super OD · `10` Vintage OD '77 · `11` Natural OD · `3` Rodent · `14` Rodent Turbo · `12` Dist Plus '78 · `13` Brit Governor · `2` Big Fuzz · `19` Big Fuzz Triangle · `20` Big Fuzz '73 · `21` Big Fuzz Green '94 · `5` Smiley Fuzz · `15` Smiley Fuzz Ge · `16` Smiley Fuzz Si · `17` Brit Fuzz MkII · `18` Octave Fuzz · `22` Vintage Fuzz '62 · `6` Treble Booster · `23` Swedish Buzzsaw · `24` Brit Shredder · `25` Metal Machine |
| `wdfPedal` (pédale modélisée en circuit, remplace le saturateur) | `0` off · `1` Amber Distortion · `2` Green Screamer · `3` Rodent · `4` Big Fuzz |
| `boostType` (pédale de boost `boostDb`) | `0` neutre · `1` treble booster · `2` médiums (« Screamer à gain 0 ») · `3` gras |
| `driveTone` | 0 sombre … 1 brillant, avec **`"toneSchema": 1`** — sans elle, l'échelle est lue à l'envers en distortion / fuzz / metal (fx-presets §3) |
| `chainRoute` | `0` standard (wah/électro **après** l'ampli) · `1` électro (wah, octaveur) **avant** l'ampli · `2` électro + modulation avant — pour une wah devant un ampli saturé, mets `1` |

**Caractère** (`driveBias`, `driveTight`, `powerAmt`, `powerPresence`, `powerDepth`, 0…1) : garde celui du son de départ (`base`). En partant
de zéro, reste modéré (0,1 à 0,4) ; `driveTight` 0,5 à 0,9 pour un metal serré ; `powerAmt` autour de 0,5 pour un ampli vintage poussé.
**Clair sur un ampli overdrive** (`fenderDeluxe`, `voxAC30`…) : `"driveOverride": 0`.

## 5. Compresseur — `compType`

`0` OTA (squish, sustain guitare — **défaut**) · `1` FET (studio, rapide, mordant : funk, basse, batterie) ·
`2` VCA (propre) · `3` Bus studio (doux, colle) · `4` Opto (studio, doux : voix, clean). Dose : `comp` 0…1.
**Voix : écris `"compType": 4`**, comme presque toutes les voix d'usine : l'OTA par défaut remonte les souffles et la repisse.

## 6. Modulation — `modMode`

`0` aucune · `1` chorus · `2` flanger · `3` phaser · `4` trémolo · `5` vibe · `6` cabine rotative (rotary) ·
`7` vibrato · `8` ensemble · `9` trémolo harmonique (brownface) · `10` slicer (trémolo carré).
Réglages : `modRate` Hz (0,1…20), `modDepth` 0…1, `modMix` 0…1, `modFeedback` 0…0,95 (flanger/phaser).
Forme du trémolo : `instr.modShape` `0` sinus · `1` triangle · `2` carré · `3` dent de scie · `4` rampe.

## 7. Delay

| Champ | Valeurs |
|---|---|
| `delayMs` | 0 = **coupé** ; 1…2000 ms (curseur jusqu'à 900) |
| `delayFeedback` | 0…95 % (répétitions) |
| `delayMix` | 0…100 % (niveau des répétitions) |
| `delayToneHz` | 800…12000 (coupe-haut des répétitions ; 4000–6000 = analogique) |
| `dlyModeled` | `true` = delay modélisé (conseillé : bande / BBD / digital / inversé) |
| `delayKind` | `0` bande · `1` BBD (analogique) · `2` digital propre · `3` inversé (≤ 1 s) — modélisé seulement |
| `delayWow` / `delaySat` | 0…1 (pleurage de bande / saturation) |
| `delayPing` | `true` = ping-pong stéréo |
| `delayDual` / `delayDualMix` | 2ᵉ ligne : `0` off · `1` ×0,75 · `2` ×1,5 · `3` ×⅔ · `4` ×0,5 / niveau 0…1 (modélisé) |
| `instr.dlyPattern` | motif multi-tap : `0` off · `1` croche + noire (The Edge) · `2` quadruple · `3` triolet · `4` galop · `5` montée |

## 8. Réverbe

Deux familles — choisis-en **une** :

- **Modélisée** (conseillée, identique Mac / PC) : `"rvbModeled": true`, `rvbType` `0` ressort · `1` plaque ·
  `2` salle (défaut) · `3` salle réelle (IR, `roomIR`) ; `rvbDecay` 0…1, `rvbTone` 0…1 (brillance), `rvbPredelayMs`
  0…120, `rvbShimmer` 0…1 (octave dans la queue, plaque/salle), `rvbGate` 0…1 (gate années 80, plaque/salle),
  `rvbSwellMs` (« Swell (derrière le jeu) » : `0` coupé, sinon 100…3000 ms — la réverbe gonfle après chaque attaque, le
  son direct reste net ; plaque/salle).
- **Preset natif** : `reverbPreset` `0` petite pièce · `1` pièce moyenne · `2` grande pièce · `3` salle moyenne ·
  `4` grande salle · `5` plaque · `6` chambre · `7` grande chambre · `8` cathédrale · `9`–`12` variantes de salles ;
  `-1` = coupée (défaut). Sur PC il est converti en réverbe modélisée équivalente.

Dans les deux cas le dosage est **`reverbMix`** (0…100 %) — sans `rvbModeled: true` ni `reverbPreset` ≥ 0,
la réverbe est coupée quoi que dise `reverbMix`. Dosages usuels : 3–8 % discret, 9–15 % présent, 25–45 % nappe.

**« Nappe tenue (suit les accords) »** (*Held pad*, sous les réglages de la réverbe) : `ahLevel` 0…1 (0 = coupée, usuel 0,45),
`ahFadeMs` 60…1500 (« Fondu entre accords », défaut 250), `ahSens` 0…1 (« Sensibilité aux accords », défaut 0,5). Chaque
accord est tenu derrière le jeu, puis fond dans le suivant.

## 9. EQ, gate, sortie

| Champ | Plage | Rôle |
|---|---|---|
| `ampBass` / `ampMid` / `ampTreble` / `ampPresence` | ±12 dB (usuel ±3) | Potards de la tête, **par-dessus** son voicing (0 = d'usine) |
| `ampGainDb` | 0…18 dB | Gain de préampli additionnel |
| `ampCab` | ±12 | Brillance du baffle |
| `eqMidBoost` | bool | Petite bosse de médium |
| `eqOn` + `eqLowDb` / `eqMidHz` / `eqMidDb` / `eqMidQ` / `eqHighDb` | ±12 dB, 200…5000 Hz, Q 0,3…5 | EQ paramétrique après le baffle |
| `geqOn` + `geqBands` | 10 gains ±12 dB (31, 62, 125, 250, 500, 1k, 2k, 4k, 8k, 16k Hz) | EQ graphique de sortie (tableau de **10** nombres) |
| `loCutHz` / `hiCutHz` | 20…400 / 2000…20000 | Coupe-bas / coupe-haut de sortie (actifs avec `geqOn`) |
| `gateOn` + `gateThreshDb` / `gateRange` / `gateRelMs` | −70…0 dB, 0…1, 1…300 ms | Noise gate (metal : −44…−38, 14–45 ms) |
| `boostDb` | 0…18 | Pédale de boost devant l'ampli |
| `cleanBoostDb` | 0…24 | Gain propre en tête |
| `comp` | 0…1 | Compresseur |
| `preOutDb` | −24…0 | Marge avant le limiteur de sortie (metal très chaud : −4) |
| `limiterDb` | 0…18 | Pousse dans le limiteur (laisser 0) |
| `level` | dB, absolu | Niveau de sortie, absolu — voir « Niveau » dans fx-presets.md |
| `sagScale` | 0…2 | Affaissement de l'étage de puissance (metal serré : 0,5) |
| `tubeModel` | bool | Triodes modélisées (plus organique, plus coûteux) |
| `circuitTone` | bool | Correcteur passif en circuit au lieu de l'EQ |
| `setup` | `{ "pickup": 0…4, "coil": 0…3, "tone": 0…10 }` | Réglage de guitare **conseillé**, affiché dans l'info-bulle du son (aucun effet sur le son). `pickup` : `0` micro manche · `1` **position intermédiaire** · `2` micro chevalet · `3` manche + chevalet · `4` tous les micros. Il n'y a qu'**une** valeur « intermédiaire » : les positions 2 (manche+milieu) et 4 (milieu+chevalet) d'une guitare type S s'écrivent toutes deux `1` — précise laquelle dans `notes`. `coil` : `0` humbucker · `1` splitté · `2` simple · `3` P90. `tone` : potard 0…10. **Les trois clés sont obligatoires**, sinon `setup` est ignoré. **Basse : omets `setup`** (aucune basse d'usine n'en a ; le texte parle de « réglage de guitare ») — mets le conseil dans `notes` (« Precision, tonalité à 6 »). |
| `lofiPreset` / `lofiMix` | −1…21 / % | Textures lo-fi **Mac / iPad seulement : sans effet sur PC** — préfère `electro.crushOn` |
| `capoOn` / `capoFrets` | bool / −12…+12 | Capodastre virtuel propre au son (transpose toute la chaîne ; l'artefact s'entend au-delà de 5 cases) |

## 10. Étage électro (`electro` : objet) et instrument (`instr` : objet)

`electro` (tous racks sauf voix — mais utilisable sur la voix) :

| Champ | Valeurs |
|---|---|
| `filtOn` + `filtMode` | `0` passe-bas balayé · `1` **wah** · `2` voyelles (talk box) |
| `wahType` | `0` Classique · `1` Brit · `2` basse · `3` wah « cockée » (fixe) · `4` auto-wah (enveloppe) · `5` funk résonnante |
| `filtCutoff` / `filtReso` | 80…7000 Hz / 0…1 |
| `filtLFORate` / `filtLFODepth` / `filtLFODiv` | balayage auto 0…20 Hz / 0…1 / division de tempo |
| `filtEnvAmt` | 0…1 — l'attaque ouvre le filtre (auto-wah, filtre à enveloppe) |
| `octOn` / `octMix` | octave grave (octaveur) |
| `ringOn` / `ringMode` / `ringFreq` / `ringMix` | ring mod (`0`) ou shifter (`1`), 20…1200 Hz |
| `crushOn` / `crushBits` / `crushDown` | bitcrush 1…16 bits / réduction 1…50 |
| **Harmoniseur** `pitchHarm` | `0` chromatique : `pitchSemi` / `pitchSemi2` (−24…+24 demi-tons, 0 = voix coupée), `pitchFine` / `pitchFine2` (cents ±100), `pitchMix` / `pitchMix2` · `1` diatonique : `pitchKey` (0 do … 11 si, **12 = tonalité auto**), `pitchScale` (`0` majeur · `1` mineur · `2` mineur harmonique · `3` dorien · `4` mixolydien), `pitchDeg` / `pitchDeg2` (`±2` tierce · `±3` quarte · `±4` quinte · `±5` sixte · `±7` octave, `0` off) |
| `freezeOn` / `freezeLevel` | sustain infini « gelé au rappel » |

`instr` (guitare / basse) : `swellOn` + `swellAttackMs` 50…1500 (volume swell) · `trsOn` + `trsAttack` /
`trsSustain` −1…+1 (transient shaper) · `fbkOn` + `fbkHarm` (`0` fondamentale · `1` octave · `2` quinte+octave ·
`3` deux octaves) + `fbkLevel` + `fbkOnsetMs` (sustainer / larsen contrôlé) · `acsOn` + `acsBody` (`0` folk ·
`1` nylon · `2` jumbo · `3` résonateur) + `acsAmt` + `acsTone` (simulateur acoustique) · `filtSeq` (`0` off ·
`1` montée · `2` descente · `3` triangle · `4` aléatoire · `5` funk) + `filtSeqSteps` 2…16 + `filtSeqRateHz` /
`filtSeqDiv` (filtre séquencé, sur le filtre / la wah) · `tapeStopOn` + `tapeStopMode` + `tapeStopMs` ·
`dlyPattern` + `dlyPatternMix` · **basse** : `xoverHz` 60…400 + `xoverLowDb` (grave propre sous la
saturation), `bsyOn` + `bsyWave` (`0` carré · `1` scie · `2` pulse · `3` sinus) + `bsyOct` −1…+1 + `bsyCutoff` +
`bsyReso` + `bsyEnv` + `bsyDecayMs` + `bsyMix` (synthé basse), `diType` (`0` off · `1` classique · `2` lampe ·
`3` moderne · `4` préampli NYC) + `diDrive` + `diBlend` + `diPresence`, `octMode` (`0` analogique · `1` propre) +
`octUpMix`, `frlOn` + `frlAmt` (fretless).

## 11. Étage voix (`voice` : objet)

| Champ | Valeurs |
|---|---|
| `lowCutOn` / `lowCutHz` | coupe-bas, curseur 40…300 Hz (défaut 90 ; parole 100, retour de scène 150, téléphone 300) |
| `deEssOn` / `deEssFreq` / `deEssAmt` | de-esser 3000…10000 Hz / 0…1 |
| `plosOn` / `plosAmt` | anti-plosives (« p », « b ») |
| `breathOn` / `breathAmt` | atténue les respirations |
| `riderOn` / `riderTargetDb` / `riderRangeDb` / `riderSpeed` | niveleur −30…−6 dB / 3…18 dB / 0…1 |
| `excOn` / `excFreqHz` / `excAmt` | exciter (air) 1500…8000 Hz |
| `mbOn` / `mbAmt` / `mbUp` / `mbSpeed` | compresseur multibande (OTT) |
| `pitchOn` / `pitchCents` | décalage de hauteur ±1200 cents |
| `voFormant` | formants ±12 demi-tons (+ = petite voix, − = géant) |
| `tuneOn` / `tuneSpeed` / `tuneAmt` / `tuneKey` / `tuneScale` | correction de justesse : vitesse 0 discret … 1 robot (Cher, T-Pain) ; `tuneKey` 0…11, **12 = auto** ; `tuneScale` `0` chromatique · `1` majeur · `2` mineur nat. · `3` mineur harm. · `4` dorien · `5` mixolydien · `6` penta maj · `7` penta min · `8` blues |
| `dblOn` / `dblVoices` 1…4 / `dblSpread` 5…40 ms / `dblDetune` / `dblMix` / `dblWidth` | doubleur |
| `choirOn` / `choirDeg1..3` (degrés comme l'harmoniseur) / `choirMix` / `choirWidth` / `choirHuman` | chœur harmonisé (tonalité = `tuneKey`) |
| **Vocodeur** `vocOn` | `vocCarrier` `0` suit la voix · `1` note fixe (`vocNote` MIDI 24…96) · `2` clavier MIDI ; `vocChord` `0` unisson · `1` quinte · `2` majeur · `3` mineur · `4` octaves · `5` sus4 · `6` maj7 · `7` min7 · `8` quinte+octave · `9` large ; `vocWave` `0` scie · `1` carré · `2` pulse · `3` cordes · `4` orgue · `5` basse · `6` souffle · `7` cuivres · `8` flûte · `9` chœur aah · `10` cloches · `11` piano élec. · `12` violoncelle · `13` accordéon · `14` PWM · `15` wobble · `16` orgue d'église · `17` tuba · `18` vibraphone · `19` thérémine · `20` kazoo · `21` chœur ooh ; `vocMix`, `vocNoise` (consonnes), `vocTone` (définition) |
| `stutOn` (+ `stutSliceMs`, `stutCycleMs`, `stutCount`, `stutMix`, `stutDecay`) | bégaiement |
| `rvbReverse` / `revChunkMs` | réverbe inversée |
| `dlyDuck` 0…1 | écho qui s'efface pendant qu'on chante |
| `cloudOn` (+ grain, densité, spread, mix, span) | nuage granulaire |
| `wideOn` / `wideMode` (`0` auto-pan · `1` Haas · `2` élargisseur) / `wideAmt` / `wideRateHz` | place stéréo |
| `afbOn` / `afbSens` / `afbDepth` / `afbDuck` | anti-larsen propre au son : sensibilité 0 prudente … 1 réactive (défaut 0,5) ; profondeur des filtres 0 = −9 dB … 1 = −30 dB (0,6) ; baisse du micro si ça siffle encore 0 = jamais … 1 = −24 dB (0,6) |

**Faut-il écrire l'anti-larsen ?** En général **non** : celui de la barre Entrée / Sortie est allumé d'origine pour tous les
sons de voix, et **ses réglages priment** sur ceux du son. Les champs `afb…` ne servent que si l'utilisateur l'a coupé. Écris-les
pour un son à risque (mégaphone, voix grave poussée : 0,55 / 0,6 / 0,5) ou un retour de scène (0,7 / 0,8 / 0,65) ; jamais pour des
oreillettes. Contre le larsen, un `.fx` aide surtout par moins de `comp`, un `lowCutHz` de 100–150 et peu de réverbe.

## 12. Divisions de tempo (`delayDiv`, `modDiv`, `rvbPreDiv`, `gateRelDiv`, `electro.filtLFODiv`, `instr.filtSeqDiv`, `modifiers[].rateDiv`)

`0` manuel (les ms / Hz écrits font foi) · `1` 1/32 de temps · `2` 1/16 · `3` 1/8 · `4` 1/4 (double croche) ·
`5` 1/2 (croche) · `6` **3:4 (croche pointée)** · `7` 1 temps (noire) · `8` 2 temps · `9` 4 temps · `10` 8 · `11` 16.
La valeur en ms / Hz est **recalculée au chargement** et à chaque changement de tempo du rack (qui a
toujours un tempo : le dernier réglé, 120 BPM au départ) ; elle ne sert donc qu'à la lecture. Écris-la à
120 BPM (croche pointée = 375 ms) et **`"tempoSchema": 1`** (fx-presets §3). Régler le tempo : ligne
« Calée selon le BPM » des Réglages détaillés (« Tap », ± BPM), action de pad « Tap tempo », bouton TAP du rig PC.

## 13. Modulateurs (`modifiers` : tableau d'objets)

Un LFO / séquenceur / suiveur d'enveloppe qui balaie un réglage continu. Joués par l'app Mac et le rig PC
(pas par les plugins DAW).

```json
"modifiers": [ { "source": "lfoSine", "dest": "filtCutoff", "rateHz": 1.0, "rateDiv": 0,
                 "low": 0.1, "high": 0.9, "startPhase": 0, "retrig": false, "cycles": 0 } ]
```

- `source` : `lfoSine` · `lfoTri` · `lfoSaw` · `lfoRamp` · `lfoSquare` · `lfoRandom` · `stepSeq` (+ `steps` : tableau de 0…1) · `envFollower` (le jeu).
- `dest` : `driveGain` · `driveMix` · `driveTone` · `filtCutoff` (exige `electro.filtOn`) · `filtReso` · `modRate` · `modDepth` · `modMix` · `dlyMix` · `dlyFb` · `rvbMix` · `cleanBoostDb` · `pitchMix` · `powerAmt` · `powerPresence` · `powerDepth` · `pitchPedal` (glissé de l'harmoniseur, exige `electro.pitchSemi` ≠ 0).
- `low` / `high` : fractions 0…1 de la plage de la cible. `retrig: true` = repart à chaque note ; `cycles` N = s'arrête après N cycles.
- ⚠️ Un seul élément mal formé (pas un objet) **efface tous** les modulateurs.

## 14. Guitare → instrument (`guitarSynth` : objet) — rubriques `midiSynth` / `voiceSynth`

La note jouée (ou chantée) est reconnue et rejouée par un vrai instrument. Ici les choix sont des **noms** (texte) :

| Champ | Valeurs |
|---|---|
| `on` | **`true`**, sinon l'instrument reste coupé |
| `voice` | `leadsaw` · `leadsquare` · `organ` · `church` · `pad` · `strings` · `synstrings` · `choir` · `piano` · `epiano` · `vibes` · `brass` · `trumpet` · `trombone` · `tuba` · `sax` · `tenorsax` · `flute` · `bass` · `pluck` · `drums` · `perc` |
| `chord` (une note = un accord) | `single` · `octave` · `power` · `major` · `minor` · `dom7` · `min7` · `maj7` · `sus4` · `sus2` · `add9` · `six` · `min6` · `dom9` · `min9` · `sus7` · `dim` · `dim7` · `halfDim` · `aug` |
| `solo` | `true` = l'instrument seul, guitare coupée |
| `volumeDb` / `autoLevels` | −24…+18 (usine : souvent 6 à 10) / `true` sur les sons d'usine guitare |
| `transpose` / `sustain` / `bend` | demi-tons / 0…1 / `true` suit les bends et glissés |
| `rhythm` | « Mode rythme (kits) » pour `drums` / `perc` : seulement les coups francs, même force |
| `modMode` `modRate` `modDepth` `modMix` · `delayOn` `delayMs` `delayFeedback` `delayMix` · `reverbType` (−1 coupée, 0…12 = `reverbPreset`) `reverbMix` | effets propres à l'instrument |
| `plugin` | `true` = instrument en plugin (Audio Unit sur Mac / iPad, VST3 sur PC). Il appartient au rack et **ne voyage pas** : sans lui, `voice` joue |

**Arpège et accompagnement** (`arpOn` : `true`) — une note lance un phrasé :
- `arpPhrasing` : `arpUp` · `arpUpDown` · `arp16` · `arpUpDown16` · `arpTriplet` · `arpCascade` · `arpWide` · `alberti` · `picking` ·
  `travis` · `fingerstyle` · `pedalTone` ; accompagnements `sustained` · `quarters` · `eighths` · `compBossa` · `skankReggae` ·
  `stabsFunk` · `houseStab` · `popBallad` · `chuckBerry` ; basses `bassRoot` · `bassRootFifth` · `bassWalking` · `bassFunk` ·
  `bassDisco` · `bassReggae` (le validateur les connaît tous) ;
- autres arpèges : `arpDown` (descend) · `arpDownUp` · `arpThirds` (une note sur deux) · `arpConverge` (des extrêmes au centre) ·
  `arpDiverge` · `arpThumb` (fondamentale répétée) · `arpTop` (aiguë répétée) · `arpOctaves` · `arpDyads` (deux notes) · `arpBallad` ·
  `arpHarp` (accord égrené) ; rapides `arpDown16` · `arpTripletUpDown` · `arpSextuplet` · `arpDouble` · `arpSyncopated` (3-3-2) ·
  `arpGallop` · `arpOffbeat` · `arpTrance` ; sur plusieurs mesures `arpPhrase2` (2) · `arpPhrase4` · `arpBuild4` (4) · `arpRandom` (8) ;
- `arpVariation` (d'une mesure à l'autre ; il faut `arpLength` ≥ 2 mesures ou `arpLoop`) : `none` · `octave` · `mirror` · `inversion` ·
  `fill` · `shuffle` · `breath` · `arc` (monte puis redescend sur toute la longueur) ; `arpGate` (durée des notes) : `staccato` · `short` · `normal` · `long` · `held` ;
  `arpSwing` : `straight` · `light` · `triplet` ;
- `arpLength` : `0` 1 temps · `1` 2 temps · `2` 1 mesure · `3` 2 · `4` 4 · `5` 8 · `6` 16 mesures · `7` 3 temps · `8` 3 mesures ·
  `9` 6 · `10` 12 · `11` 32 mesures ; `arpLoop` `true` = en boucle ;
- `arpStart` : `0` tout de suite · `1` au temps · `2` à la mesure · `3` au pattern ; `arpSync` : `0` calé sur le soundboard · `1` aucun ;
- `noteSnap` : `off` · `bar` · `beats2` · `beat` · `half` · `third` · `quarter` · `sixth` ·
  `eighth` — les notes (ou l'arpège) tombent sur ces repères du rythme qui tourne au soundboard ;
- `arpSpeed` 0.25…4 (2 = deux fois plus vite) ; `arpNotes` `0` (le phrasé décide) ou 2…12 ;
- `arpScale` : `chord` (les notes de l'accord) ou une gamme bâtie sur la note : `major` · `minor` · `pentaMajor` · `penta` ·
  `blues` · `dorian` · `mixolydian` · `harmMinor` · `wholeTone` ;
- `arpFigure` : un arpège **écrit note par note**, à la place du phrasé (l'utilisateur le retouche ensuite dans la tablature de l'app) :
  `{"beats": 4, "beatsPerBar": 4, "chord": "minor", "notes": [[0, 240, 0, 100], [240, 240, 3, 84], [480, 480, 7, 92]]}`.
  - `beats` : longueur en temps, 1…128 ; `beatsPerBar` : 4 d'usine ; `notes` : 1536 au plus ;
  - une note = `[début, durée, demi-tons, force]`. Début et durée en tics, **480 par temps** (croche 240, double 120, croche de triolet
    160 ; durée 30 au moins) ; demi-tons depuis la note JOUÉE, −60…84 (`0` = elle-même, `12` = l'octave) ; force 1…127 ;
  - 5ᵉ élément facultatif : l'accord que cette note plaque, mêmes noms que `chord` (`[0, 480, 0, 96, "maj7"]`) ;
  - `chord` : l'accord sur lequel il est écrit. Mets le même dans `guitarSynth.chord` : si une pédale ou une corde en impose un autre,
    la tierce et la septième suivent. Sans lui, l'arpège joue toujours tel quel ;
  - `arpPhrasing`, `arpLength`, `arpScale`, `arpNotes`, `arpVariation`, `arpGate`, `arpSwing` et `arpSpeed` n'agissent plus ; `arpLoop`,
    `arpStart` et `arpLatch` si. Il faut `arpOn` `true`. Un réglage simple (`arpPhrasing`) suffit presque toujours : n'écris une
    figure que pour une mélodie ou un rythme précis.

Bloc absent = l'app ne touche pas à l'instrument de l'utilisateur. Jeu et réglages dans l'app : [rack-live.md](rack-live.md) §11.

## 15. Routage

`stageOrder` / `mutedStages` : tableaux d'entiers — `1` utilitaires · `2` voix · `3` électro · `4` modulation ·
`5` saturation · `6` gate · `7` baffle · `8` EQ · `9` delay · `10` réverbe · `11` EQ graphique · `12` réduction
de bruit (+ `13` compresseur, dans `mutedStages` seulement). `[]` = ordre standard (conseillé : utilise
`chainRoute` plutôt qu'un ordre libre). Un étage dans `mutedStages` garde ses réglages mais est coupé.

`laneB` (2ᵉ ampli en parallèle) : `{ "on": true, "ampID": "…", "driveGain": 0…1, "blend": 0…1, "width": 0…1 }`.

## 16. Sons d'usine par style

1032 sons. Points de départ sûrs (à chercher par leur nom dans « Sons signature », ou à citer par id). Pour tous les
autres : `python scripts/validate_fx.py --list <mots>`. Pour en partir : `"base": "<id>"` (fx-presets §2).

| Style | Ids |
|---|---|
| Blues, clairs | `soundpilot-blues` `bbking` `srv` `clapton-clean` `knopfler` `mayer` `hendrix-clean` `albertking` `freddieking` `buddyguy` `petergreen` |
| Blues rock, solos chantants | `garymoore` (Still Got the Blues) `garymoore-parisienne` `bonamassa` `robbenford` `larrycarlton` `allman` `zztop` `derektrucks-slide` |
| Jazz, country, surf | `jr-wes` `rolandjazz` `country` `dickdale` `shadows-marvin` `duaneeddy-twang` `western-morricone` |
| Clair moderne, post-rock | `polyphia-henson` `covet-yvette` `khruangbin-speer` `eits` `theedge` |
| Funk, soul, reggae | `funk-nilerodgers` `funk-corywong` `shaft` `reggae-marley-stiritup` |
| Crunch et disto « qui claquent » | `crunch-snap-deluxe` `crunch-snap-ac30` `crunch-snap-plexi` `dist-snap-ts800` `dist-snap-hotrod` `dist-snap-rodent` |
| Classic rock | `acdc` `zeppelin` `stones` `slash` `santana` `brianmay` `evh` `hendrix-fuzz` `voodoo` `blackmore` `hotelcalifornia` `gnr-sweetchild` |
| Solos, shred | `gilmour` `pinkfloyd-shineon` `satriani` `vai` `petrucci` `yngwie` `randyrhoads` `zakkwylde` `paulgilbert` `ericjohnson` `jr-jeffbeck` |
| Grunge, alternatif, fuzz | `nirvana-teen` `soundgarden` `pearljam` `foofighters` `pumpkins` `ratm` `muse` `qotsa` `jackwhite` `radiohead-creep` `blackkeys-auerbach` `dinosaurjr-mascis` `mbv-shields` `kyuss-homme` `tameimpala-parker` |
| Pop, punk, post-punk | `greenday` `blink182` `weezer` `rhcp` `oasis` `strokes` `arctic` `thecure` `idles` `fontainesdc` |
| Metal | `soundpilot-metal` `metallica` `kirk-wah` `maiden` `megadeth` `sabbath` `pantera` `slipknot` `rammstein` `slayer` `gojira` `deftones` `meshuggah` `mastodon` `ghost` |
| Scène française | `telephone-bertignac` `noirdesir-sergetg` `m-chedid` `shakaponk` `trust-antisocial` |
| Ambiances | `hold-halo` `hold-cathedral` `rvb-swell-chords` `swell-violin-ambient` `cloud-stardust` `poly-shimmer` |
| Basse | `soundpilot-bass` `motown` `jpj` `flea` `lemmy` `marcusmiller` `wooten` `astonbarrett` |
| Basse depuis guitare | `g2b-soundpilot` `g2b-motown` `g2b-pick-rock` `g2b-modern` `g2b-dub` ; note rejouée : `g2b-midi-finger` `g2b-midi-upright` |
| Guitare → instrument | `midi-piano-major` `midi-epiano` `midi-organ-delay` `midi-trumpet` `midi-sax-tenor` `midi-comp-reggae-organ` `midi-drums` |
| Synthé poly, électro | `poly-pad` `poly-organ` `synthwave-lead` `dp-dafunk` `techno-acid` `dubstep-wobble` |
| Voix, scène | `voice-warm` `voice-pop` `voice-rock` `voice-rap` `voice-broadcast` `voice-double` `voice-hall` `voice-stage-wedge` (retour de scène) `voice-stage-iem` (oreillettes) |
| Voix, effets | `voice-tune-hard` `voice-harm-third-up` `voice-vocorobot` `voice-telephone` `voice-megaphone` `voice-monster` `voice-chipmunk` |
| Batterie | `drum-kick-punch` `drum-snare-crack` `drum-oh-air` `drum-kit-glue` `drum-kit-live-pa` |
