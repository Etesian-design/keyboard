# Etesian Keyboard

A keyboard for Android in the look of the Nokia N9's. It installs on any phone with Android 13 or later.

It is [HeliBoard](https://github.com/HeliBorg/HeliBoard) with Etesian's changes on top. This repository holds those
changes as patches, and the build that fetches HeliBoard, applies them and makes the app. It holds no copy of
HeliBoard. Etesian Keyboard is not made or supported by the HeliBoard project: please report problems here.

## Features

- The N9's keys: dark, lit from above, with small letters until you press shift
- Greek, English and many more languages, with word suggestions and a globe key to switch
- A clipboard history, with pinned clips
- Emoji, symbols, number pad, cursor keys, one-handed and split keyboard
- HeliBoard's other styles and colours, if you prefer one of them
- No internet permission: what you type stays on the phone

## What Etesian changes

- The N9 style, which the keyboard starts with
- Key clicks are on, and the globe key shows when you use more than one language. Small hint letters on the keys are off.
  All of these are in the settings.
- On Etesian phones, keys also click when released
- The app's name and icon, and the look of its settings
- Nineteen themes: the N9's, light, dark, AMOLED black, glass, colours of the islands, and five live ones that move
  while the keyboard is open. A theme of its own can be set for dark mode.

## Using it

- Download the latest `EtesianKeyboard-<version>.apk` from
  [Releases](https://github.com/Etesian-design/keyboard/releases) and open it. Each release lists the APK's SHA-256.
- Open the app. It shows you how to turn the keyboard on and choose it.

## Building

You need a JDK (21), the Android SDK with NDK 28.2.13676358, and git.

```
tools/fetch.sh                      # HeliBoard at the commit of upstream.lock, patched, into work/
./gradlew :app:assembleDebug        # app/build/outputs/apk/debug/
```

## Changing the app

Run `tools/fetch.sh`, change the files in `work/heliboard`, and save the change as a patch:
`tools/regen.sh heliboard <number>-<name>.patch`. A new file name makes a new patch. `tools/fetch.sh` puts `work/` back
to upstream plus the patches each time it runs: a change that is not in a patch is lost.

To move to a newer HeliBoard, change the commit in `upstream.lock` and run `tools/fetch.sh`. It stops at the first
patch that no longer applies.

## Commits

[Conventional Commits](https://www.conventionalcommits.org), checked by a git hook after `npm install` and by CI.
`feat` and `fix` commits make a release.

## Licence

The app is GPL-3.0-only, as HeliBoard is, and so are the patches. The build and scripts are AGPL-3.0-only with
additional terms. See `LICENSE`, `ADDITIONAL-TERMS.md`, `NOTICE` and `TRADEMARKS.md`.
