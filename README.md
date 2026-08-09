<h1 align="center">CrashSymbolicator</h1>

<p align="center">De-obfuscates an R8/ProGuard stack trace using a mapping.txt (or one archived by MappingVault), via Android's…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

De-obfuscates an R8/ProGuard stack trace using a mapping.txt (or one archived by MappingVault), via Android's `retrace` tool. Stdlib only.

## Usage

```bash
python3 crash_symbolicator.py mapping.txt crash.txt
pbpaste | python3 crash_symbolicator.py mapping.txt          # stack trace on stdin
python3 crash_symbolicator.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## About

**CrashSymbolicator** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
