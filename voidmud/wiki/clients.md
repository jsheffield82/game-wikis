---
title: "Clients"
source: "https://www.voidmud.com/wiki/clients.html"
retrieved: "2026-07-27"
---

Getting Started

# Clients

In-game equivalent: `help clients`

SUPPORTED CLIENTS AND PLUGINS

Beyond the Void can be played from a desktop, phone, tablet, or web browser. The game is heavily map-based, so its client plugins add a dedicated map and integrated game information. Screen-reader support is available separately through the game's optional `brief` mode.

Connection:

```
  Host: voidmud.com
  Port: 2201
```

CHOOSING A CLIENT

MudForge:

```
  The easiest choice for most new players, mobile devices, web play, and
  computers where you do not want to install a traditional MUD client.
```

Mudlet:

```
  A full-featured desktop client for Windows, macOS, and Linux. Choose this if
  you want extensive triggers, aliases, scripting, mapping, and customization.
  Mudlet also has the best officially documented desktop screen-reader tools.
```

MUSHclient:

```
  A mature Windows client. It is a good fit for players who already have a
  MUSHclient configuration, triggers, aliases, or speech plugins.
```

QMud:

```
  A modern, cross-platform MUSHclient-compatible alternative for Windows,
  macOS, and Linux.
```

```
MUDFORGE: WEB, MOBILE, AND DESKTOP
```

Play directly:

```
  https://play.mudvault.org/?host=voidmud.com&port=2201
```

Beyond the Void plugin:

```
  https://www.voidmud.com/VoidMUD-mudvault.lua
```

Setup:

```
  1. Open the direct play link or install MudForge.
  2. Create or open the Beyond the Void connection.
  3. Install or import VoidMUD-mudvault.lua if it is not already active.
  4. Connect to voidmud.com port 2201.
```

MudForge is available through a web browser and on major desktop platforms. An iOS app is available; Android players can use the web client even when a native application is unavailable.

```
MUDLET: FULL DESKTOP CLIENT
```

Download:

```
  https://www.mudlet.org/
```

Beyond the Void package:

```
  https://www.voidmud.com/VoidMUD.mpackage
```

Setup:

```
  1. Install the newest Mudlet release.
  2. Create a profile for voidmud.com, port 2201.
  3. Connect. Mudlet should offer the Beyond the Void package automatically.
  4. If it does not, download and install VoidMUD.mpackage manually.
```

```
MUSHCLIENT: WINDOWS
```

Client:

```
  https://www.gammon.com.au/mushclient/
```

Beyond the Void plugin:

```
  https://www.voidmud.com/VoidMUD.xml
```

Setup:

```
  1. Create a world for voidmud.com, port 2201.
  2. Open MUSHclient's plugin manager.
  3. Install VoidMUD.xml.
  4. Connect to the world.
```

```
QMUD: CROSS-PLATFORM DESKTOP
```

Website:

```
  https://www.qmud.dev/
```

Beyond the Void plugin:

```
  https://www.voidmud.com/VoidMUD-qmud.xml
```

Setup:

```
  1. Create a connection for voidmud.com, port 2201.
  2. Import or install VoidMUD-qmud.xml through QMud's plugin interface.
  3. Connect to the game.
```

OPTIONAL SCREEN-READER SUPPORT

Beyond the Void is not exclusively a screen-reader game. It provides an optional server-side mode that removes visual and repetitive output so players using speech or braille can experience the same EverQuest-like world reliably.

After entering the game, type:

```
  brief on
```

Brief mode:

* Hides the visual mini-map.
* Suppresses the repetitive status prompt.
* Reduces repeated room and running output.
* Rewrites target, tracking, inventory, merchant, spell, discipline, help,

```
    and who lists as cleaner spoken text instead of relying on color or tables.
```

Useful commands in brief mode:

```
  brief on       Enable screen-reader-friendly output.
  brief off      Restore the visual map and normal prompt.
  hp             Speak health, mana, endurance, and status.
  look           Refresh the room and nearby targets.
  target         Check your current target.
  effects        Review active buffs and debuffs.
  inventory      Review equipment, loose inventory, and bags.
  last <channel> Review recent channel messages.
```

Brief mode is saved on the character. It does not need to be enabled again on every login.

SCREEN READERS ON DESKTOP

Mudlet has the strongest documented screen-reader workflow among the supported desktop clients.

Mudlet setup:

```
  1. Complete the normal Mudlet installation above.
  2. In Mudlet's command line, enter: mudlet access on
  3. Optionally enter: mudlet access reader
  4. Log into Beyond the Void and enter: brief on
```

Recommended Mudlet accessibility settings:

* Use Ctrl+Tab or F6 to switch between command input and output review.
* Enable announcing incoming text in Accessibility or Special Options.
* Hide blank lines or replace them with spaces if they repeat speech.
* Automatically clear the input line after sending a command.
* Hide sent text if each command is spoken twice.

Operating-system recommendations:

* Windows: NVDA is the strongest free option; Narrator also works. Mudlet

```
    documents output-window limitations with JAWS, so NVDA or Narrator is the
    better starting point for a new setup.
```

* macOS: use VoiceOver. `mudlet access reader` may improve queued speech.
* Linux: use Orca. Reader can [help if bursts of output skip lines](#).

Official Mudlet screen-reader guide:

```
  https://wiki.mudlet.org/w/Manual:Screen_Readers
```

MUSHclient remains supported for players who already have an accessible speech plugin or configuration. QMud accessibility is evolving, so Mudlet is the more documented first choice for a new desktop screen-reader setup.

SCREEN READERS ON MOBILE

MudForge is the practical supported mobile option:

* iPhone or iPad: use the MudForge iOS app or web client with VoiceOver.
* Android: use the MudForge web client in Chrome with TalkBack.

MudForge screen-reader setup:

```
  1. Open Settings. On desktop, Alt+Enter opens settings.
  2. Open Audio and enable Screen Reader Mode.
  3. Install the Beyond the Void plugin if needed.
  4. Connect, log in, and enter: brief on
```

Use normal VoiceOver or TalkBack gestures to move between command input, game output, and controls. Brief mode removes the game's visual map output and reduces repeated text, but it does not replace the device's screen reader.

ACCESSIBILITY TROUBLESHOOTING

If speech is duplicated:

```
  Disable either the client's direct text announcement or its optional Reader
  or TTS package so only one system speaks incoming lines.
```

If text is skipped during combat:

```
  Enable brief mode, reduce client-side speech verbosity, and use the client's
  output-review cursor to review recent lines.
```

First accessibility test:

```
  Enter `brief on`, then try `hp`, `look`, `inventory`, and `help tutorial`.
  Adjust the client until both entering commands and reviewing output are
  comfortable before beginning combat.
```

For client installation or accessibility help, join Discord:

```
  https://discord.gg/TBK2ZzFpy8
```

Related help:

```
  help tutorial
  help commands
  help target
  help loot
  help buffs
```