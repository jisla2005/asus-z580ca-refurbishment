# Validation and issue register

[Return to README](../README.md)

Acceptance date: December 13, 2026. All results are owner-reported manual checks or derived from the recorded terminal outputs. This is not laboratory certification.

## Automated configuration checks

| Check | Result |
|---|---|
| Firmware build unchanged | PASS |
| Android boot completed | PASS |
| Root access / Magisk 15.3 | PASS |
| SELinux Enforcing | PASS |
| Installed inventory: 147 system + 1 user | PASS |
| Disabled inventory: 22; enabled inventory: 126 | PASS |
| Live and disk enabled-state flags 3/3 for each disabled package | PASS (22/22) |
| Three animation scales 0.5 after reboot | PASS (3/3) |
| Original ASUS launcher and IME retained | PASS |
| No Play Store / Play Services processes detected in final reboot capture | PASS |
| Rollback records cover all 22 affected packages | PASS |
| Backup size and SHA-256 verification | PASS (186/186) |

## Manual acceptance matrix

| Group | Check | Result |
|---|---|---|
| Display and input | Touchscreen, entire display | PASS |
| Display and input | Multitouch and pinch-to-zoom | PASS |
| Display and input | Manual brightness | PASS |
| Display and input | Automatic brightness | PASS |
| Display and input | Automatic rotation | PASS |
| Display and input | Keyboard and text input | PASS |
| Multimedia | Rear camera capture and save | PASS |
| Multimedia | Front camera capture and save | PASS |
| Multimedia | Video recording and playback | PASS |
| Multimedia | Microphone recording | PASS |
| Multimedia | Built-in speakers | PASS |
| Multimedia | Headphone output | PASS |
| Connectivity and storage | Local Wi-Fi connection | PASS |
| Connectivity and storage | Bluetooth pairing and connectivity | PASS |
| Connectivity and storage | USB charging | PASS |
| Connectivity and storage | USB data transfer and ADB | PASS |
| Connectivity and storage | Internal storage read/write | PASS |
| Connectivity and storage | MicroSD read/write | PASS |
| System and power | Home screen and application drawer | PASS |
| System and power | Settings and Quick Settings | PASS |
| System and power | Power and volume buttons | PASS |
| System and power | Sleep and wake | PASS |
| System and power | Recent apps and multitasking | PASS |
| System and power | Local APK installer opens; canceled before installation | PASS |
| System and power | Magisk Manager and root access | PASS |
| System and power | No recurring error popups or unexpected app crashes observed | PASS |

**Total: 26/26.** Actual installation of a new APK was not tested. The local connectivity checks do not establish general internet service or Google-dependent app compatibility.

## Issue register

| ID | Finding | Disposition |
|---|---|---|
| ASUS-001 | Windows Droidboot driver incompatibility | Linux Fastboot workaround verified |
| ASUS-002 | Recovery exits to Android | Unresolved; repair deferred |
| ASUS-003 | Legacy ART segmentation fault | Reproduced after rollback; accepted limitation |
| ASUS-004 | Hangouts startup / intermittent OAT permission errors | Hangouts disabled; process absent in subsequent capture; permanent resolution of OAT error unproven |
| ASUS-005 | x86 compiler feature mismatch | Documented; no compiler changes |
| ASUS-006 | Initial rollback state failed to persist | Mitigated by settle/sync/state verification; rollback retest passed |
| ASUS-007 | PowerShell session continuity | Reusable initialization helper created and verified |
| ASUS-008 | Google service dependency warnings | Three SERVICE_DISABLED warnings during final hardware testing; no associated user-facing failure reported |

The same ART crash appeared in the final acceptance reboot and post-hardware logs; the two captures refer to the same recorded event. No new crash signature was observed in the submitted crash summaries. Long-duration stability was not established.

## Residual risk / out-of-scope tests

- June 2017 Android security patch, unlocked bootloader and legacy root tooling: restricted-use device, not a trusted daily driver.
- Google-dependent apps and new APK installs not comprehensively tested.
- Functional recovery, firmware restore testing, full userdata backup and independent disaster recovery were not established.
- Battery charge and temperature were observed; battery health/capacity and endurance were not validated.
- No benchmark of application launch times, throughput or graphics performance.
