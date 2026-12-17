# ScanTempo
## Scanning Skills and Performance Game

ScanTempo is an experimental application project exploring sequential visual scanning, timed selection, word recognition and performance measurement.

The project has two separate implementations:

1. **Linux desktop version** — developed in Python using Tkinter.
2. **Android version** — developed separately in Python using Kivy.

The two implementations share the underlying concept but have separate source code, interfaces and development histories.

## Linux Desktop Version

The original desktop project uses sequential visual scanning and keyboard selection.

Its initial concept involves presenting items in a continuous scanning sequence. The user presses the Space bar to select the currently highlighted item.

### Planned Features

- Sequential word and phrase scanning
- Sentence-building challenges
- Keyboard-based selection
- Adjustable scanning speed
- Score and accuracy tracking
- Timed game rounds
- Performance results
- Restart and pause controls

### Technology

- Python
- Tkinter
- Local desktop application
- Designed for offline use

### Development Status

**Early development**

The existing scanning keyboard prototype is retained in the `reference` folder as a starting point.

The desktop game is being developed separately from the Android implementation.

## Android Version

A separate Android application has been created using Python and Kivy.

It currently contains two activities:

- **Reaction Trainer** — timed word-selection rounds with performance measurements.
- **Scanner Keyboard** — scanning-based word, letter and function selection.

The Android application has experimental APK test releases. These are not yet established as stable releases, and broad device testing remains outstanding.

Android project and releases:

https://github.com/1Higgin/Android-Apps

## Android Build System

The Android application is built using a separate project:

https://github.com/1Higgin/android-apk-factory

The APK Factory provides reusable project creation and Android packaging facilities. It is not part of the Linux desktop application.

## Project Principles

- Keep applications simple and lightweight.
- Avoid unnecessary dependencies.
- Design for local operation and offline use.
- Measure actual performance rather than making unsupported claims.
- Develop and test one feature at a time.
- Keep the desktop and Android implementations distinct.

## Disclaimer

ScanTempo is an experimental recreational and performance-testing application. Its results are not medical, psychological or intelligence assessments.

## Licence

No licence has been selected yet. All rights and licensing decisions will be established before public distribution.
