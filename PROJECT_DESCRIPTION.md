# ScanTempo
## Scanning Skills and Performance Game

### Project Overview

ScanTempo is an experimental application project exploring sequential visual scanning, timed selection, word recognition and performance measurement.

There are two separate implementations:

- **Linux desktop:** Python and Tkinter.
- **Android:** Python and Kivy.

They share the underlying concept but have separate source code, interfaces and development histories.

# 1. Linux Desktop Implementation

## Project Purpose

The original desktop project explores sequential visual scanning and timed keyboard selection.

It develops from an existing Python/Tkinter scanning keyboard prototype, retaining its central interaction method while expanding it into a structured game and performance-testing environment.

## Core Concept

Items are presented sequentially on screen. The user watches the scanning sequence and presses the Space bar to select the currently highlighted item.

The concept uses words, phrases and sentences rather than relying solely on abstract shapes or symbols.

## Areas of Exploration

- Selection accuracy
- Response timing
- Visual attention
- Recognition and memory
- Decision-making
- Anticipation
- Typing and word construction
- Scanning speed and coordination

## Planned Performance Measurement

The desktop application may explore objective measurements including:

- Correct and incorrect selections
- Selection timing
- Average response time
- Task completion time
- Accuracy across rounds
- Performance changes at different scanning speeds

These measurements are intended for experimental and recreational use, not medical or intelligence assessment.

## Technical Approach

- Python
- Tkinter graphical interface
- Local, offline operation
- Lightweight architecture
- Minimal external dependencies
- Local performance records where useful

## Development Principles

1. Keep the application simple and usable.
2. Develop incrementally, testing each change.
3. Preserve the original scanning keyboard as a reference.
4. Avoid unnecessary dependencies and complexity.
5. Introduce additional game modes only when the core game works reliably.
6. Keep experimental features separate from established functionality.

## Initial Development Goal

Build a working desktop game using sequential scanning, word selection, a clear objective, scoring, a round timer and restart controls.

Future development may explore predictive word suggestions and more advanced performance analysis.

# 2. Android Implementation

## Purpose

The Android version is a separate adaptation of the ScanTempo concept, developed using Python and Kivy.

It currently contains two activities:

### Reaction Trainer

- Ten rounds.
- Each round allows up to twenty seconds.
- A target word and six choices.
- Adjustable scanning interval.
- Pause, resume and end-session controls.
- Performance measurements including correct, incorrect and missed selections, opportunities and response time.

### Scanner Keyboard

- Word, letter and function modes.
- Adjustable scanning speed.
- Pause, resume and selection controls.
- Internal Shift, Ctrl and Alt modifier states.

The Android keyboard's modifier states do not generate system-wide Android key events.

## Android Technical Details

- Python
- Kivy
- Buildozer
- Package ID: `com.scantempo.app`
- Experimental version: `0.1`
- Minimum Android API: 24
- Target Android API: 36
- Architecture: arm64-v8a
- Portrait orientation

## Android Development Status

Experimental APK test releases have been packaged.

Packaging success does not establish that the application works correctly across Android devices. Further installation, usability and compatibility testing is required before a stable release can be claimed.

## Android Project and Distribution

Source and test releases:

https://github.com/1Higgin/Android-Apps

## Android Build System

The separate reusable Android APK Factory is maintained here:

https://github.com/1Higgin/android-apk-factory

# 3. Project Separation

The Linux desktop application, Android application and Android APK Factory are distinct projects.

Changes to one implementation should not be assumed to apply automatically to another.

# 4. Disclaimer

ScanTempo is an experimental recreational and performance-testing application. Its results are not medical, psychological or intelligence assessments.

# 5. Licensing

No licence has yet been selected for either implementation. Licensing decisions must be established before public distribution.
