# Catalogue des identifiants : grooves, phrasés, styles Auto Song, effets du rythme

Compagnon de [rhythms-accompaniments.md](rhythms-accompaniments.md) (formats et règles). À consulter pour choisir un
`patternID`, un phrasé ou un point de départ par style. Quand le code peut s'exécuter,
`python scripts/validate_rhythm.py --list-grooves reggae` filtre la liste (style, mesure, nom, `long`…).

## Sommaire
1. Grooves intégrés (316) et leurs versions
2. Instruments et phrasés d'accompagnement
3. Styles de l'Auto Song (20)
4. Effets du rythme (120)

## 1. Grooves intégrés

**Lire la liste** : `id` (à mettre dans `patternID`) · nom (sans le nom de la rubrique) · tempo conseillé en BPM **à la noire**.
Sans crochets, c'est du 4/4 binaire d'une mesure ; sinon `[mesure, tern. = ternaire (swing, shuffle), longueur du motif]`.
En 6/8 et 12/8, divise par 1,5 pour avoir le tempo à la noire pointée (64 = 43) ; quel groove prendre et quels phrasés : même fichier, §4.
« Mes. » = mesures : les motifs de 4 mesures et plus varient tout au long de la phrase (règle de calage dans un
programme : [rhythms-accompaniments.md](rhythms-accompaniments.md), §4).

**Dans l'app** : module Accompagnement → « Parcourir » ouvre la banque par rubrique, dans cet ordre, avec une recherche (nom,
style, mesure) et une puce « 8 / 16 mesures » pour les motifs longs.

**Versions** (« Version ») : chaque groove en a d'office, calculées par l'app, jamais à écrire.

| Version | Ce qui change | Usage |
|---|---|---|
| `base` | le groove tel quel | couplet |
| `light` | même grosse caisse et même caisse claire ; charley, ride, shaker et tambourin deux fois moins serrés et un peu plus doux, pas de crash | intro, couplet calme |
| `variante` | le groove + deux petites touches de batteur (charley ouvert, grosse caisse ou ghost en plus…) | 2ᵉ couplet, pont |
| `refrain` | crash sur le 1 de **chaque** mesure, charley plus fourni et ouvert en fin de mesure, tambourin, relance de grosse caisse | refrain |
| `intro` | l'ossature du groove + crash sur le 1 | une mesure d'entrée |
| `theEnd` | la chute, selon le style | posée par l'app, jamais dans une ligne |
| `variante2`, `fill2` | « Variante 2 » et « Break 2 » (une autre figure que le break) | au soundboard seulement ([soundboard-live.md](soundboard-live.md)) |

**Choisir** : « École » = exercices de débutant, du plus simple au plus dur, « tou » = grosse caisse (GC), « tam » = caisse
claire (CC) ; « Métronome » = des repères sobres à la place d'un clic ; « Rythme signature » = batteries de morceaux connus.
École et Métronome sont joués exactement comme écrits, quel que soit le swing. Un groove n'est que dans une rubrique : cherche aussi
dans les voisines (la disco de base est dans Funk, le reggaeton dans Pop, des bossas dans Latin et Jazz manouche).

**École** (13) : `ec_1` tou tam tou tam (pied + caisse seuls) 80 · `ec_2` tou tam tou tam 85 · `ec_3` tou tam tou tou tam (GC 1, 3, 3 et) 85 · `ec_4` tou tou tam tou tam (GC 1, 1 et, 3) 85 · `ec_5` tou tou tam tou tou tam (GC 1, 1 et, 3, 3 et) 85 · `ec_6` tou tam - tou tam (GC 1, 3 et) 85 · `ec_7` tou tam tou - tou tam (GC 1, 2 et, 3 et) 85 · `ec_8` tou tam tou tam tou (GC 1, 3, 4 et) 85 · `ec_9` tou tam tou tam-tam (CC 2, 4, 4 et) 85 · `ec_10` tou tam tou tam, charley en noires 80 · `ec_11` tou tam tou tam, charley en doubles-croches 75 · `ec_12` tou tam tam (valse) 100 [3/4] · `ec_13` tou tam tou tam ternaire (shuffle) 85 [tern.]

**Métronome** (17) : `mt_hat2` Charley seul (blanches, un temps sur 2) 120 · `mt_hat8` Charley seul (croches) 120 · `mt_hat4` Charley seul (noires) 120 · `mt_kick2` Grosse caisse (blanches, un temps sur 2) 120 · `mt_kick4` Grosse caisse (noires) 120 · `mt_kick1` Grosse caisse (rondes, un temps sur 4) 120 · `mt_kick_hat8` Grosse caisse + charley (croches) 120 · `mt_kick_hat16` Grosse caisse + charley (doubles-croches) 120 · `mt_kick_hat4` Grosse caisse + charley (noires) 120 · `mt_kick_hatoff` Grosse caisse + charley à contretemps 120 · `mt_kick_rim` Grosse caisse 1 et 3, rim 2 et 4 120 · `mt_kick4_acc` Grosse caisse, 1ᵉʳ temps accentué 120 · `mt_ride8` Ride (croches) 120 · `mt_rim4` Rim seul (noires) 120 · `mt_shuffle` Ternaire (grosse caisse + charley) 120 [tern.] · `mt_34` Grosse caisse + charley 120 [3/4] · `mt_68` Grosse caisse + charley 120 [6/8]

**Rock** (29) : `rock_hard` Hard rock 130 · `lf2_hardrock8` Hard rock 132 [8 mes.] · `rk_ballad68` Ballade 64 [6/8] · `lf2_rock68_8` Ballade 64 [6/8, 8 mes.] · `lf2_rock_ballad16` Ballade 72 [16 mes.] · `rock_basic` Basique 110 · `rock_bodiddley` Bo Diddley 88 [2 mes.] · `rock_britpop` Britpop 118 · `rk_classic70` Classique 70s 118 · `rock_halftime` Demi-tempo 80 · `lf2_rock_half8` Demi-tempo 84 [8 mes.] · `rock_sixteenth` Doubles-croches 100 · `rk_fourfloor` Four on the floor (indie) 128 · `rock_garage60` Garage 60s 150 · `rock_glam` Glam stomp 124 · `lf_rock8` Groove 120 [8 mes.] · `lf_rock16` Groove 124 [16 mes.] · `rk_grunge` Grunge (lourd) 100 · `rock_eights` Huit temps 120 · `rock_motorik` Motorik 150 · `rock_driving` Nerveux 145 · `lf2_rock_drive8` Nerveux 138 [8 mes.] · `rock_purdie` Shuffle demi-tempo 92 [tern.] · `rk_southern` Southern (shuffle) 132 [tern.] · `rock_stadium` Stade 82 · `rock_surf` Surf 170 · `rock_toms` Toms 100 · `rock_floortom` Toms tribal 96 · `rock_twist` Twist (60s) 130

**Rythme signature** (55) : `sig_back_black` AC/DC — Back in Black 94 [2 mes.] · `sig_do_i_wanna` Arctic Monkeys — Do I Wanna Know? 85 · `sig_loser` Beck — Loser 92 [2 mes.] · `sig_stayin_alive` Bee Gees — Stayin' Alive 104 · `sig_first_date` Blink-182 — First Date 152 · `sig_sunshine` Cream — Sunshine of Your Love 116 · `take_five` Dave Brubeck — Take Five 170 [5/4, tern.] · `sig_fireball` Deep Purple — Fireball 160 · `sig_hmns_verse` Filter — Hey Man Nice Shot (couplet) 88 [2 mes.] · `sig_hmns_chorus` Filter — Hey Man Nice Shot (refrain) 88 [2 mes.] · `sig_everlong` Foo Fighters — Everlong 158 [2 mes.] · `sig_lemon_tree` Fool's Garden — Lemon Tree 143 [tern.] · `sig_bamboleo` Gipsy Kings — Bamboléo 104 · `sig_radar_love` Golden Earring — Radar Love 116 [2 mes.] · `sig_cold_sweat` James Brown — Cold Sweat 112 [2 mes.] · `funk_funkydrummer` James Brown — Funky Drummer 100 [2 mes.] · `sig_folsom` Johnny Cash — Folsom Prison Blues 112 · `sig_gtbt` Led Zeppelin — Good Times Bad Times 94 · `sig_kashmir` Led Zeppelin — Kashmir 80 [2 mes.] · `sig_rock_and_roll` Led Zeppelin — Rock and Roll 170 · `sig_levee` Led Zeppelin — When the Levee Breaks 71 [2 mes.] · `sig_enter_sandman` Metallica — Enter Sandman 123 [2 mes.] · `sig_billie_jean` Michael Jackson — Billie Jean 117 · `sig_teen_spirit` Nirvana — Smells Like Teen Spirit 117 [2 mes.] · `sig_50ways` Paul Simon — 50 Ways to Leave Your Lover 100 [2 mes.] · `sig_air_tonight` Phil Collins — In the Air Tonight 96 [2 mes.] · `sig_money` Pink Floyd — Money 120 [7/4, tern.] · `sig_bites_dust` Queen — Another One Bites the Dust 110 [2 mes.] · `sig_rock_you` Queen — We Will Rock You 81 · `sig_no_one_knows` Queens of the Stone Age — No One Knows 170 [tern., 2 mes.] · `sig_give_it_away` Red Hot Chili Peppers — Give It Away 100 [2 mes.] · `sig_tom_sawyer` Rush — Tom Sawyer 88 [2 mes.] · `sig_yyz` Rush — YYZ 100 [5/4] · `sig_oye_como_va` Santana — Oye Como Va 120 · `sig_spoonman` Soundgarden — Spoonman 132 [7/4] · `sig_aja` Steely Dan — Aja (Steve Gadd) 118 [2 mes.] · `sig_superstition` Stevie Wonder — Superstition 100 [2 mes.] · `sig_toxicity` System of a Down — Toxicity 174 [6/8] · `sig_come_together` The Beatles — Come Together 82 [2 mes.] · `sig_break_through` The Doors — Break On Through 176 · `sig_message_bottle` The Police — Message in a Bottle 150 [2 mes.] · `sig_walking_moon` The Police — Walking on the Moon 106 [2 mes.] · `sig_honky_tonk` The Rolling Stones — Honky Tonk Women 112 · `sig_sympathy` The Rolling Stones — Sympathy for the Devil 116 · `sig_be_my_baby` The Ronettes — Be My Baby 128 · `sig_seven_nation` The White Stripes — Seven Nation Army 124 · `sig_my_generation` The Who — My Generation 192 [2 mes.] · `sig_amen` The Winstons — Amen, Brother (Amen break) 136 [4 mes.] · `sig_46and2` Tool — Forty Six & 2 96 [2 mes.] · `sig_africa` TOTO — Africa 92 · `sig_hold_line` TOTO — Hold the Line 96 [tern.] · `sig_rosanna` TOTO — Rosanna 87 [tern., 2 mes.] · `sig_sunday_bloody` U2 — Sunday Bloody Sunday 102 · `sig_hot_teacher` Van Halen — Hot for Teacher 140 [tern.] · `sig_la_grange` ZZ Top — La Grange 160 [tern.]

**Afro** (7) : `af_afrobeats` Afrobeats (Nigeria) 104 · `af_amapiano` Amapiano 112 · `af_coupedecale` Coupé-décalé 128 · `af_highlife` Highlife 120 · `af_soukous` Rumba congolaise / soukous 132 · `afrobeat` Afrobeat 110 · `lf2_afrobeat8` Afrobeat 112 [8 mes.]

**Blues** (19) : `lf_blues12` 12 mesures (shuffle) 100 [tern., 12 mes.] · `blues_128` 12/8 60 [12/8] · `bl_boogie` Boogie 140 [tern.] · `bl_delta` Delta (stomp & claps) 90 [tern.] · `bl_jump` Jump (swing) 160 [tern.] · `bl_slow128` Lent 54 [12/8] · `lf_bl_slow12` Lent 56 [12/8, 12 mes.] · `lf2_slow128_8` Lent 56 [12/8, 8 mes.] · `bl_minor68` Mineur lent 60 [6/8] · `bl_rockstraight` Rock (croches droites) 112 · `bl_rumba` Rumba blues 100 · `lf_bl_shuffle4` Shuffle 104 [tern., 4 mes.] · `lf2_shuffle8` Shuffle 104 [tern., 8 mes.] · `bl_chicago` Shuffle Chicago 110 [tern.] · `bl_halftime` Shuffle demi-tempo 80 [tern.] · `bl_slowshuffle` Shuffle lent 72 [tern.] · `bl_texas` Shuffle Texas 120 [tern.] · `lf_bl_texas12` Texas shuffle 124 [tern., 12 mes.] · `shuffle` Shuffle 96 [tern.]

**Breakbeat** (1) : `el_breakbeat` Breakbeat (big beat) 128

**Brésil** (5) : `br_baiao` Baião 112 · `br_arrasta` Forró arrasta-pé (rapide) 140 · `br_partido` Partido alto 98 · `br_sambareggae` Samba-reggae (axé) 104 · `br_xote` Xote 88

**Celtique** (5) : `ce_ballad` Ballade 120 [6/8] · `ce_jig` Jig 174 [6/8] · `ce_punk` Punk celtique 184 · `ce_reel` Reel (rapide) 200 · `ce_slipjig` Slip jig 165 [9/8]

**Chanson / variété** (6) : `ch_ballad` Ballade (cross-stick) 70 · `ch_polka` Polka / flonflon 120 [2/4] · `ch_slow128` Slow 64 [12/8] · `ch_musette` Valse musette 184 [3/4] · `ch_discofox` Variété — Disco-fox (schlager) 128 · `ch_varpop` Variété — Pop française (années 80) 118

**Country** (7) : `co_ballad` Ballade (cross-stick) 76 · `co_polka` Polka / bluegrass 120 · `co_shuffle` Shuffle 116 [tern.] · `lf_co8` Train 124 [8 mes.] · `country_train` Train beat 120 · `co_twostep` Two-step 130 · `lf2_country16` Two-step 126 [16 mes.]

**Dancehall / ragga** (3) : `dh_dembow` Dancehall — Dem Bow (riddim) 104 · `dh_modern` Dancehall — Moderne 98 · `dh_ragga` Ragga — Digital (années 90) 92

**Disco** (1) : `lf2_disco8` Disco 118 [8 mes.]

**Drum & bass** (2) : `house_dnb` Drum & bass 174 · `el_liquid_dnb` Drum & bass — Liquid 174 [2 mes.]

**Dubstep** (1) : `el_dubstep` Dubstep (demi-tempo) 140

**Flamenco / rumba** (5) : `fl_buleria` Bulería (compás de 12) 110 [12/8] · `fl_rumba` Rumba catalane 104 · `fl_rumbagitane` Rumba gitane (rapide) 128 · `fl_sevillanas` Sevillanas 190 [3/4] · `fl_tangos` Tangos (4/4) 110

**Folk** (4) : `fo_cajon` Acoustique (cajón) 96 · `lf2_folk8` Acoustique 96 [8 mes.] · `fo_brushes` Balais (ballade) 72 · `fo_waltz` Valse (balais) 96 [3/4]

**Funk** (12) : `funk_disco` Disco — Four on the floor 120 · `funk_basic` Basique 104 · `funk_halftime` Demi-tempo 98 · `funk_sixteenth` Doubles-croches 100 · `funk_ghost` Ghost notes 96 · `lf_funk8` Groove 104 [8 mes.] · `lf2_funk16` Groove 102 [16 mes.] · `funk_newjack` New jack swing 108 · `fk_meters` New Orleans (Meters) 96 · `funk_pfunk` P-funk (sur le 1) 102 · `funk_secondline` Second line 96 [2 mes.] · `funk_soul` Soul — Detroit 60s 112

**Gospel** (2) : `go_ballad128` Ballade 62 [12/8] · `go_shout` Shout (rapide) 150

**Hip-hop** (13) : `hh_drill` Drill 142 · `hiphop_boom` Boom bap 90 · `hh_boombap2` Boom bap 90 [2 mes.] · `lf2_boombap8` Boom bap 90 [8 mes.] · `hh_gfunk` G-funk 92 · `hh_lofi2` Lo-fi 78 [2 mes.] · `lf2_lofi8` Lo-fi 76 [8 mes.] · `hiphop_modern` Moderne 130 · `hiphop_oldschool` Old school 100 · `hiphop_lofi` Lo-fi 78 · `hiphop_trap` Trap 140 · `hh_traprolls` Trap — Hi-hat rolls 140 [2 mes.] · `lf2_trap8` Trap 140 [8 mes.]

**House** (7) : `house_deep` Deep house 120 · `house_garage` Garage 132 · `el_afrohouse` Afro house 122 · `house_classic` Classique 124 · `lf_house16` Montée 124 [16 mes.] · `el_techhouse` Tech house 125 · `lf2_house8` House 124 [8 mes.]

**Jazz** (10) : `jz_afro68` Afro-cubain 110 [6/8] · `jz_brushballad` Ballade aux balais 60 [tern.] · `jz_bebop` Bebop (rapide) 220 [tern.] · `lf_jz_blues12` Blues (swing) 132 [tern., 12 mes.] · `jazz_swing` Swing 140 [tern.] · `lf_jazz8` Swing 140 [tern., 8 mes.] · `lf2_jazz16` Swing 150 [tern., 16 mes.] · `jz_twobeat` Two-beat (New Orleans) 180 [tern.] · `jazz_waltz` Valse 160 [3/4] · `lf2_jazzwaltz8` Valse 150 [3/4, tern., 8 mes.]

**Jazz manouche** (4) : `mn_bossa` Bossa manouche 128 · `mn_pompe` La pompe (swing) 200 [tern.] · `mn_slow` Swing lent (balais) 116 [tern.] · `mn_valse` Valse manouche 180 [3/4]

**Latin** (14) : `bossa` Bossa nova 130 · `lf2_bossa8` Bossa nova 128 [8 mes.] · `chacha` Cha-cha 120 · `lt_bachata` Bachata 128 · `lt_bolero` Boléro 84 · `lat_cumbia` Cumbia 95 · `lt_habanera` Habanera / tango 116 · `lat_mambo` Mambo 104 · `lat_merengue` Merengue 130 · `lat_rumba` Rumba (clave 3-2) 98 [2 mes.] · `lat_songo` Songo 100 · `salsa` Salsa 96 · `samba` Samba 100 · `lf2_samba8` Samba 104 [8 mes.]

**Metal** (6) : `mt_blast` Blast beat 180 · `mt_breakdown` Breakdown (demi-tempo) 120 · `metal_double` Double pédale 160 · `mt_gallop` Gallop 150 [2 mes.] · `lf2_metal8` Gallop 150 [8 mes.] · `mt_thrash` Thrash (skank) 175

**New wave / post-punk** (5) : `nw_cold` Cold wave — Boîte à rythmes 120 · `nw_dancepunk` Dance-punk (cloche) 120 · `nw_dancerock` New wave — Dance-rock 128 · `nw_pop80` New wave — Pop 80s (toms électroniques) 116 · `nw_postpunk` Post-punk — Toms (sec) 140

**Mesures asymétriques** (1) : `groove_78` Groove 130 [7/8]

**Pop** (18) : `groove_68` Groove 70 [6/8] · `pop_80s` 80s (caisse gated) 110 · `pop_motown` backbeat soul 60s 122 · `pop_ballad` Ballade 72 · `lf_pp_ballad8` Ballade 72 [8 mes.] · `pop_basic` Basique 116 · `pop_clap` Claps 118 · `pop_dance` Dance 124 · `lf2_pop_dance8` Dance 122 [8 mes.] · `pop_doowop` Doo-wop 72 [12/8] · `lf_pop8` Groove 116 [8 mes.] · `lf2_pop16` Groove 112 [16 mes.] · `pop_modern` Moderne 100 · `pop_future` Moderne (demi-tempo) 150 · `pop_reggaeton` Reggaeton (dembow) 95 · `pp_shuffle` Shuffle léger 108 [tern.] · `lf2_pop_shuffle8` Shuffle léger 108 [tern., 8 mes.] · `pop_synthpop` Synthpop 120

**Punk** (5) : `punk` Punk 180 · `pk_dbeat` D-beat 165 · `pk_hardcore` Hardcore 185 [2 mes.] · `pk_skate` Skate (rapide) 200 · `lf2_punk8` Punk 178 [8 mes.]

**R&B** (2) : `rnb_90s` 90s (demi-tempo) 88 · `rnb_slowjam` Slow jam 66

**Raï / Maghreb** (5) : `mg_chaabi` Chaâbi 180 [6/8] · `mg_gnawa` Gnawa (qraqeb) 96 [12/8] · `mg_maqsum` Maghreb — Maqsoum (darbouka) 104 · `mg_rai` Raï — Pop raï 100 · `mg_raib` Raï'n'B 96

**Reggae** (7) : `reggae_onedrop` One drop 74 · `lf_rg4` One drop 76 [4 mes.] · `lf2_reggae8` One drop 76 [8 mes.] · `reg_rockers` Rockers 76 · `rg_rocksteady` Rocksteady 80 · `reggae_steppers` Steppers 78 · `lf2_steppers8` Steppers 80 [8 mes.]

**Rockabilly / rock'n'roll** (5) : `rb_rocknroll` Rock'n'roll — 50s (shuffle) 168 [tern.] · `rb_straight` Rock'n'roll — Croches droites 166 · `rb_jive` Rock'n'roll — Jive (swing 50s) 172 [tern.] · `rb_slow128` Rock'n'roll — Slow (années 50) 66 [12/8] · `rb_slap` Rockabilly — Caisse claire en croches 180

**Ska** (1) : `ska` Ska 150

**Soul** (5) : `lf_so4` Groove 100 [4 mes.] · `lf2_soul8` Groove 114 [8 mes.] · `so_stax` Memphis 60s 104 · `so_neo` Néo-soul (swing lâche) 84 [tern.] · `so_northern` Northern (rapide) 128

**Techno** (2) : `house_tech` Techno 130 · `el_techno` Techno — Driving 132 [2 mes.]

**Trance** (1) : `el_trance` Trance (uplifting) 138

**Trip-hop** (3) : `th_dusty` Break poussiéreux 88 · `th_bristol` Lent (Bristol) 80 · `th_dark` Sombre (demi-tempo) 72

**Valse** (2) : `waltz` Valse 120 [3/4] · `lf2_waltz8` Valse 112 [3/4, 8 mes.]

**Zouk / Antilles** (6) : `zk_calypso` Calypso 110 · `zk_kizomba` Kizomba 88 · `zk_kompa` Kompa (Haïti) 116 · `zk_soca` Soca (Trinidad) 156 · `zk_zouk` Zouk — Béton (rapide) 124 · `zk_love` Zouk — Zouk love (lent) 88

## 2. Instruments et phrasés d'accompagnement

**Instruments** (`accompInstrument`) — **Claviers** : `piano` Piano, `pianoBright` Piano brillant, `rhodes` Piano électrique, `organ` Orgue (tirettes), `pad` Nappe synthé ; **Guitares** : `guitarNylon` Guitare nylon, `guitarSteel` Guitare acier, `guitarClean` Guitare élec (clean) ; **Basses** : `bassFinger` Basse (doigt), `bassPick` Basse (médiator) ; **Cordes** : `strings` Cordes, `synthStrings` Cordes synthé.

Tous les instruments SAUF les basses (les basses : `bassRoot`, `bassRootFifth`, `bassRootOctave`, `bassArp`, `bassPump`, `bassWalking`, `bassFunk`, `bassDisco`, `bassReggae`, `bassWalk8`, `bassRiff16`) :

| Groupe | ids (nom dans l'app) |
|---|---|
| Blocs simples | `sustained` (tenue, ronde), `halves` (blanches), `quarters` (noires), `eighths` (croches), `popOneThree` (pop, 1 & 3) |
| Arpèges | `arpUp` (↑), `arpUpDown` (↑↓), `arp16` (↑ doubles), `arpUpDown16` (↑↓ doubles), `arpTriplet` (triolets), `arpCascade` (cascade), `arpWide` (large, 2 octaves), `arpDown` (↓), `arpDownUp` (↓↑), `arpThirds` (brisé), `arpConverge` (extrêmes → centre), `arpDiverge` (centre → extrêmes), `arpThumb` (fondamentale répétée), `arpTop` (aiguë répétée), `arpOctaves`, `arpDyads` (deux notes), `arpBallad`, `arpHarp` (égrené) |
| Arpèges rapides et rythmés | `arpDown16` (↓ doubles), `arpTripletUpDown` (triolets ↑↓), `arpSextuplet` (sextolets), `arpDouble` (notes doublées), `arpSyncopated` (3-3-2), `arpGallop`, `arpOffbeat` (contretemps), `arpTrance` |
| Arpèges sur plusieurs mesures | `arpPhrase2` (2 mes.), `arpPhrase4` (4), `arpBuild4` (accélération, 4), `arpRandom` (au hasard, 8) |
| Picking | `alberti`, `picking`, `travis` (Travis picking), `fingerstyle`, `pedalTone` (note pédale) |
| Comping & stabs | `compBossa` (comping bossa), `skankReggae` (skank reggae), `stabsFunk` (stabs funk), `houseStab` (stabs house), `popBallad` (ballade pop), `chuckBerry` (double-stops rock'n'roll) |
| Riffs | `riffPower` (power-chords), `riffGallop` (gallop métal) |
| Évolutifs | `arpEvolve8` (arpège sur 8 mes.), `arpEvolve16` (16 mes.), `riffRock16` (riff rock 16 mes.) |
| Par genre, évoluent sur 16 mesures | `popDev1`…`popDev5` (pad, noires, 1 & 3, arpège, croches) ; `rockDev1`…`rockDev5` (croches, 1 & 3 + relance, power-chords, backbeat, syncope) ; `jazzDev1`…`jazzDev5` (2 & 4, charleston, 4/4 comping, syncope bop, arpège swing) ; `funkDev1`…`funkDev5` (stabs, 16ᵉ, double-stops, wah comp, contretemps) ; `reggaeDev1`…`reggaeDev5` (skank, one drop, steppers, bubble, rockers) |

Les phrasés « évolutifs » et `…Dev1-5` changent de figure selon la position dans une phrase de 8 ou 16 mesures : préfère des sections multiples de 8.

## 3. Styles de l'Auto Song

Bon point de départ pour choisir groove, tempo, instrument, phrasé et structure par style. `songStyleID` = la 1ʳᵉ colonne.
Dans l'app : module Accompagnement → Auto Song, puis « Générer ».

| Style (`songStyleID`) | Grooves (tempo) | Instrument · phrasé | Structure par défaut |
|---|---|---|---|
| `blues` | `shuffle` 96, `blues_128` 63, `rock_eights` 120 | organ · eighths | couplet 12, couplet 12, variante 8, couplet 12 |
| `pop` | `pop_basic` 116, `pop_dance` 122 | piano · popOneThree | light 4, couplet 8, refrain 8, couplet 8, refrain 8, variante 4 |
| `rock` | `rock_eights` 128, `rock_hard` 140 | organ · eighths | idem pop |
| `jazz` | `jazz_swing` 140, `bossa` 130 | rhodes · compBossa | couplet 8, refrain 8, couplet 8, variante 8 |
| `funk` | `funk_basic` 104, `funk_disco` 118 | guitarClean · stabsFunk | couplet 8, refrain 8, couplet 8, variante 4, refrain 8 |
| `ballad` | `pop_ballad` 72, `groove_68` 70 | piano · arpUp | light 4, couplet 8, refrain 8, variante 4, refrain 8 |
| `reggae` | `reggae_onedrop` 74, `reggae_steppers` 78 | organ · skankReggae | couplet 8, refrain 8, couplet 8, variante 4 |
| `country` | `country_train` 120 | guitarSteel · picking | couplet 8, refrain 8, couplet 8, variante 4 |
| `motown` (« Soul 60s ») | `funk_soul` 112, `pop_clap` 118 | rhodes · popOneThree | light 4, couplet 8, refrain 8, couplet 8, refrain 8 |
| `bossa` | `bossa` 130, `samba` 100 | guitarNylon · compBossa | couplet 8, refrain 8, couplet 8, variante 8 |
| `punk` | `punk` 180, `pk_skate` 200, `pk_dbeat` 165 | guitarClean · riffPower | couplet 8, refrain 8 ×2, variante 4, refrain 8 |
| `hardrock` | `rock_hard` 130, `rock_stadium` 118, `rock_sixteenth` 112 | guitarClean · riffRock16 | light 4, couplet 8, refrain 8, couplet 8, refrain 8, variante 8 |
| `metal` | `metal_double` 160, `mt_gallop` 150, `mt_thrash` 175, `mt_breakdown` 120 | guitarClean · riffGallop | couplet 8, refrain 8 ×2, variante 8, refrain 8 |
| `grunge` | `rock_driving` 116, `rock_halftime` 92 | guitarClean · riffPower | light 4, couplet 8, refrain 8, couplet 8, refrain 8, variante 4 |
| `ska` | `ska` 150, `reg_rockers` 92 | organ · skankReggae | couplet 8, refrain 8 ×2, variante 4 |
| `hiphop` | `hiphop_boom` 90, `hiphop_trap` 140, `hiphop_lofi` 78 | rhodes · halves | light 4, couplet 8, refrain 8, couplet 8, refrain 8 |
| `electro` | `house_classic` 124, `house_tech` 128, `el_trance` 138 | pad · houseStab | light 8, couplet 8, refrain 8, couplet 8, refrain 8, variante 8 |
| `disco` | `funk_disco` 120, `pop_dance` 124 | guitarClean · stabsFunk | couplet 8, refrain 8 ×2, variante 8 |
| `indie` | `rock_britpop` 120, `rock_garage60` 132, `rock_motorik` 126 | guitarClean · eighths | light 4, couplet 8, refrain 8, couplet 8, refrain 8, variante 4 |
| `gospel` | `funk_soul` 108, `groove_68` 66, `pop_doowop` 72 | organ · popOneThree | couplet 8, refrain 8 ×2, variante 8, refrain 8 |

Ce sont les choix de l'app ; pour un fichier écrit à la main en 6/8, 12/8 ou shuffle, préfère les phrasés du tableau de
[rhythms-accompaniments.md](rhythms-accompaniments.md), §4.

## 4. Effets du rythme

Un effet posé sur **la batterie** (tout le kit ou un élément), calé sur le tempo ; à ne pas confondre avec `accompFX`, qui traite
les accords. Il n'est **pas** dans un `.spsong` : il se pose au soundboard, sur un pad « FX rythme » (un clic : il entre à la
mesure suivante, un seul à la fois) ou à demeure dans un pad de rythme. Dans un soundboard fabriqué
([soundboards.md](soundboards.md)), l'id va dans `"preset"` d'un pad `rhythmFX`.

- **Disco** (7) : `disco-hall` salle · `disco-filter-hats` hi-hat filtré · `studio-54` Club disco 70s · `disco-phaser` phaser · `disco-kick-punch` kick percutant · `disco-pump-hats` hi-hat pompé · `disco-double-claps` claps doublés
- **Funk & soul** (6) : `funk-dry` Funk sec · `motown-chamber` Soul 60s — chambre d'écho · `soul-tape` bande · `breakbeat` Breakbeat écrasé · `funk-autowah` auto-wah · `wah-quarter` Wah-wah à la noire
- **Pop & années 80** (7) : `gated-snare-80` Snare gatée 80s · `power-toms` Toms puissants 80s · `snare-plate-pop` snare en plaque · `big-room-pop` Pop grande pièce · `synthpop` Synthpop · `gated-kit-80` Kit gaté 80s · `electronic-toms-80` Toms électroniques 80s
- **Rock** (7) : `rock-room` Rock — pièce · `arena` Stade · `parallel-crush` Compression parallèle · `garage` Garage saturé · `stadium-toms` Toms de stade · `surf-spring` Surf — ressort · `big-drums-room` Grosse batterie en pièce
- **Électro, house & techno** (15) : `electro-crush` Électro bitcrush · `house-filter` House — filtre balayé · `techno-tunnel` Techno tunnel · `electro-flanger-hats` hi-hat flanger · `acid-hats` Hi-hat acide · `minimal-clicks` Minimal — clics secs · `dub-techno` Dub techno · `french-pump` Pompage French touch · `kick-sub-long` Kick + sub long · `kick-sub-tight` Kick + sub court · `ring-metal` Anneau métallique · `robot-kit` Kit robot · `noise-snare` Snare électro (bruit ajouté) · `resonant-snare` Snare résonante · `metal-hats` Hi-hat métallique
- **Hip-hop & lo-fi** (10) : `lofi-cassette` Lo-fi cassette · `boom-bap` Boom bap · `vinyl-90s` Vinyle 90s · `trap-hats` Trap — hi-hat · `boom-808` Kick boom grave · `sampler-12bit` Échantillonneur 12 bits · `trap-hat-rolls` Trap — hi-hat en rafale · `vinyl-crackle` Vinyle qui craque · `lofi-half-time` Lo-fi demi-vitesse · `phonk` Phonk saturé
- **Dub & reggae** (7) : `dub-snare-echo` écho de snare · `dub-rimshot` rimshot à écho · `roots-spring` Roots — ressort · `steppers` Steppers · `dub-tape-echo` écho à bande · `dub-reverse-echo` écho inversé · `dub-hats-triplet` hi-hat en triolets
- **Échos** (13) : `kick-delay-quarter` Écho kick (noire) · `kick-delay-dotted` Écho kick (croche pointée) · `kick-delay-eighth` Écho kick (croche) · `snare-delay-eighth` Écho snare (croche) · `snare-delay-dotted` Écho snare (croche pointée) · `hats-delay-16` Écho hi-hat (double croche) · `toms-echo` Écho des toms · `snare-slapback` Slapback (écho court) · `snare-delay-triplet` Écho snare (triolet) · `kick-delay-gallop` Écho kick (galop) · `snare-delay-rise` Écho snare (montée) · `kit-echo-ducked` Écho du kit dans les silences · `hats-delay-dotted` Écho hi-hat (croche pointée)
- **Réverbes** (10) : `snare-reverb-plate` Réverbe snare (plaque) · `snare-reverb-hall` Réverbe snare (salle) · `snare-reverse` Snare inversée · `claps-hall` Claps en salle · `kick-room` Kick en pièce · `cymbals-wash` Cymbales en nappe · `snare-shimmer` Réverbe snare (shimmer) · `snare-swell` Réverbe snare (qui gonfle) · `toms-plate` Réverbe toms (plaque) · `hats-room` Hi-hat en pièce
- **Ambiances & cinéma** (9) : `cathedral` Cathédrale · `cinema-toms` Toms de cinéma · `far-away` Au loin · `reverse-cymbals` Cymbales inversées · `underwater` Sous l'eau · `shimmer-cathedral` Cathédrale shimmer · `ghost-kit` Kit fantôme · `slow-motion` Ralenti · `swell-pads` Batterie en nappes
- **Spéciaux** (14) : `telephone` Téléphone · `am-radio` Radio AM · `slicer-hats` Hi-hat découpé · `tremolo-kit` Kit en trémolo · `chorus-hats` Hi-hat chorus · `kick-snare-only` Kick + snare seuls · `percussion-plaza` Percussions en plein air · `rotary-kit` Kit rotatif · `no-kick` Sans kick (break) · `kick-only` Kick seul · `hats-only` Hi-hat seul · `gate-triplets` Gate en triolets · `metal-kit` Kit métallique · `clap-snare` Snare en clap
- **Glitch & DJ** (15) : `fill-roll-16` Roulement de fin de mesure · `fill-roll-accel` Roulement qui accélère · `fill-roll-2beats` Roulement sur 2 temps · `stutter-beat` Bégaiement (croches) · `stutter-16` Bégaiement (doubles croches) · `half-time` Demi-vitesse · `half-time-2` Demi-vitesse (par 2 temps) · `reverse-beats` Temps à l'envers · `reverse-hats` Hi-hat à l'envers · `snare-suck` Snare aspirée (envers ajouté) · `tape-stop-bar` Arrêt de bande (dernier temps) · `tape-stop-2` Arrêt de bande (2 derniers temps) · `dj-filter-rise` Filtre DJ — montée par mesure · `dj-filter-fall` Filtre DJ — descente par mesure · `glitch-machine` Machine à glitch
