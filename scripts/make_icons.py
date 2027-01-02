"""Launch Pad icon set for malgordon.com: one consistent tile per product.

Every icon: 120x120, rounded square tile (rx 26) with a 4px ink border and a
6px hard ink shadow, a flat fill from the Launch Pad palette, and a bold glyph
drawn in ink (#111) with 6px round strokes. White is used only for highlights.
"""
import os, sys

INK = '#111111'
W = '#FFFFFF'
PAL = {
    'orange': '#FF5B2E', 'lime': '#C9F24A', 'blue': '#2B4CFF', 'pink': '#FFB8E0',
    'yellow': '#FFE27A', 'sky': '#BFD7FF', 'lilac': '#D9C8FF', 'mint': '#BFF0D8',
    'ink': '#111111',
}
S = f'stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
S4 = f'stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'


def tile(fill, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128">'
            f'<rect x="10" y="10" width="112" height="112" rx="26" fill="{PAL["orange"] if fill == INK else INK}"/>'
            f'<rect x="4" y="4" width="112" height="112" rx="26" fill="{fill}" stroke="{INK}" stroke-width="4"/>'
            f'<g transform="translate(0 0)">{body}</g></svg>')


def txt(t, size, y=74, fill=INK, x=60):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Space Grotesk, DejaVu Sans, sans-serif" '
            f'font-weight="700" font-size="{size}" fill="{fill}" letter-spacing="-1">{t}</text>')


G = {}
# 1 WouldPietEat: apple with a question mark
G['wouldpieteat'] = ('mint', f'<path d="M60 40c-6-6-26-8-28 14-2 18 12 36 22 36 3 0 4-2 6-2s3 2 6 2c10 0 24-18 22-36-2-22-22-20-28-14z" fill="{W}" {S}/><path d="M60 40c0-8 4-12 10-14" fill="none" {S}/>{txt("?",34,82)}')
# 2 Hornet Bay: twin-tail jet over a wave
G['hornetbay'] = ('sky', f'<path d="M60 22l7 22 22 14v6l-22-6-2 18 10 8v5l-15-4-15 4v-5l10-8-2-18-22 6v-6l22-14z" fill="{W}" {S4}/><path d="M24 96c8-6 16 6 24 0s16 6 24 0 16 6 24 0" fill="none" {S}/>')
# 3 Propcheq: clipboard with tick
G['propcheq'] = ('lime', f'<rect x="34" y="28" width="52" height="66" rx="6" fill="{W}" {S}/><rect x="48" y="22" width="24" height="12" rx="4" fill="{INK}"/><path d="M45 62l10 10 20-22" fill="none" {S}/>')
# 4 malgordon.com: mg monogram
G['malgordon'] = ('orange', txt('mg', 46, 76))
# 5 Offsetcheck: house with percent
G['offsetcheck'] = ('yellow', f'<path d="M28 58l32-28 32 28v34H28z" fill="{W}" {S}/>{txt("%",34,86)}')
# 6 Outback Run: road to the horizon under the sun
G['outbackrun'] = ('orange', f'<circle cx="60" cy="44" r="14" fill="{PAL["yellow"]}" {S4}/><path d="M20 60h80" {S}/><path d="M54 60l-22 36h56L66 60z" fill="{INK}"/><path d="M60 68v6M60 82v8" stroke="{W}" stroke-width="4" stroke-linecap="round"/>')
# 7 Tinsel Patrol: tree with cat ears peeking
G['tinselpatrol'] = ('mint', f'<path d="M50 22l22 34H60l16 24H24l16-24H28z" fill="{W}" {S}/><path d="M44 94h12" {S}/><path d="M70 98V76l6 8h10l6-8v22z" fill="{PAL["orange"]}" {S4}/><circle cx="78" cy="90" r="2" fill="{INK}"/><circle cx="86" cy="90" r="2" fill="{INK}"/>')
# 8 Brickify My Home: brick house with studs
G['brickifymyhome'] = ('yellow', f'<path d="M26 56l34-26 34 26" fill="none" {S}/><rect x="32" y="56" width="56" height="36" fill="{PAL["orange"]}" {S4}/><path d="M32 68h56M32 80h56M46 56v12M74 56v12M60 68v12M46 80v12M74 80v12" {S4}/>')
# 9 Fly Kai Tak: checkerboard and plane
G['flykaitak'] = ('sky', f'<rect x="26" y="26" width="36" height="36" fill="{W}" {S4}/><path d="M26 26h12v12H26zM50 26h12v12H50zM38 38h12v12H38zM26 50h12v12H26zM50 50h12v12H50z" fill="{PAL["orange"]}"/><path d="M58 92l12-22-14-6 4-4 16 2 12-12c4-4 10-2 8 4l-12 12 2 16-4 4-6-14-22 12z" fill="{W}" {S4}/>')
# 10 Stuck in Line: queue of dots, one highlighted
G['stuckinline'] = ('lilac', ''.join(f'<circle cx="{x}" cy="60" r="8" fill="{INK}"/>' for x in (28, 46, 64)) + f'<circle cx="86" cy="60" r="11" fill="{PAL["orange"]}" {S4}/><path d="M24 82h72" {S} stroke-dasharray="2 12"/>')
# 11 SetsOfLove: heart with dumbbell
G['setsoflove'] = ('pink', f'<path d="M60 92S26 72 26 50c0-12 10-20 20-20 6 0 11 3 14 8 3-5 8-8 14-8 10 0 20 8 20 20 0 22-34 42-34 42z" fill="{W}" {S}/><path d="M44 56h32M42 48v16M78 48v16M36 52v8M84 52v8" {S4}/>')
# 12 Read My Spread: three tarot cards
G['readmyspread'] = ('lilac', f'<rect x="22" y="34" width="24" height="40" rx="4" fill="{W}" {S4} transform="rotate(-10 34 54)"/><rect x="74" y="34" width="24" height="40" rx="4" fill="{W}" {S4} transform="rotate(10 86 54)"/><rect x="48" y="28" width="24" height="44" rx="4" fill="{PAL["yellow"]}" {S4}/><path d="M60 42l3 7 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z" fill="{INK}"/><path d="M36 92h48" {S}/>')
# 13 Tarot Goth: single card with eye, dark tile
G['tarotgoth'] = ('ink', f'<rect x="38" y="22" width="44" height="76" rx="6" fill="{PAL["lilac"]}" stroke="{W}" stroke-width="4"/><path d="M45 60c8-11 22-11 30 0-8 11-22 11-30 0z" fill="{W}" {S4}/><circle cx="60" cy="60" r="5" fill="{INK}"/><path d="M60 32l2 5 5 1-4 3 1 5-4-3-4 3 1-5-4-3 5-1z" fill="{INK}"/><path d="M60 78l2 5 5 1-4 3 1 5-4-3-4 3 1-5-4-3 5-1z" fill="{INK}"/>')
# 14 LAN Party '98: beige CRT
G['lanparty1998'] = ('yellow', f'<rect x="26" y="26" width="68" height="50" rx="6" fill="#EDE3C8" {S}/><rect x="36" y="36" width="48" height="30" rx="3" fill="{INK}"/><path d="M42 44l6 5-6 5M54 56h12" stroke="{PAL["lime"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M48 78l-4 12h32l-4-12" fill="#EDE3C8" {S4}/>')
# 15 Crossfader Hero: two decks and a crossfader
G['crossfaderhero'] = ('sky', f'<rect x="24" y="24" width="72" height="72" rx="8" fill="{W}" {S}/><path d="M44 34v30M76 34v30" {S4}/><rect x="37" y="38" width="14" height="10" rx="3" fill="{INK}"/><rect x="69" y="50" width="14" height="10" rx="3" fill="{INK}"/><path d="M36 80h48" {S4}/><rect x="52" y="73" width="16" height="14" rx="3" fill="{PAL["orange"]}" {S4}/>')
# 16 PowerPoint2Vid: slide with play button
G['powerpoint2vid'] = ('orange', f'<rect x="24" y="30" width="72" height="50" rx="6" fill="{W}" {S}/><path d="M54 44v22l18-11z" fill="{INK}"/><path d="M60 80v12M46 92h28" {S}/>')
# 17 Project X-15: rocket plane climbing
G['projectx15'] = ('ink', f'<path d="M30 90l44-44c6-6 14-8 18-6 2 4 0 12-6 18L42 102z" fill="{W}" stroke="{W}" stroke-width="2"/><path d="M54 66l-16-4-8 8 14 6M66 78l4 16-8 8-6-14" fill="{PAL["orange"]}" stroke="{W}" stroke-width="3" stroke-linejoin="round"/><path d="M24 96l-6 6M30 102l-6 6" stroke="{PAL["yellow"]}" stroke-width="5" stroke-linecap="round"/>')
# 18 Pumpkin Smash: pumpkin
G['pumpkinsmash'] = ('lilac', f'<ellipse cx="60" cy="66" rx="34" ry="26" fill="{PAL["orange"]}" {S}/><path d="M60 40v52M44 44c-6 12-6 32 0 44M76 44c6 12 6 32 0 44" fill="none" {S4}/><path d="M60 40c0-8 4-12 10-14" fill="none" {S}/>')
# 19 Is Mercury Retrograde: planet with backwards orbit arrow
G['ismercuryretro'] = ('lilac', f'<circle cx="60" cy="60" r="16" fill="{PAL["yellow"]}" {S}/><path d="M96 60c0 14-16 24-36 24S24 74 24 60s16-24 36-24c10 0 18 2 24 6" fill="none" {S}/><path d="M86 30l-2 12-12-2" fill="none" {S}/>')
# 20 Breakdance Hero: rhythm arrows
G['breakdancehero'] = ('pink', f'<path d="M60 24l14 16H64v16h-8V40H46z" fill="{W}" {S4}/><path d="M26 72l16-14v10h12v8H42v10z" fill="{W}" {S4}/><path d="M94 72L78 58v10H66v8h12v10z" fill="{PAL["orange"]}" {S4}/>')
# 21 StrikeTris: T block with crosshair
G['striketris'] = ('orange', f'<path d="M26 34h66v22H70v22H48V56H26z" fill="{W}" {S}/><circle cx="80" cy="84" r="12" fill="none" {S4}/><path d="M80 66v8M80 94v8M62 84h8M90 84h8" {S4}/>')
# 22 RAN Air Wing: jet launching off a carrier deck
G['ranairwing'] = ('sky', f'<path d="M20 86h80l-8 10H28z" fill="#8A8F98" {S4}/><path d="M34 74l30-30c4-4 10-6 14-4 2 4 0 10-4 14L44 84z" fill="{W}" {S4}/><path d="M52 58l-12-2-6 6 10 4M60 66l2 12-6 6-4-10" fill="{PAL["yellow"]}" {S4}/>')
# 23 30 Products 30 Days: 30
G['30products30days'] = ('yellow', txt('30', 50, 78))
# 24 Bauble Smash: cracked bauble
G['baublesmash'] = ('mint', f'<rect x="52" y="22" width="16" height="10" rx="2" fill="{PAL["yellow"]}" {S4}/><circle cx="60" cy="64" r="30" fill="{PAL["orange"]}" {S}/><path d="M48 46l8 12-6 6 10 8-4 10" fill="none" {S4}/>')
# 25 Advent Calendar Creator: grid of doors, one open
G['adventcalendarcreator'] = ('orange', ''.join(f'<rect x="{x}" y="{y}" width="20" height="20" rx="3" fill="{W}" {S4}/>' for x in (28, 50, 72) for y in (28, 50, 72) if (x, y) != (72, 72)) + f'<rect x="72" y="72" width="20" height="20" rx="3" fill="{PAL["yellow"]}" {S4}/>{txt("24",12,87,INK,82)}')
# 26 My Birthday Video: cake with play button
G['mybirthdayvideo'] = ('pink', f'<rect x="28" y="56" width="64" height="36" rx="6" fill="{W}" {S}/><path d="M28 70c8 6 16-6 24 0s16-6 24 0 8 2 16 0" fill="none" {S4}/><path d="M60 34v22" {S}/><path d="M60 22c4 4 4 8 0 10-4-2-4-6 0-10z" fill="{PAL["orange"]}" {S4}/>')
# 27 Jingle Flip: pinball flippers and ball
G['jingleflip'] = ('lime', f'<circle cx="60" cy="40" r="11" fill="{W}" {S}/><path d="M26 86l26 8M94 86l-26 8" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M26 86l26 8M94 86l-26 8" stroke="{PAL["orange"]}" stroke-width="4" stroke-linecap="round"/>')
# 28 Autocue: phone with script and reading line
G['autocue'] = ('yellow', f'<rect x="38" y="22" width="44" height="76" rx="8" fill="{W}" {S}/><path d="M48 38h24M48 48h18M48 70h24M48 80h14" {S4}/><path d="M32 59h56" stroke="{PAL["orange"]}" stroke-width="6" stroke-linecap="round"/>')
# 29 Bubble Bauble: cluster of bubbles with aimer
G['bubblebauble'] = ('sky', f'<circle cx="42" cy="40" r="12" fill="{PAL["orange"]}" {S4}/><circle cx="66" cy="40" r="12" fill="{W}" {S4}/><circle cx="54" cy="60" r="12" fill="{PAL["lime"]}" {S4}/><path d="M60 98l14-24" {S}/><circle cx="78" cy="68" r="5" fill="{INK}"/>')
# 30 Santa Putt: flag, hole and ball
G['santaputt'] = ('lime', f'<ellipse cx="62" cy="88" rx="26" ry="7" fill="{INK}"/><path d="M62 88V26" {S}/><path d="M62 26l26 10-26 10z" fill="{PAL["orange"]}" {S4}/><circle cx="36" cy="80" r="8" fill="{W}" {S4}/>')
# 31 Freoport: crane and container
G['freoport'] = ('sky', f'<path d="M36 94V30h44M36 40l10-10M80 30v22" fill="none" {S}/><rect x="66" y="56" width="28" height="18" fill="{PAL["orange"]}" {S4}/><path d="M24 94h72" {S}/>')
# 32 Kickflip City: skateboard
G['kickflipcity'] = ('pink', f'<path d="M22 58c4 8 10 10 16 10h44c6 0 12-2 16-10" fill="none" {S}/><path d="M24 58c2 6 8 8 14 8h44c6 0 12-2 14-8" fill="none" stroke="{PAL["lime"]}" stroke-width="2"/><circle cx="42" cy="80" r="8" fill="{W}" {S4}/><circle cx="78" cy="80" r="8" fill="{W}" {S4}/><path d="M44 40c6-6 26-6 32 0" fill="none" {S4} stroke-dasharray="2 8"/>')
# 33 Shape Rush: falling shapes over a hit line
G['shaperush'] = ('lime', f'<circle cx="38" cy="38" r="11" fill="{W}" {S4}/><path d="M60 26l12 22H48z" fill="{PAL["orange"]}" {S4}/><rect x="74" y="50" width="20" height="20" rx="3" fill="{W}" {S4}/><path d="M22 88h76" {S}/>')
# 34 Dream Analyser: moon and stars
G['dreamanalyser'] = ('blue', f'<path d="M70 26a32 32 0 1 0 24 48 26 26 0 1 1-24-48z" fill="{PAL["yellow"]}" {S}/><path d="M86 34l2 6 6 2-6 2-2 6-2-6-6-2 6-2z" fill="{W}" {S4}/>')
# 35 Shape Recall: card with dashed shapes
G['shaperecall'] = ('yellow', f'<rect x="28" y="24" width="64" height="74" rx="8" fill="{W}" {S}/><circle cx="48" cy="50" r="10" fill="none" {S4} stroke-dasharray="4 7"/><path d="M72 40l10 18H62z" fill="none" {S4} stroke-dasharray="4 7"/><rect x="50" y="68" width="20" height="18" fill="none" {S4} stroke-dasharray="4 7"/>')
# 36 Update Required: download arrow stuck at 99%
G['updaterequired'] = ('sky', f'<path d="M60 22v34M46 44l14 14 14-14" fill="none" {S}/><rect x="24" y="70" width="72" height="18" rx="9" fill="{W}" {S4}/><rect x="28" y="74" width="58" height="10" rx="5" fill="{PAL["orange"]}"/>')
# Tareeq: steering wheel with a speech bubble
G['tareeq'] = ('mint', f'<circle cx="52" cy="68" r="26" fill="{W}" {S}/><circle cx="52" cy="68" r="7" fill="{INK}"/><path d="M28 64h17M59 64h17M52 75v18" {S4}/><path d="M66 24h28a6 6 0 0 1 6 6v14a6 6 0 0 1-6 6H82l-8 8v-8h-8a6 6 0 0 1-6-6V30a6 6 0 0 1 6-6z" fill="{PAL["orange"]}" {S4}/>')
# MalSpace: 2005 profile page window
G['malspace'] = ('blue', f'<rect x="22" y="26" width="76" height="66" rx="6" fill="{W}" {S}/><path d="M22 40h76" {S4}/><circle cx="30" cy="33" r="2.5" fill="{INK}"/><circle cx="38" cy="33" r="2.5" fill="{INK}"/><rect x="30" y="48" width="24" height="24" rx="3" fill="{PAL["orange"]}" {S4}/><path d="M62 52h26M62 62h20M30 82h58" {S4}/>')
# 37 Classic Joysticks 3D: joystick
G['classicjoysticks3d'] = ('orange', f'<path d="M28 76h64l-4 18H32z" fill="{INK}"/><rect x="26" y="70" width="68" height="14" rx="5" fill="{W}" {S4}/><path d="M60 70V40" {S}/><circle cx="60" cy="34" r="11" fill="{PAL["yellow"]}" {S4}/><circle cx="82" cy="66" r="5" fill="{PAL["orange"]}" {S4}/>')

# 40 malgordon.com rebuild: browser window with a grid of product tiles and a launch arrow
G['malgordon-rebuild'] = ('lime', f'<rect x="22" y="26" width="76" height="68" rx="8" fill="{W}" {S4}/><path d="M22 42h76" {S4}/><circle cx="31" cy="34" r="3" fill="{INK}"/><circle cx="41" cy="34" r="3" fill="{INK}"/><rect x="31" y="51" width="16" height="14" rx="3" fill="{PAL["orange"]}" {S4}/><rect x="52" y="51" width="16" height="14" rx="3" fill="{PAL["blue"]}" {S4}/><rect x="73" y="51" width="16" height="14" rx="3" fill="{PAL["pink"]}" {S4}/><rect x="31" y="71" width="16" height="14" rx="3" fill="{PAL["yellow"]}" {S4}/><rect x="52" y="71" width="16" height="14" rx="3" fill="{PAL["sky"]}" {S4}/><rect x="73" y="71" width="16" height="14" rx="3" fill="{PAL["orange"]}" {S4}/>')

# 41 Handbrake Hero: rally car sliding through a hairpin with a checkered flag
G['handbrakehero'] = ('yellow', f'<path d="M30 96c0-30 12-46 30-46s30-16 30-30" fill="none" {S} stroke-dasharray="2 12"/><g transform="rotate(-20 56 70)"><path d="M32 74l6-14h32l8 14z" fill="{PAL["orange"]}" {S4}/><rect x="26" y="72" width="60" height="14" rx="5" fill="{W}" {S4}/><circle cx="40" cy="88" r="7" fill="{INK}"/><circle cx="72" cy="88" r="7" fill="{INK}"/></g><path d="M84 22v28" {S4}/><rect x="84" y="22" width="18" height="12" fill="{W}" {S4}/><rect x="84" y="22" width="9" height="6" fill="{INK}"/><rect x="93" y="28" width="9" height="6" fill="{INK}"/>')
# 42 PopCard: open card with a pop-up star
G['popcard'] = ('pink', f'<path d="M18 86l42-14 42 14-42 14z" fill="{W}" {S4}/><path d="M60 72v28" {S4}/><path d="M44 80V56h32v24" fill="{PAL["sky"]}" {S4}/><path d="M60 22l6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2z" fill="{PAL["yellow"]}" {S4}/>')
# 43 Doodle Duel: sketchpad with a doodled house and a pencil
G['doodleduel'] = ('lime', f'<rect x="20" y="24" width="64" height="76" rx="6" fill="{W}" {S4}/><path d="M30 24v-6M44 24v-6M58 24v-6M72 24v-6" {S4}/><path d="M34 82V62l18-14 18 14v20z" fill="none" {S}/><path d="M48 82v-10h8v10" fill="none" {S4}/><g transform="rotate(35 88 70)"><rect x="80" y="40" width="16" height="50" fill="{PAL["orange"]}" {S4}/><path d="M80 90l8 14 8-14z" fill="{PAL["yellow"]}" {S4}/><path d="M86 100l2 4 2-4" fill="{INK}"/></g>')

# 44 Tilt Rally: isometric toy rally car on a hairpin road with a checkpoint flag
G['tiltrally'] = ('mint', f'<path d="M24 92c20 0 40-8 40-22s-28-12-28-28 24-20 52-20" fill="none" stroke="{PAL["yellow"]}" stroke-width="16" stroke-linecap="round"/><path d="M24 92c20 0 40-8 40-22s-28-12-28-28 24-20 52-20" fill="none" {S4} stroke-dasharray="3 9"/><g transform="rotate(-25 66 72)"><rect x="48" y="62" width="38" height="18" rx="5" fill="{PAL["orange"]}" {S4}/><path d="M56 62l4-8h16l4 8" fill="{W}" {S4}/><circle cx="57" cy="82" r="5" fill="{INK}"/><circle cx="79" cy="82" r="5" fill="{INK}"/></g><path d="M92 46V20" {S4}/><path d="M92 20h14v10H92z" fill="{W}" {S4}/><path d="M92 20h7v5h-7zM99 25h7v5h-7z" fill="{INK}"/>')

# 45 Sugar Brick Road: open mouth with teeth eating a pink sugar brick off a conveyor
G['sugarbrickroad'] = ('pink', f'<rect x="14" y="88" width="92" height="12" rx="6" fill="{W}" {S4}/><circle cx="26" cy="94" r="3" fill="{INK}"/><circle cx="46" cy="94" r="3" fill="{INK}"/><circle cx="66" cy="94" r="3" fill="{INK}"/><circle cx="86" cy="94" r="3" fill="{INK}"/><rect x="18" y="64" width="30" height="22" rx="4" fill="{PAL["yellow"]}" {S4}/><path d="M25 71h6M37 71h4M30 79h6" {S4}/><path d="M76 50L52 38A28 28 0 1 1 52 62Z" fill="{PAL["orange"]}" {S4}/><path d="M56 41l4 6 4-4M56 59l4-6 4 4" fill="{W}" {S4}/><circle cx="82" cy="34" r="4" fill="{INK}"/>')
G['tablahero'] = ('orange', f'<ellipse cx="60" cy="32" rx="26" ry="8" fill="{W}" {S4}/><path d="M34 32c0 18 16 26 20 34l-6 26h24l-6-26c4-8 20-16 20-34" fill="{PAL["yellow"]}" {S4}/><path d="M40 46h40M50 66h20" {S4}/><path d="M48 92h24" {S4}/><circle cx="86" cy="20" r="5" fill="{INK}"/><path d="M91 20V8l8 3" {S4}/>')
# 47 Bellhop: golden bell on top of an isometric floating cube, with a small swallow
G['bellhop'] = ('sky', f'<path d="M60 58l34 16v24L60 114 26 98V74z" fill="{W}" {S4}/><path d="M26 74l34 16 34-16M60 90v24" {S4}/><path d="M60 58l34 16-34 16-34-16z" fill="{PAL["lime"]}" {S4}/><path d="M60 22c-10 0-14 8-14 18v8h28v-8c0-10-4-18-14-18z" fill="{PAL["yellow"]}" {S4}/><path d="M42 48h36" {S4}/><circle cx="60" cy="54" r="4" fill="{INK}"/><path d="M60 22v-6" {S4}/><path d="M84 28l8 4 8-6-6 10" fill="none" {S4}/>')

# 48 Sketchbound: paper rabbit beside an open sketchbook with a paper plane
G['sketchbound'] = ('yellow', f'<path d="M18 92l42 8 42-8V40l-42 8-42-8z" fill="{W}" {S4}/><path d="M60 48v52" {S4}/><path d="M30 60c6-2 14-2 20 0M70 60c6-2 14-2 20 0M30 74c6-2 14-2 20 0" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 5" stroke-linecap="round"/><path d="M74 78c0-8 6-12 10-12s8 4 8 10-4 8-9 8h-9z" fill="{W}" {S4}/><path d="M82 66l-3-16 6 2 2 14M88 66l3-14 5 4-4 12" fill="{W}" {S4}/><circle cx="87" cy="73" r="2.5" fill="{INK}"/><path d="M40 24l40 4-28 14z" fill="{PAL["sky"]}" {S4}/><path d="M52 42l4-10 24-4" fill="none" {S4}/>')
# 49 Moonpaw: black cat silhouette on a rooftop under a crescent moon, with a firefly
G['moonpaw'] = ('lilac', f'<path d="M36 18a18 18 0 1 0 14 28 14 14 0 1 1-14-28z" fill="{PAL["yellow"]}" {S4}/><path d="M14 100V84l20-12 20 12v16z" fill="{W}" {S4}/><path d="M54 100V76h52v24z" fill="{PAL["sky"]}" {S4}/><path d="M66 76c-2-10 2-18 8-20l-2-10 6 6h6l6-6-2 10c6 2 8 10 6 20z" fill="{INK}" {S4}/><path d="M92 70c8 0 10-6 8-12" fill="none" {S}/><circle cx="96" cy="36" r="5" fill="{PAL["lime"]}" {S4}/><path d="M92 26l2 4M102 28l-3 4" {S4}/>')
# 50 Sausage Sizzle Hero: tongs holding a snag over a grill
G['sausagesizzlehero'] = ('orange', f'<rect x="18" y="74" width="84" height="24" rx="6" fill="{INK}"/><path d="M28 80h64M28 92h64" stroke="{W}" stroke-width="4" stroke-linecap="round"/><path d="M30 60c0-8 6-10 12-10h36c6 0 12 2 12 10s-6 10-12 10H42c-6 0-12-2-12-10z" fill="{PAL["pink"]}" {S4}/><path d="M46 56l6 8M62 56l6 8" {S4}/><path d="M92 22L70 50M100 30L76 52" fill="none" stroke="{W}" stroke-width="10" stroke-linecap="round"/><path d="M92 22L70 50M100 30L76 52" fill="none" {S4}/>')
# 51 Brick My Cat: cat face built from a brick plate with studs
G['brickmycat'] = ('yellow', f'<path d="M26 98V44l10-20 16 16h16l16-16 10 20v54z" fill="{PAL["orange"]}" {S4}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{INK}" stroke-width="3"/>' for x in (40,60,80) for y in (86,)) + f'<rect x="38" y="54" width="12" height="12" fill="{INK}"/><rect x="70" y="54" width="12" height="12" fill="{INK}"/><path d="M54 70h12l-6 6z" fill="{INK}"/><path d="M26 74h68" {S4}/>')
# 52 How Many Drinks: drinks fridge with cans and bottles, and a count badge
G['howmanydrinks'] = ('sky', f'<rect x="24" y="16" width="56" height="88" rx="6" fill="{W}" {S4}/><path d="M24 46h56M24 76h56" {S4}/><rect x="32" y="28" width="10" height="16" rx="2" fill="{PAL["orange"]}" {S4}/><rect x="47" y="28" width="10" height="16" rx="2" fill="{PAL["lime"]}" {S4}/><rect x="62" y="28" width="10" height="16" rx="2" fill="{PAL["orange"]}" {S4}/><path d="M36 74V62l3-5v-3h4v3l3 5v12zM56 74V62l3-5v-3h4v3l3 5v12z" fill="{PAL["mint"]}" {S4}/><path d="M72 84v10" {S}/><circle cx="90" cy="34" r="18" fill="{PAL["yellow"]}" {S4}/>{txt("#",22,42,x=90)}')

# 53 Type Rush: three fanned type cards with a letter g on the front card
G['typerush'] = ('yellow', f'<g transform="translate(10.8 9) scale(.82)"><g transform="rotate(-18 36 90)"><rect x="18" y="34" width="38" height="54" rx="6" fill="{PAL["lilac"]}" {S4}/></g><g transform="rotate(18 84 90)"><rect x="64" y="34" width="38" height="54" rx="6" fill="{PAL["orange"]}" {S4}/></g><rect x="37" y="24" width="46" height="66" rx="7" fill="{W}" {S4}/><circle cx="58" cy="50" r="10" fill="none" {S}/><path d="M69 40v28c0 8-5 11-11 11-5 0-9-2-10-5" fill="none" {S}/><path d="M36 102h48" {S}/></g>')

# 54 Find Barry: Barry in his bucket hat and moustache, under a magnifying glass
G['findbarry'] = ('mint', f'<path d="M80 80l18 18" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="55" cy="56" r="35" fill="{W}" {S}/><path d="M36 84c0-9 7-14 19-14s19 5 19 14c-10 9-28 9-38 0z" fill="{PAL["blue"]}" {S4}/><circle cx="55" cy="56" r="16" fill="#F3C9A5" {S4}/><path d="M33 48c6-4 10-5 11-8l3-11h16l3 11c1 3 5 4 11 8-10 5-34 5-44 0z" fill="{PAL["yellow"]}" {S4}/><circle cx="49" cy="57" r="2.2" fill="{INK}"/><circle cx="61" cy="57" r="2.2" fill="{INK}"/><path d="M46 66c3-5 7-4 9-2 2-2 6-3 9 2-4 1-7 1-9-1-2 2-5 2-9 1z" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
# Revenue Raisers: speed sign with a camera hiding behind a bush
G['revenueraisers'] = ('sky', f'<path d="M60 60v34" {S}/><circle cx="60" cy="46" r="30" fill="{W}" {S}/><circle cx="60" cy="46" r="21" fill="none" stroke="{PAL["orange"]}" stroke-width="8"/><rect x="47" y="38" width="26" height="18" rx="3" fill="{INK}"/><path d="M54 38l3-5h6l3 5z" fill="{INK}"/><circle cx="60" cy="47" r="5" fill="{W}"/><path d="M16 104c-2-12 8-18 15-15 3-11 18-13 24-3 6-8 20-8 23 2 8-5 20 0 22 16z" fill="{PAL["lime"]}" {S4}/>')

# 56 Kestrel Strike: a jet flying over a neon canyon
G['kestrelstrike'] = ('lilac', f'<path d="M12 104l20-20 12 10 18-20 16 16 26-18v32z" fill="{PAL["orange"]}" {S4}/><path d="M8 44h12" stroke="{PAL["yellow"]}" stroke-width="8" stroke-linecap="round"/><path d="M104 44L78 38 62 16h-9l5 22-22 2-8-11h-6l3 15-3 15h6l8-11 22 2-5 22h9l16-22z" fill="{W}" {S4}/><path d="M80 44h10" stroke="{PAL["sky"]}" stroke-width="6" stroke-linecap="round"/>')

# 57 Rave Sim: mirror ball hanging over the dancefloor, with light beams
G['ravesim'] = ('lilac', f'<path d="M60 8v18" {S}/><path d="M20 104l26-40M100 104L74 64" stroke="{PAL["yellow"]}" stroke-width="10" stroke-linecap="round"/><path d="M14 104h92" {S}/><circle cx="60" cy="54" r="28" fill="{PAL["sky"]}" {S4}/><path d="M32 54h56M36 40h48M36 68h48M60 26v56" fill="none" stroke="{INK}" stroke-width="3"/><path d="M60 26c-14 8-14 48 0 56M60 26c14 8 14 48 0 56" fill="none" stroke="{INK}" stroke-width="3"/><path d="M42 36l6 4-6 4z" fill="{W}"/><circle cx="96" cy="24" r="5" fill="{PAL["pink"]}" {S4}/><circle cx="22" cy="30" r="4" fill="{PAL["lime"]}" {S4}/>')

# 58 Tiny Car Collection: a toy car on a blister card with a peg hole
G['tinycarcollection'] = ('sky', f'<rect x="24" y="14" width="72" height="92" rx="8" fill="{PAL["yellow"]}" {S4}/><path d="M50 26h20" {S}/><path d="M34 40h52" {S4}/><path d="M16 84V72c0-5 4-7 9-8l12-2 10-12h26l13 13 10 2c5 1 8 4 8 9v10z" fill="{PAL["orange"]}" {S4}/><path d="M45 63l7-7h7v7zM66 56h5l7 7H66z" fill="{W}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><circle cx="36" cy="85" r="9" fill="{W}" {S4}/><circle cx="84" cy="85" r="9" fill="{W}" {S4}/><circle cx="36" cy="85" r="2.5" fill="{INK}"/><circle cx="84" cy="85" r="2.5" fill="{INK}"/>')

# 59 Excess Baggage Calculator: two stacked suitcases on an airport scale with a dial
G['excessbaggage'] = ('yellow', f'<path d="M50 18V8h20v10" fill="none" {S4}/><rect x="34" y="18" width="52" height="24" rx="6" fill="{PAL["sky"]}" {S4}/><path d="M48 18v24M72 18v24" {S4}/><rect x="20" y="42" width="80" height="36" rx="8" fill="{PAL["orange"]}" {S4}/><path d="M40 42v36M80 42v36" {S4}/><path d="M10 84h100" {S}/><path d="M26 86h68l6 24H20z" fill="{W}" {S4}/><path d="M46 106a14 14 0 0 1 28 0M60 106l7-9" fill="none" {S4}/>')


# 60 Malcade: arcade cabinet with a lit marquee, screen, joystick and coin door
G['malcade'] = ('lilac', f'<path d="M34 12h52v24l-6 6v18l10 12v36H30V72l10-12V42l-6-6z" fill="{PAL["orange"]}" {S4}/><rect x="34" y="12" width="52" height="16" rx="3" fill="{PAL["yellow"]}" {S4}/><path d="M46 20h28" {S4}/><rect x="44" y="34" width="32" height="24" rx="3" fill="{PAL["sky"]}" {S4}/><path d="M56 40l10 6-10 6z" fill="{INK}"/><path d="M40 60h40l10 14H30z" fill="{W}" {S4}/><path d="M50 69V59" {S4}/><circle cx="50" cy="57" r="5" fill="{PAL["pink"]}" {S4}/><circle cx="68" cy="67" r="3.5" fill="{INK}"/><rect x="50" y="83" width="20" height="17" rx="2" fill="{PAL["lime"]}" {S4}/><path d="M60 88v6" {S4}/>')


# 61 Freo Hunt: Ferris wheel under a magnifying glass
G['freohunt'] = ('mint', f'<path d="M78 78l22 22" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M80 80l19 19" stroke="{PAL["orange"]}" stroke-width="7" stroke-linecap="round"/><circle cx="54" cy="54" r="36" fill="{W}" {S}/><path d="M54 54L42 80M54 54l12 26" {S4}/><circle cx="54" cy="50" r="19" fill="none" {S4}/><path d="M54 31v38M35 50h38" stroke="{INK}" stroke-width="3"/><circle cx="54" cy="31" r="5.5" fill="{PAL["yellow"]}" stroke="{INK}" stroke-width="3"/><circle cx="73" cy="50" r="5.5" fill="{PAL["pink"]}" stroke="{INK}" stroke-width="3"/><circle cx="35" cy="50" r="5.5" fill="{PAL["sky"]}" stroke="{INK}" stroke-width="3"/><circle cx="54" cy="50" r="4" fill="{PAL["orange"]}" stroke="{INK}" stroke-width="3"/>')


# 62-64 Malcade versions: the simulator's subject on an arcade screen, with a stick and buttons below
def cab(marquee, screen, body):
    return (f'<rect x="24" y="14" width="72" height="15" rx="4" fill="{PAL[marquee]}" {S4}/><path d="M40 21.5h40" {S4}/>'
            f'<rect x="24" y="29" width="72" height="48" rx="4" fill="{PAL[screen]}" {S4}/>{body}'
            f'<path d="M24 82h72l8 22H16z" fill="{W}" {S4}/><path d="M42 94V84" {S4}/><circle cx="42" cy="82" r="6" fill="{PAL["orange"]}" {S4}/>'
            f'<circle cx="68" cy="93" r="4.5" fill="{PAL["orange"]}" stroke="{INK}" stroke-width="3"/><circle cx="83" cy="93" r="4.5" fill="{PAL["yellow"]}" stroke="{INK}" stroke-width="3"/>')


# 62 RAN Air Wing Arcade: jet leaving a carrier deck
G['ranairwingarcade'] = ('mint', cab('yellow', 'sky', f'<path d="M30 64h46l-6 9H36z" fill="#8A8F98" {S4}/><path d="M54 54l22-16c4-3 9-3 11-1 0 3-3 7-7 9L60 58z" fill="{W}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M68 46l-10-3-4 4 7 4" fill="{PAL["yellow"]}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'))
# 63 Fly Kai Tak Arcade: checkerboard and a ring to fly through
G['flykaitakarcade'] = ('pink', cab('lime', 'sky', f'<rect x="31" y="41" width="24" height="24" fill="{W}" {S4}/><path d="M31 41h8v8h-8zM47 41h8v8h-8zM39 49h8v8h-8zM31 57h8v8h-8zM47 57h8v8h-8z" fill="{PAL["orange"]}"/><rect x="31" y="41" width="24" height="24" fill="none" {S4}/><circle cx="76" cy="53" r="13" fill="none" stroke="{INK}" stroke-width="8"/><circle cx="76" cy="53" r="13" fill="none" stroke="{PAL["yellow"]}" stroke-width="3"/><path d="M66 55h20M76 50v8" {S4}/>'))
# 64 Hornet Bay Arcade: twin-tail jet in a missile lock
G['hornetbayarcade'] = ('yellow', cab('pink', 'blue', f'<path d="M38 43v-6h8M82 43v-6h-8M38 63v6h8M82 63v6h-8" fill="none" stroke="{PAL["orange"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 37l4 13 13 8v4l-13-3-1 7 5 4v2H52v-2l5-4-1-7-13 3v-4l13-8z" fill="{W}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'))
# 65 Crossfader Hero Arcade: a note running down its lane to a record, with the crossfader below
G['crossfaderheroarcade'] = ('sky', f'<path d="M48 12h24l26 68H22z" fill="{PAL["orange"]}" {S4}/><ellipse cx="60" cy="27" rx="9" ry="5" fill="{W}" {S4}/><ellipse cx="60" cy="63" rx="40" ry="21" fill="{INK}"/><ellipse cx="60" cy="63" rx="29" ry="14" fill="none" stroke="#5A5A5A" stroke-width="2"/><ellipse cx="60" cy="63" rx="16" ry="8" fill="{PAL["yellow"]}"/><ellipse cx="60" cy="63" rx="3.5" ry="2" fill="{INK}"/><path d="M22 99h76" {S}/><rect x="66" y="88" width="17" height="22" rx="4" fill="{W}" {S4}/><path d="M74.5 94v10" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')


def main(out):
    os.makedirs(out, exist_ok=True)
    try:
        import cairosvg
    except ImportError:
        cairosvg = None
    for slug, (col, body) in G.items():
        svg = tile(PAL[col], body)
        with open(os.path.join(out, f'{slug}.svg'), 'w') as f:
            f.write(svg)
        if cairosvg:
            cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out, f'{slug}.png'), output_width=256, output_height=256)
    print(len(G), 'icons written to', out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'icons'))
