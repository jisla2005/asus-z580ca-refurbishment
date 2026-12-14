# Technical case study

[Return to README](../README.md)

## 1. Objective and constraints

The objective was to extend the useful life of an older tablet by reducing background overhead and preserving hardware functionality. The initial plan was to evaluate a lightweight Android replacement ROM. The acceptance boundary was a reliable, reversible configuration, not the newest Android version at any cost.

## 2. Platform and recovery investigation

The Z580CA uses an Intel Atom Z3580 (Moorefield) platform. Although the processor supports 64-bit execution, its installed Android runtime and primary application ABI are 32-bit x86. The device uses a legacy physical partition layout with separate system, boot, recovery and fastboot partitions; it is not a Treble device and does not have the dynamic super partition used by newer devices.

The bootloader was verified unlocked. Windows failed to bind a driver for the Intel Droidboot interface even after an Intel Android USB driver installation attempt. On a Linux host, Fastboot enumerated the device, returned the platform and partition-size variables, and successfully rebooted to Android. No bootloader or low-level firmware was flashed.

Recovery boot attempts briefly showed an Android warning screen and returned to the normal OS. Historical logs showed a previous TWRP 3.2.1 environment, but that evidence did not establish that the current recovery was functional or that a custom ROM had been installed. Inspection of the current recovery ramdisk identified a stock-derived ASUS recovery configuration. No compatible, verified replacement recovery image was established during this investigation.

These findings led to a no-flash decision. A supported custom ROM needs a device-specific kernel, vendor and hardware support, appropriate partition handling and a verified recovery route. Generic ARM/ARM64 ROMs and standard Treble GSIs were not suitable substitutes. This was a project-specific risk decision, not proof that no custom build could ever be developed.

## 3. Preservation before change

- Re-established access to the existing Magisk 15.3 root environment using its matching legacy manager; SELinux remained Enforcing.
- Inspected the eMMC partition layout and acquired 5 current firmware partition images plus 8 device-specific partition images using a binary-safe host capture method.
- Verified acquired partition image sizes and SHA-256 hashes against device-side measurements before and after capture. Live writable partitions were not an atomic offline snapshot.
- Preserved the official ASUS firmware package and reconstructed a stock system image from the block OTA payload. Both updater-defined SHA-1 range checks matched.
- Reconstructed stock recovery using the stock boot image, recovery patch and recovery resources. The resulting image matched the expected 14,533,772-byte size and ASUS recovery script SHA-1. No partition was written by the reconstruction.
- Compared the current and reconstructed recovery kernel and compressed ramdisk; these components matched. The cause of the recovery boot failure was not established.

The reconstruction checks validate the selected image content, not a successful recovery boot or full restoration procedure. The original firmware package and recovery materials remain in private archives.

## 4. Fault isolation and rollback validation

Early reboot testing exposed a recurring native `dex2oat` segmentation fault. Historical tombstones indicated ART failures before optimization; a controlled rollback restored the first four packages and reproduced the same fault signature after reboot. Re-deployment also reproduced it. Therefore the first debloat batch was not necessary for the fault to occur. This does not identify the underlying compiler defect or rule out every package-related interaction.

Sanitized signature:

```text
SIGSEGV (11), fault address 0x0
Executable: /system/bin/dex2oat
#00 libart-compiler.so 003efc96 LocationSummary::LocationSummary
#01 libart-compiler.so 0034d938 LocationsBuilderX86::VisitPhi
```

An early rollback appeared successful in live package state but did not survive an immediate reboot. A subsequent test added a 30-second settling interval, filesystem sync and verification of both live and on-disk package restrictions. The four packages then remained enabled after reboot. Re-deployment also persisted. The mitigation was verified; the original persistence failure's exact cause was not proven.

A later preflight rejected default-state packages with no explicit XML restriction entry. Deployment nevertheless ran, so the original Batch 02B CSV had to be reconstructed from preserved terminal output. The individual pre-change dumps for that batch were not recreated. Subsequent batches combined preflight, backup and deployment in one guarded block and accepted absent XML entries only when the effective original state was default and the package was enabled.

## 5. Implementation and change gates

| Batch | Scope | Newly disabled |
|---|---|---:|
| 01 | Promotional/demo applications and feedback | 4 |
| 02A | Hangouts | 1 |
| 02B | Optional ASUS launchers, widgets and log uploader | 5 |
| 03A | Google Search, YouTube, Music, Movies, Maps | 5 |
| 03B | Gmail, Calendar, Photos, Drive, Feedback | 5 |
| 04A | Play Store | 1 |
| 04B | Play Services | 1 |
| 04C | Evaluate remaining Google dependencies; retain them | 0 |
| 05 | Three global animation scales set to 0.5 | 0 |

Each completed package batch was verified against the expected cumulative disabled inventory and checked after reboot. Root access, SELinux and relevant user-facing functions were checked during acceptance. The complete [package inventory](../data/packages.csv) records the actual changes. Play Store and Play Services were tested separately because their loss can affect licensing, push notifications, account services and app APIs.

The stock ASUS launcher, keyboard, hardware and system services, WebView, package installer, accessibility and remaining Google account/framework components were retained. No kernel/CPU governor, ART compiler or ZRAM tuning was performed.

## 6. Outcome

The final configuration passed 26/26 manual acceptance checks and persisted all 22 package changes and all three animation settings after reboot. The 3-sample screen-on idle benchmark showed a mean 281.72 MiB increase in free/reclaimable RAM and a mean 234.47 MiB reduction in used RAM relative to the original snapshot. The verified archive contained 186 selected files totaling 7.444 GiB. See [validation](validation.md), [benchmarks](benchmarks.md) and [backup scope](rollback-and-backup.md).

## 7. Lessons learned

- A bootloader unlock is only one prerequisite; recovery availability and hardware compatibility determine whether a migration is defensible.
- Validate persistence, not just command success. Read live and on-disk state before rebooting.
- Failed preflight gates must block subsequent changes; keep original evidence even when a mitigation is successful.
- A crash that reproduces after rollback should not automatically be attributed to the last change.
- Measure repeated samples and preserve methodology; avoid interpreting reduced PSS or RAM usage as an equivalent speed increase.
- Hash-matched copies improve integrity confidence but are not proof of restore capability or independent disaster recovery.
