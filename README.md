# ASUS ZenPad S 8.0 — Legacy Android Refurbishment

**A device-specific case study in firmware preservation, reversible Android optimization, fault isolation and evidence-based change management.**

![Status](https://img.shields.io/badge/status-accepted%20with%20limitations-216e39) ![Device](https://img.shields.io/badge/device-Z580CA-475569) ![Android](https://img.shields.io/badge/Android-6.0.1-475569)

**Completed:** December 13, 2026 · Independent homelab / personal engineering project

## Overview

I refurbished an aging ASUS ZenPad S 8.0 to make it more responsive while retaining working hardware features. My initial objective was to install a lightweight replacement Android ROM. After evaluating the platform, bootloader, firmware and recovery environment, I chose a reversible stock-ROM optimization instead of an unverified firmware flash.

The resulting configuration passed all 26 manual hardware and functional checks, retained root access and SELinux enforcement, and survived reboot verification. I preserved the original firmware, device-specific partitions, rollback records and diagnostic evidence in two hash-verified local archives.

> **Scope:** This is a completed case study, not a custom ROM, a flashable firmware package or a universal debloat guide. Android 6.0.1 with a June 2017 security patch remains unsuitable for sensitive or security-critical use.

## Results at a glance

| Metric | Before | After | Observed change |
|---|---:|---:|---:|
| Android-reported free/reclaimable RAM | 2,470.71 MiB | 2,752.43 MiB | **+281.72 MiB (+11.40%)** |
| Android-reported used RAM | 1,312.58 MiB | 1,078.12 MiB | **−234.47 MiB (−17.86%)** |
| Sampled CPU utilization | 3.2% | 2.03% mean | −1.17 percentage points |
| Enabled system packages | 147 | 125 | 22 disabled |
| Animation scales | Default / unset | 0.5× | Shorter UI transitions |
| Swap utilization | 0 MiB | 0 MiB | Unchanged |

- **26/26** manual hardware and functional checks passed.
- **22/22** disabled package states and **3/3** animation settings persisted after reboot.
- **186/186** selected backup files matched in size and SHA-256 across two local copies (7.444 GiB per selected file set).
- No firmware partitions were flashed during optimization; no application data was deliberately cleared.

The final RAM and CPU values are means of three USB-powered, screen-on idle samples. The original baseline is a single snapshot taken under not fully matched conditions. These are indicative resource measurements, not proof of faster CPU throughput, battery-life improvements or a causal effect for each package. See [benchmark methodology](docs/benchmarks.md) and [raw numeric data](data/benchmark.csv).

## Device and environment

| Item | Configuration |
|---|---|
| Retail model | ASUS ZenPad S 8.0 Z580CA-C1-BK |
| Android identifiers | P01MA / P01M_3 |
| Processor | Intel Atom Z3580, quad core |
| Architecture | x86 Android userspace (32-bit); 64-bit-capable CPU |
| Storage | 64 GB nominal eMMC; 128 GB microSD |
| Memory | 4 GB nominal |
| Firmware | WW-5.6.0.0 / MMB29P.WW_P01M-V5.6.0-20170608 |
| OS / patch | Android 6.0.1 / 2017-06-01 |
| Bootloader | Unlocked (verified in Droidboot) |
| Root / SELinux | Existing Magisk 15.3 / Enforcing |
| Tools | Windows PowerShell, ADB, Linux Fastboot, BusyBox, SHA-256 |

## Why I did not install a different ROM

The unlocked bootloader was not the limiting factor. This device has a legacy Intel x86 platform and a pre-Treble partition layout; standard Treble GSIs are not a supported migration path. I did not establish a verified compatible device-specific ROM and functional recovery path. Recovery boot returned to Android, Windows could not bind a suitable Droidboot driver, and the firmware contains Intel-specific low-level components. Linux Fastboot restored bootloader communication, but did not resolve the recovery or ROM availability problems.

I reconstructed and validated stock system and recovery images rather than experiment with low-level firmware. A custom ROM was not proven impossible; **a safe, verified installation and recovery path was not established in this project.** See [technical case study](docs/case-study.md).

## Engineering workflow

```mermaid
flowchart TD
    A[Identify hardware, ABI and firmware] --> B[Preserve partitions and original configuration]
    B --> C[Verify bootloader access and stock recovery resources]
    C --> D{Verified compatible ROM and recovery path?}
    D -->|Not established| E[Retain stock firmware]
    D -->|Required for future ROM migration| F[Separate migration evaluation]
    E --> G[Disable optional packages in small batches]
    G --> H[Verify live state, disk state and reboot persistence]
    H --> I{Acceptance checks pass?}
    I -->|No| J[Re-enable affected packages and verify]
    J --> G
    I -->|Yes| K[Optimize animation settings]
    K --> L[Hardware checks and idle measurements]
    L --> M[Export rollback records and hash-verify archive]
```

## What this project demonstrates

- Android/Linux platform and partition inspection, ABI compatibility analysis and recovery risk assessment.
- Cross-platform USB troubleshooting: Linux Fastboot workaround for a Windows driver failure.
- Binary-safe partition acquisition, stock image reconstruction and integrity verification.
- Controlled package changes, persistence checks and a tested recovery-of-function rollback on an early batch.
- Isolation of a pre-existing ART compiler crash by comparing behavior across enabled and disabled states.
- Operational acceptance criteria, benchmark interpretation, evidence preservation and documented limitations.

## Repository guide

| Resource | Purpose |
|---|---|
| [Technical case study](docs/case-study.md) | Decisions, investigation and implementation |
| [Validation and issue register](docs/validation.md) | Test matrix, acceptance boundaries and residual risks |
| [Benchmark methodology](docs/benchmarks.md) | Raw measurements, statistical interpretation and limitations |
| [Package inventory](data/packages.csv) | The 22 changes, original states and batch assignments |
| [Benchmark data](data/benchmark.csv) | Sanitized baseline and final measurements |
| [Rollback and archive guidance](docs/rollback-and-backup.md) | Maintenance procedure and preservation scope |
| [Benchmark analysis script](scripts/summarize_benchmarks.py) | Reproduce summary statistics using Python's standard library |

## Known limitations

The pre-existing `dex2oat` compiler fault remains unresolved. The working Android environment is not evidence of a functional recovery environment. Google Play Store and Play Services were intentionally disabled, reducing app compatibility; dependency warnings were observed but no user-facing regression in the tested functions. New APK installation, comprehensive online app compatibility, firmware restoration, full userdata backup, battery endurance and long-term stability were not established.

Both verified archive copies reside on one computer; they are not independent disaster-recovery copies. Proprietary firmware, raw partition images, identifiers, full logs and private configuration are intentionally excluded from this public repository.

## Project status

**Accepted with documented limitations — December 13, 2026.** Part of a personal legacy tablet refurbishment effort. This repository documents the ASUS device only.
