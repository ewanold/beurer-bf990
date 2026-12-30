# Project log

## 2026-12-30 — Restore from the web timeline

The web timeline offers its archive as a zip in the app's backup format, and Settings has a **Restore from web page** button that uses the existing import with its confirmation. Tested in the emulator with synthetic data (60 readings, empty app).

## 2026-12-30 — Zero body values

One reading had valid weight and BMI but 0 for fat, water and muscle, with another body field filled, so it was charted as real zeros. App and web timeline now treat a 0 in these values as not measured. Raw packets are unchanged; zeros already stored are ignored when charts and averages are built.

## 2026-12-30 — Optional web upload

Added a buffered upload of stored readings to the separate [web timeline](../web-app-bf990/AI/MAIN.md). The debug APK was built and tested in the emulator with synthetic data, including the database update and delayed delivery. The owner then confirmed the upload on the phone; GrapheneOS had blocked it until its Network permission was allowed. The app database moves from version 1 to 2 (one added table), so an older APK can no longer open it.

## 2026-11-19 — Selected-state buttons and accent color

Top navigation and timeline range buttons now show the selected one filled with the accent blue (white bold text) and the others light with an outline. The title, Settings card headings, and the Connect and Save user buttons use the accent color. Status messages are green when ready or done and amber while searching or connecting; errors stay red. Per-metric colors were proposed and deferred until the owner has seen this version. Debug build passed; not yet viewed on a device.

Follow-up after the owner's phone review ("looks better"): the Connect / repeat button is at the top of the Current page while there is no measurement from today or an error is shown, otherwise at the bottom. All Settings action buttons (Read scale users, Share, Save, Restore) now use the accent fill; scanned-user choices stay outlined. Debug build passed.

## 2026-11-19 — Trend line and user README

Added a dashed least-squares trend line to each Timeline chart; the axis includes its endpoints. Debug build and a numeric fit check passed; no visual check (emulator killed for lack of RAM). Rewrote the README for app users with the owner's page screenshots, moved the Linux tool documentation to LINUX_TOOLS.md, and reduced HANDOVER to the current state, moving its earlier sections verbatim to the detailed history below.

## 2026-11-14 — Healthy ranges on current-value scales

Each current-value scale now shows green over the healthy range from the official BF990 manual (rev. 2026-10-15): BMI 18.5–25; fat F 16–28 / M 11–23 %; water F 45–60 / M 50–65 %; muscle F 27–43 / M 37–57 %. Weight is green for BMI 18.5–25 at the profile height, or at a height derived from weight/BMI. Added a local per-user sex setting, used only for display and not written to the scale; when it is unset, the scales show the combined range for both sexes. The debug build passed; no visual check yet on emulator or phone.

Follow-up: the muscle and water scales now end in yellow above the healthy range (no red), because a high value there is not harmful. Debug build passed.

Follow-up: narrowed the displayed scale span to water 40–70 % and muscle 20–65 %. Healthy ranges unchanged.

## 2026-11-11 — Closing checkpoint

Owner liked the revised display. Changed current weight to one decimal place and rebuilt successfully. Updated the handover and work queue; real backup transfer and shared-key access checks remain.

## 2026-11-11 — Display ranges and update confirmation

Owner confirmed the APK update worked. Moved the requested fixed ranges to the current-value scales, reduced card padding, and gave history charts floating seven-tick axes. Debug build and synthetic axis checks passed; phone visual review remains.

## 2026-11-11 — Shared debug signing

Copied the presumed original PC debug keystore into ignored project storage, configured debug builds to use it, and verified the rebuilt APK signer matches. Phone update remains pending; SMB access permissions need checking.

## 2026-11-11 — Handover to original build PC

Prepared original-PC key recovery, certificate comparison, shared debug signing and data-preserving update steps in HANDOVER, MAIN and TODOS. Verified that checkout storage is shared while the current default debug key is local; no explicit project signing configuration exists. Recorded that backup/restore is already committed in 3186e7d. No signing key copied, configuration changed or APK rebuilt; signing mismatch remains unconfirmed.

## 2026-11-11 — APK installation investigation

Owner reports generic installation failure after building on a different PC from the last working update. Current APK passes signature verification and metadata inspection; no ADB device is connected. Recorded suspected per-PC debug signing mismatch and data-preserving confirmation/recovery steps in HANDOVER; cause remains unconfirmed.

## 2026-11-07

- Established standalone native Linux connection-proof app and focused Markdown status files.
- Investigated related-model protocol material as background; BF990 behavior was validated separately.
- Verified live BF990 / V02.13 identity, battery, and both standard feature reads. Recorded feature/private-service differences from BF600.
- Public search did not locate a BF990-specific transmission specification. Retained manufacturer and standard references; documented source ambiguities.
- Initial 60 s capture enabled 21 subscriptions but received only identity-property changes. User confirmed official profile setup had failed with Wi-Fi; local Bluetooth and private data storage were chosen.
- Validated locally supplied demographics, normalizing JSON quotes with a private backup. Implemented persisted single-user registration intent, consent, field readback, and recovery; actual BF990 setup succeeded. Activity unchanged.
- Passive post-consent minute received no measurements. Explicit FFFF/FFF4 00 then produced standard weight/body and three private packet types; user reported a changed display.
- Completed requested 180 s repeat after retrying one pre-listening consent timeout with timeout 35. Received three distinct weight/body pairs, nine private payloads, and status 01; timestamps suggest two stored and one current reading.
- Last implementation validation: 23 unit tests and all launcher syntax checks passed. Numeric decoding/private metric meanings remain unverified.
- Removed cross-application and third-party-project references. Rewrote current state/handover/TODOs to remove stale checkpoints, added display-observation guidance and a blank private worksheet. Documentation-only validation checked links, required capture files and syntax; no new Bluetooth session started.

- Repeated 180 s capture on user request, listening from 15:40:02 UTC. Clean exit; six distinct weight/body pairs, 18 private payloads, status 01. Timestamp comparison suggests four stored and two current readings. Saved a local metadata summary; awaiting the user's display notes before numeric verification.

## 2026-11-08

- Captured two owner-coordinated 60 s BlueZ advertising-property scans without measurements, GATT connections, or writes. Each exposed one BF990 property set with ServiceData; neither matched BF600 candidate UUID 0x181D. Result is inconclusive; raw bytes remain in ignored private captures. Added reusable scanner and recorded limitations in handover/protocol guide.

- Added an offline BLE advertising structure parser, BF600-candidate-only pending-data extraction, synthetic parser coverage, and a staged live-test checklist. Full Python suite: 40 tests passed. No BF990 advertising/list behavior is inferred and no device operation occurred.

- Compared the filled private worksheet against the six-record capture. Both entries agree on five metrics within display rounding; two current candidates are not uniquely distinguishable. No health values printed.
- Added a constrained offline decoder/comparison and private readable/JSON reports. Verified weight/body percent/water conversion factors on observed samples; preserved unknown raw/private fields and null HR.
- Fixed compact number-plus-kg parsing; all 33 synthetic/unit tests and decoder-launcher syntax pass. No new Bluetooth session/device writes.
- User clarified absent HR was exceptional and earlier HR worked. Recorded intermittent failure, manufacturer grip/stillness advice, and need for a known successful HR sample before private-field mapping.

- Saved final closing checkpoint in HANDOVER with current commands, local artifact paths, five-metric validation, intermittent HR clarification, ambiguity/decoder limits and next-session actions. Confirmed no app capture process or setup lock remains; kept profile, observations and captures intact. Documentation links and four launcher syntax checks verified; no new measurement session started.

## 2026-11-08: Android project preparation

Initialized Git, moved the four Linux launchers to `scripts/`, and added a Codex resume launcher. Created an Android application skeleton; measurement reception, users, retention, charts, and backup/restore are not implemented. Android SDK and Gradle were not found locally, so the skeleton has not been built or run. The existing 33 Python tests passed after moving the launchers.

### Android environment preparation

Added a Linux x86-64 installer for pinned checksum-verified Studio and SDK command-line tools, the checksum-pinned Gradle wrapper, and a contributor setup guide. Selected AGP 9.1.1, Gradle 9.3.1 and API 36 based on an existing verified configuration; this project has not yet been built. SDK licenses require interactive acceptance. The local chat resume launcher and editor state are ignored; AI documentation remains eligible for Git.

The first Android Studio installation attempt downloaded the archive but failed extracting because `/tmp` lacked space. Its temporary files were cleaned up. The installer now defaults temporary files to `~/.cache` (overridable with `TMPDIR`) before retrying.

Retry installed Android Studio and SDK command-line tools with checksum verification. Bundled Java 25.0.3 runs. SDK package installation was declined pending the Android SDK license decision; the project has not yet been built.

After the user accepted the SDK license, verified API 36 revision 2, build tools 36.0.0 and platform tools 37.0.1. The first `bash scripts/build-android.sh` debug skeleton build passed on the network share with a nonfatal SDK XML version warning. No phone test or BF990 Android implementation was performed.

Added the MIT license and a public-facing README introduction and AI handover guide; retained the Linux proof instructions and documented the Android skeleton status.

Created a standalone BF990 protocol guide from project observations and moved the local reference and its reproductions out of the publishable tree into ignored private storage.

Installed and started the API 36 emulator, installed the debug skeleton and confirmed its activity entered the foreground. KVM was available; graphics fell back automatically to software. AVD creation printed a devices.xml warning but produced a usable configuration. No scale test was performed.

Added an Android navigation preview with separate current values, diagrams and settings pages. Scale connection, user setup, repeat, storage and backup remain disabled and unimplemented. No device protocol behavior is claimed by this UI.

The navigation preview built successfully and was installed and launched on the API 36 emulator. Functional scale, storage and backup validation remains outstanding.

The user clarified the household model: agreed scale indices, phone-local names, date-of-birth verification, registration for a missing user, and profile modification; scale-side deletion is deferred. Slot discovery and existing-user authorization on a new phone remain unverified.

The user clarified that the selection screen should list available scale indices and provide an Add user option. The method for retrieving the indices remains to be verified.

Documented BF600-derived candidate user enumeration, deletion, pending-data advertising, time and other commands with explicit BF990 uncertainty and a staged verification plan. No live commands or device writes were performed.

Prepared a separate-session protocol test handoff with synthetic-first deliverables, evidence criteria, shared-working-tree guidance and live-device safeguards.

Coordinated before/after measurement advertising scans; each recorded only a pre-discovery, potentially cached property snapshot, so identical properties are inconclusive. Raw monitor access required administrator privileges. No GATT connection or device write.

Owner-assisted privileged btmon capture during discovery recorded live scale advertising after a measurement. No comparable raw baseline exists; pending-data semantics remain unverified. Capture stays in ignored database.

Compared owner-coordinated raw advertisements before and after a measurement: one manufacturer-data byte had an additional transient variant after the measurement; causality and pending-data meaning remain unverified. HR was unavailable in that reading. No GATT connection or scale write.

Coordinated disposable user 2 registration, fake profile readback, measurement confirmed by display and packet, selected-user deletion, reauthorization of user 1, and post-reconnect rejection of test credentials. User enumeration and deletion of historical data remain unverified. Added guarded experiment scripts and synthetic safety tests; 45 tests passed.

Recorded user request to display scale battery percentage in Android using the already observed live Battery Service reading.

Recorded owner decisions: discard incoming readings older than five minutes, investigate clock drift correction and possible index/initials discovery without assuming support, and deprioritize HR.

Read BF990 Current Time live: 10-byte date/time, read/write/notify properties, approximately 223 seconds behind host local time. No clock write; ticking and time-setting remain unverified.

Owner-authorized clock test wrote local time once; immediate readback was within one second and a reconnect showed an advancing clock within two seconds. Long-term, DST and queued-reading effects remain unverified.

Recorded owner-directed ordering: evaluate measurement age against the pre-correction scale clock, then correct drift; offer another reading if setup causes a timeout.

Owner-coordinated queued-versus-new timing capture: 14 earlier weight frames arrived over roughly 29 seconds after consent; fresh reading arrived at roughly 98 seconds and final status at 100 seconds. No separate queue completion marker identified.

Implemented provisional Android BLE current-reading path, synthetic emulator packet display, private last-reading storage and detailed errors. Debug APK builds and synthetic UI/decoder checks passed; real BF990 Android communication, onboarding, clock correction, RRD and backup remain unverified or unimplemented.

Added SQLite per-user daily storage, weekly/monthly weighted rollups, raw-packet archive, selectable diagrams and segregated emulator sample history. Debug build passed; emulator generated 80 synthetic observations with stable counts across repeated sample generation. Physical-phone BLE and backup remain unverified.

Fixed Android top navigation visibility using system insets and a no-action-bar theme; debug build and emulator Settings navigation passed. Phone confirmation remains pending.

Owner confirmed Android phone authorization and diagram values. Changed diagrams to show five charts on a scrollable page and three time-range buttons; debug build and emulator range-selection check passed.

Recorded next-session requests for internationalization, a Settings language selector and “Password (4 digits)” terminology; no implementation requested. Owner will resume later.

## 2026-11-09 — Android design and localization

Added rounded measurement cards with illustrative scales, bordered charts, rounded navigation controls, light/dark/system appearance and English/German/system language selection. Renamed user-facing consent code to password; protocol remains unchanged. Debug build succeeded; phone visual verification and other open features remain.

## 2026-11-09 — Chart and navigation refinements

Moved bold, theme-aware chart titles into cards, padded the plot axes, added whole-number ticks and requested default ranges, and enabled horizontal page swipes. Debug build passed; phone verification remains.

## 2026-11-09 — Settings and header polish

Added rounded labeled settings cards, spaced and bordered navigation buttons, and localized title and current-user headings.

## 2026-11-09 — Timeline ticks and selected-user verification

Shortened navigation labels, made chart grid spacing uniform, removed the illustrative-range note, and added optional selected-user birth-date verification. Full user enumeration remains unverified; Android hardware testing is outstanding.

## 2026-11-09 — Two-user experiment prepared

Prepared a guarded test to register and individually verify two synthetic users, restore the original selected user, and preserve registration recovery states. The offline suite passed 50 tests; no live scale operation has run. User enumeration remains a separate unverified question.

## 2026-11-09 — Two-user test interrupted on reconnect

Synthetic user 2 was registered and its profile read back successfully. The connection for user 3 failed with D-Bus NoReply before registration; the saved user 3 state remains prepared. Preserve states and retry after waking the scale. Full enumeration and reselecting user 1 remain unconfirmed.

## 2026-11-09 — Two-user readback completed

Registered two synthetic profiles, verified indices 2 and 3 and their profile fields on a fresh connection, then verified and reselected user 1. Both test users remain; their recovery states are private. Full enumeration remains unverified.

## 2026-11-09 — User discovery probe

Live reads before authorization returned unselected index and unknown profile-field sentinels despite three occupied users; after known-user consent the test profile read back. The User Data inventory exposes no standard initials characteristic. User 1 was reauthorized.

## 2026-11-09 — Failed disposable-user authorization probe

One incorrect authorization for user 3 was rejected and left previously authorized user 2 selected; profile reads still matched user 2. No profile writes were attempted, and user 1 was reauthorized and verified.

## 2026-11-09 — Shared code and disposable-user preparation

Removed the Android password field and used the owner-requested fixed common code; debug build passes. Prepared guarded deletion and recreation of disposable users; device test remains pending. Publishing the code or APK exposes the existing credential.

## 2026-11-09 — Shared-code user scan

Deleted disposable user 3, recreated user 2 using user 1’s code, and verified user 1. A live scan found indices 1 and 2 accessible and 3–12 inaccessible; rejection does not prove absence. Android Settings now offers a shared-code scan and selection; hardware validation, registration and profile modification remain. Debug build and 54 Python tests passed.

## 2026-11-09 — User selection and launcher icon

Limited optional shared-code scanning to indices 1–8 without asserting the device maximum, clarified saving a phone-local default user, and added an attributed Flaticon launcher icon. Recorded sequential-code recovery as an untested last resort. Debug build passed; icon source redistribution terms need checking before public release.

## 2026-11-09 — Timeline controls and user-list placement

Shortened and spaced timeline buttons; moved discovered-user choices directly below the readout status and surfaced scan permission failures on Settings. Debug build passed; Android scan still needs hardware verification.

## 2026-11-09 — Simplified user readout

Owner confirmed Android readout works. Added padding and borders to readout and user buttons, removed explanatory and inaccessible-index text, and clear temporary results on save while retaining diagnostic feedback for incomplete reads.

## 2026-11-09 — Height setting

Added height to user readout and settings, with a queued scale update after selected-user checks, readback and recovery marker. Android height writes still require a disposable-user hardware test.

## 2026-11-09 — Controlled profile updates

Added birth-date updates guarded by a previously read profile date, readback and recovery state. Saving prompts the user to wake the scale and starts connecting. Debug build and synthetic date-decision checks passed; hardware verification remains.

## 2026-11-09 — Closing checkpoint

Owner reports that the latest Android profile update seems to work. Updated the handover and remaining work; individual field and recovery validation remains open.

## 2026-11-11 — Backup and restore

Owner confirmed three days of correct phone operation; ticked off hardware items. Added Claude Code support (`CLAUDE.md` imports `AGENTS.md`; local hostname-mapped `claude-resume.sh`). Implemented backup zip (manifest, raw packets, CSV) with share sheet, save-to-file and restore/open-with; import merges by later measurement time and rebuilds derived tables. Debug build passed; emulator checks with synthetic data passed. Real phone-to-phone transfer remains. Session ended with backup code and documentation uncommitted; next step is a real phone-to-phone transfer.

## Detailed checkpoint history (moved from HANDOVER.md on 2026-11-19)

These sections were the running handover until 2026-11-14, newest first. They are kept verbatim for reference; statements in them may be superseded by later entries. The current state is in [HANDOVER.md](HANDOVER.md).

### Closing checkpoint: 2026-11-14

Current-value scales are now personalized. A green band marks the healthy range from the official BF990 manual (rev. 2026-10-15, English "Measuring" step 5): BMI 18.5–25; body fat women 16–28 / men 11–23 %; water women 45–60 / men 50–65 %; muscle women 27–43 / men 37–57 %. Weight is green for BMI 18.5–25 at the profile height, or at a height derived from weight/BMI when none is stored. Values below the band shade to blue. Above the band, weight, BMI and fat shade to yellow and then red; water and muscle end in yellow. Displayed spans: weight 0–120 kg, BMI 10–45, fat 10–40 %, water 40–70 %, muscle 20–65 %. A new per-user Settings selector "Sex (for healthy ranges)" (key `sex_<index>`) affects only the display and is not written to or read from the scale; when it is unset, the scales show the combined range for both sexes. Ranges live in `MeasurementScale.healthy()`/`healthyWeight()`. The owner reviewed the first version and approved the yellow end and the narrowed spans. The debug build passed; the final APK is not yet confirmed on the phone. The owner commits these changes.

Next: as in the 2026-11-11 checkpoint below. Possible follow-up: read sex from scale 181C/2A8C instead of the local setting (Android read unverified).

### Closing checkpoint: 2026-11-11

The owner confirmed the APK signed with the original PC's debug key updated successfully, and described the revised measurement cards and floating charts as better. The current weight display was subsequently changed to one decimal place; its APK built successfully and the owner responded positively, though installation of that final build was not explicitly confirmed. The current APK is `android/app/build/outputs/apk/debug/app-debug.apk`.

Next: validate real backup transfer and the restore picker; check shared signing directory access controls and secure key backup. Registration, clock correction and queued-reading handling remain open. The current source and documentation changes are uncommitted; preserve them. Older sections below describe historical states and are superseded by this checkpoint.

### Display and signing follow-up: 2026-11-11

The owner confirmed that the APK signed with the original PC's debug key successfully updated the phone. Current measurement scales now show weight 0–120 kg, body fat 10–40%, water 30–80% and muscle 15–70%; BMI remains 10–45. Measurement cards have reduced vertical padding. History charts now derive their axis from the selected data with approximately 20% padding on each side and seven evenly spaced rounded ticks; narrow or single-value ranges allow decimal labels. Build and synthetic axis checks passed; this display revision awaits phone inspection. Real backup transfer remains to be checked.

### Signing update: 2026-11-11 — phone installation pending

Historical: the owner subsequently confirmed the signed APK update succeeded; see the newer entries above.

On latitude5540, the owner identified this PC as the source of the last working build. Its local Android debug keystore was copied without overwriting to ignored `database/signing/debug.keystore`; the original remains in place. Android debug builds now explicitly use that shared key, with the standard Android debug alias and password, and fail if the file is absent. The shared SMB mount reports broad file permissions despite a restrictive umask; verify server-side access controls and protect/back up the key. The key is not in Git.

The debug build passed and APK signature verification matches the local key (SHA-256 `9ed0b5ee415ecd8beee2e1fbaa79706363d5161e61acbcd8a8a9aee070c534c1`), different from the previously failing APK. The installed phone certificate has not been checked, so compatibility is still unconfirmed. The owner will try updating with `android/app/build/outputs/apk/debug/app-debug.apk`; preserve the installed app and its data if the update fails. Continue with real backup transfer after a successful update.

### Resume on original build PC: 2026-11-11 — shared signing key

Historical investigation: the key was copied, signing configured, and the owner confirmed a successful update. See the closing checkpoint above for remaining work.

**Immediate task:** the owner is switching to the PC/login that produced the last working APK. Recover that build's existing signing key and configure this app to use the same key on all build PCs. The current APK fails to update the phone with “App nicht installiert”. A signing mismatch is suspected, not yet proven. Preserve the installed app and measurements; do not uninstall or generate a replacement key as a workaround.

**Verified here (optiplex-3060-3):** the project directory is on a shared SMB mount; `/home/ewald/.android/debug.keystore` is on the local home filesystem. Sharing the checkout therefore does not share the default debug key. No keystore was found inside the checkout, and `android/app/build.gradle.kts` has no explicit signing configuration. The other local login's key path was inaccessible; no key was read or copied. No phone was connected via ADB. The current APK's v2 signature verifies and its metadata is readable, but installation has not been reproduced.

Current APK signer certificate SHA-256 (public fingerprint, for comparison):

```text
3b6d923724f5a7dffa099c96b2d0d5f0d3bd6bd0a2cc9cf6388707fdb676b1aa
```

**Next actions on the original PC/login:**

1. Read this section before rebuilding: the APK output directory is shared and a rebuild will replace the current artifact. Locate the original login's `~/.android/debug.keystore`; do not overwrite it. Compare its public certificate with a previous working APK or the installed phone's APK if available. `keytool -list -v -keystore "$HOME/.android/debug.keystore" -alias androiddebugkey` displays certificate details and prompts for the keystore password. `"$ANDROID_HOME/build-tools/36.0.0/apksigner" verify --print-certs PATH_TO_APK` displays an APK's public certificate; adjust the SDK path/version to that PC.
2. If a phone is connected and authorized, use `"$ANDROID_HOME/platform-tools/adb" install -r android/app/build/outputs/apk/debug/app-debug.apk` to obtain the exact installation error. A certificate mismatch or `INSTALL_FAILED_UPDATE_INCOMPATIBLE` would support the signing hypothesis; investigate the actual error if different.
3. Copy the verified original keystore to a private shared location accessible to the intended build logins. Suggested project-specific location: `database/signing/debug.keystore` (the entire `database/` directory is already ignored). Confirm share access controls; never commit the key or print its contents. Retain the original and a secure backup. The owner has requested one valid key for all PCs; no key transfer or configuration change has happened yet.
4. Configure the debug signing configuration in `android/app/build.gradle.kts` to use that same shared keystore on every PC. Fail clearly if it is missing rather than silently signing with a new per-PC key. Keep private signing material out of committed files; do not change package ID to bypass the update problem.
5. Build with that PC's valid JDK, verify the new APK's signer matches the original, then update the existing app without clearing data. Confirm measurements/settings remain. Return to the real backup-transfer and restore-picker validation below.

**Repository state at handover:** backup/restore implementation is committed in `3186e7d` (`add backup and restore`); the earlier uncommitted-state note below is historical. This investigation changed documentation only. The ignored `codex-resume.sh` now uses hostname mappings: optiplex-3060-3 points to the current investigation session, while the other mapped hosts retain the prior session ID. If the other session resumes without this conversation, the instructions above are sufficient. No new build, signing change, phone installation, or scale operation occurred here.

### Installation investigation: 2026-11-11

The owner reports that the latest APK fails with the generic German “App nicht installiert”; the last working build was made on another PC. Whether this PC has previously supplied a successful update is unknown. On optiplex-3060-3, `apksigner verify --verbose --print-certs` verifies the current debug APK (v2 signature); `aapt dump badging` reads its metadata successfully (package `org.beurer.bf990`, version code 1, minimum API 26). No ADB device was connected. These checks do not establish installation or update compatibility.

A different debug signing certificate is the leading hypothesis, not confirmed: the build uses the default per-PC debug keystore. Next: obtain the exact failure with `adb install -r android/app/build/outputs/apk/debug/app-debug.apk`, or compare the current and previous working APK certificate SHA-256 values with `apksigner verify --print-certs`. Android's [signing documentation](https://developer.android.com/studio/publish/app-signing) explains debug keystore generation and update certificate compatibility. If mismatched, rebuild using the original signing key, keeping the key private and outside version control, or build on the original PC. Preserve the installed app and measurements; do not uninstall as a diagnostic shortcut. No source change or rebuild was made during this investigation.

### Closing checkpoint: 2026-11-11 — backup and restore

After three days of phone use the owner reports that measurements are read and displayed correctly and that user switching and settings changes work. Deliberate error/reconnect/timeout tests and profile mismatch/interruption recovery on disposable user 2 remain open.

Settings now has a Backup section. **Share backup** writes `bf990-backup-YYYY-MM-DD.zip` to the app cache and opens the share sheet through a read-only `BackupProvider`; **Save backup to file** uses the system document picker (e.g. Downloads, Nextcloud); **Restore from file** uses the document picker. The app also accepts a zip via "Open with" (VIEW) or "Share to" (SEND); the activity is `singleTask`, so the running instance receives it. The archive holds `manifest.json` (format `bf990-backup`, version 1), `raw.json` (user, day, hex weight/body packets from `raw_archive`) and `measurements.csv` (decoded values for reading on a PC). Only raw packets are imported: each is decoded with the normal decoder, checked against user/day, and readings for user 255 (emulator samples), invalid indices or more than one hour in the future are rejected. The five-minute live-reading rule does not apply to imports. Import merges: a reading is added if the user/day is absent and replaces a stored one only if its measurement time is later; then daily/weekly/monthly tables of affected users are rebuilt from `raw_archive` in one transaction. A confirmation dialog shows new/newer/skipped/invalid counts. No credentials or settings are exported; the help text warns that messengers and email store the file unencrypted.

Emulator validation (synthetic data only, 2026-11-11): 201-entry import gave 200 new and 1 rejected future reading, with 10 daily + 52 weekly + 38 monthly samples per user; Share exported a byte-identical raw set; sharing it back reported nothing to import; a later same-day reading replaced the stored one and the weekly sum changed by the expected difference while an earlier one was skipped; Save to Downloads produced a valid archive. The Restore picker itself was not clicked through, and no real phone-to-phone transfer has been done yet.

Build note for this PC: `scripts/build-android.sh` defaults `JAVA_HOME` to a path that does not exist here; the build used `JAVA_HOME=$HOME/.local/opt/slavic-cases/android-studio-rabbit1/jbr`. The project emulator `bf990-api36` is not installed on this PC.

**Session end state (2026-11-11):** the backup code (`Backup.java`, `BackupProvider.java`, changes to `HistoryStore.java`, `MainActivity.java`, manifest, EN/DE strings) and these AI documents are **not yet committed**; only `CLAUDE.md`/`.gitignore` were committed (0512c24). The debug APK from this state is built. Next steps: (1) review and commit; (2) install the APK on both phones, share a real backup from phone 1 via Telegram/email or Downloads and import it on phone 2, checking the confirmation counts and charts; (3) click through Restore from file once. Resume with `./claude-resume.sh` (hostname-mapped, local only) or `./codex-resume.sh`. General Claude Code setup for this kind of project is recorded in the shared wiki (`claude-code-in-codex-projects.md`).

### Closing checkpoint: 2026-11-09

The owner reports that the latest controlled Android profile update “seems to work” after testing with the phone. The report is encouraging but does not specify which fields, readback or recovery cases were checked; do not claim those details were independently verified. Android user readout also works according to the owner. Resume by clarifying or testing birth-date and height persistence and interrupted-update recovery with disposable user 2 as needed. User 1 must be preserved; user 3 was deleted, and the current user 2 recovery state is in ignored `database/multi-user-test-2-shared-state.json`. Do not rerun old test scripts that assume the original synthetic profile without checking current device state.

Remaining major work: safe new-user onboarding and profile management, clock correction and queue ordering, retention edge cases, broader UI/i18n validation, and release preparation. The app currently embeds the owner-requested shared credential, so source/APK publication exposes the current user 1 credential; the Flaticon icon has separate attribution terms and source-redistribution permission remains to be checked. The APK is `android/app/build/outputs/apk/debug/app-debug.apk`. Earlier sections are historical where they conflict with this checkpoint.

### Controlled Android birth-date and height updates: 2026-11-09

The owner reported that editing a date led to a mismatch, because the earlier app treated the new date only as an identity check. Settings now uses the previously read/verified birth date as a baseline: after selecting a user from the readout and editing the date, Save stores a pending change, prompts the user to wake the scale and starts connection. The client verifies model, authorization and selected index, checks the live date against the baseline before writing a different date, reads back the date and updates/verifies profile revision. Height uses the same selected-user sequence. Durable pending/dirty markers support interrupted writes; an unexpected current date stops the update. If there is no verified baseline, date input remains a verification value; use Read scale users and select the profile before editing. No user needs deletion. BMI uses the scale profile for subsequent readings. Debug build passed and a synthetic Java date-decision harness covered baseline mismatch, missing baseline, readback failure and recovery; The owner subsequently reported that the phone test seems to work; individual field and recovery outcomes remain unconfirmed. Validate further with disposable user 2 as needed.

### Android height setting: 2026-11-09

Settings accepts an optional height in whole centimetres (50–250). User readout now reads each authorized user's 181C/2A8E height; choosing a profile fills it. Saving queues a height update for that index. On the next connection the Android client verifies model, authorizes the user, checks selected index and any entered birth date, reads the existing height, and if needed writes the verified BF990 two-byte height and profile revision with readback. It persists a recovery marker before a height write, retains pending work on failure, and does not accept measurements during pending verification. A saved matching height requires no write. User must reconnect after saving; BMI is computed by the scale, so a later measurement is needed. This Android write/recovery flow is new and has not been tested on a physical scale; use a disposable user first. Changing an existing measurement does not recalculate historic BMI. Debug build passed; the existing 54 Python tests passed but do not exercise the Android write flow.

### Simplified user readout: 2026-11-09

The owner reports that Android user readout works. Settings now removes the explanatory index/shared-code text, styles the readout and discovered-user buttons with padding and borders, and clears temporary scan results and status after a user is saved. Completed scans do not display inaccessible-index counts; an incomplete scan with partial results displays a generic retry message, while a failure with no results retains diagnostic details. Actual index coverage, registration and profile editing remain limited as described below. The debug build passed for this revision.

### User readout layout and timeline buttons: 2026-11-09

Timeline range buttons now use short All/Alle text, spacing and borders matching navigation. In Settings, scan results and a selection heading appear immediately after the readout button and status, before the name/index/date fields. Tapping a result fills index and birth date; entering a local name and saving sets the phone default. Permission denial during a scan is shown on Settings. Android device scanning remains unverified and any incomplete/failed scan is not a complete user list. Debug build passed.

### User selection, launcher icon and recovery idea: 2026-11-09

Settings offers optional shared-code readout for indices 1–8 and displays accessible index/birth-date pairs; the user selects a profile, enters a phone-local name and saves it as this phone's default. The limit of eight is an experimental scan range, not a verified device maximum; live responses were 05 for indices 3–8 and 04 for 9–12. Inaccessible does not mean empty. Android scanning remains untested on physical hardware; no user registration or scale profile editing is implemented.

Owner suggested testing sequential codes as a last-resort recovery option. The 1–12 multi-index scan averaged about 0.255 seconds between requests, implying roughly 42 minutes worst case per index, 21 minutes average, excluding delays. This timing is not a measurement of repeated guesses on one index; rate limiting, lockout, disconnects and distinguishing empty slots remain unknown. No brute-force implementation or guessing was run. Never automatically guess codes.

The app launcher uses a Flaticon weighing-scale icon by Pixel perfect, linked in Settings and README. The icon has its own attribution-required Flaticon terms, not MIT; the free license's permissions for redistribution in a public source repository should be checked before publication. Debug build passed.

### Shared-code experiment and Android scan: 2026-11-09

After the owner woke the scale, verified and deleted disposable user 3, deleted disposable user 2, and recreated user 2 at the expected index with the same code as user 1. Reauthorized and verified user 1. Authorizing the deleted index 3 with the shared code returned result 05, identical to the earlier deliberately incorrect password result; it cannot establish that any inaccessible index is empty. A separate live Linux scan tried indices 1–12 with the common code: 1 and 2 were authorized and their profiles read; 3–12 returned inaccessible. User 1 was reverified. Private captures: `database/captures/shared-user-test-20261109T165741-213216Z.jsonl` and `database/captures/shared-user-scan-20261109T165908-224360Z.jsonl`. Current recovery state for new user 2 is `database/multi-user-test-2-shared-state.json`; older states for 2 and 3 record acknowledged deletions and must be preserved.

Android Settings now offers a shared-code scan of indices 1–8, displays accessible indices and birth dates and allows selection; rejection is reported as inaccessible, not empty. Android BLE scanning and birth-date handling are not yet tested on hardware. New-user registration, profile editing and safe empty-scale onboarding remain unimplemented; failed consent does not prove a slot is free. The app source and APK contain the owner's current user 1 credential by explicit request, so publication exposes that credential. Debug build passed and 54 Python tests passed.

### Shared-code Android change: 2026-11-09

The owner requested using user 1's existing code for all app users and removing the password field. The Android client now uses the requested fixed common code; the debug build passes, but the Android changes are not yet tested on the scale. This deliberately places the existing user 1 credential in app source and APK; publishing either exposes it. Existing users created with a different code will not authorize through this app. User scanning is now implemented as described above; registration and profile modification are not yet implemented. A rejected authorization cannot by itself distinguish a missing slot from one using a different code. See the next section for the prepared disposable-user test.

### Shared-code disposable-user change prepared: 2026-11-09

The owner requests removing the app password setting, using the existing user 1 code as a common app code, replacing disposable user 2 with that code, and deleting disposable user 3 while preserving user 1. `scripts/test-shared-user.sh` was run successfully as described above: it verifies user 1, deletes verified test users 3 and 2 with persisted intent/result, reconnects and registers a synthetic user expecting index 2 with the original code, checks deleted index 3 and reauthorizes user 1. It stops on unresolved outcomes or unexpected assignments; preserve all private states. The common code and user 1 credential are private and must not be copied into committed docs. The shared-code user list remains an experiment: failed authorization can indicate a different password as well as an absent user, so it cannot establish slot availability. Offline suite: 53 tests passed.

### Failed-authorization probe result: 2026-11-09

Authorized and verified disposable user 2, then attempted user 3 authorization once with a deliberately incorrect code. The scale rejected it with result 05; selected index remained 2 and profile reads still matched user 2. User 1 was subsequently authorized and verified. No profile fields were written. This does not prove that unauthenticated writes are rejected: user 2 was previously authorized, and no safe way to target user 3 without its code was identified. An unselected-state profile write could target an unknown user, contrary to the owner's requirement to preserve user 1. Private capture: `database/captures/unauthorized-probe-20261109T164904-409454Z.jsonl`.

### Prepared failed-authorization probe: 2026-11-09

Owner explicitly designated users 2 and 3 disposable and requires user 1 preserved. `scripts/probe-unauthorized-user.sh` was prepared and subsequently run as described above: it authorizes disposable user 2, tries exactly one deliberately incorrect password for disposable user 3, checks selected index and profile reads, and reauthorizes/verifies user 1. It does not write profile data. The question is whether a failed authorization changes selection; without a verified way to target an unauthorized write to a disposable profile, no profile write is safe for user 1. Full suite 50 tests passed.

### User discovery and initials probe: 2026-11-09

On a fresh BF990 connection, the standard User Data service exposed 2A9A as read-only and 2A85/2A8E/2A8C as read/write-without-response; no standard initials or name characteristic was present in that service inventory. Before consent, live reads showed 2A9A FF (no selected user) and birth date, height and sex fields all FF (unknown sentinel), despite known occupied users 1–3. The same fields yielded the expected synthetic user 2 profile after consent, and user 1 was subsequently authorized and verified. This establishes that these unselected FF fields cannot be interpreted as proof that the scale has no users. It does not test an independently selected index without consent, establish a private user-list endpoint, or rule out a private initials representation. There is no verified way to set 2A9A directly or read profiles by index without credentials; do not guess consent codes. Private capture: `database/captures/user-discovery-20261109T164346-433300Z.jsonl`. `scripts/probe-user-discovery.sh` reproduces this read probe and reauthorizes user 1; authorization is a verified UDS write, while profile fields are only read. 50 offline tests passed.

### Two-user experiment completed: 2026-11-09

After an initial reconnect failure, a retry reused synthetic user 2 and registered synthetic user 3. On a subsequent fresh connection, users 2 and 3 were individually authorized and their index, birth date, sex and height matched the synthetic profiles; user 1 was then authorized and its profile read back, leaving user 1 selected. Both disposable profiles remain on the scale, and their recovery states are in ignored `database/multi-user-test-2-state.json` and `database/multi-user-test-3-state.json`; preserve them. Private capture: `database/captures/multi-user-test-20261109T163805-624527Z.jsonl`. These are known-index, known-password readbacks and do not establish list enumeration or birth-date-based index discovery. No user-list operation or deletion was issued.

### Prepared two-user experiment: 2026-11-09

Live attempt: user 2 was registered, authorized, and its index, birth date, sex and height were read back successfully. Reconnection for user 3 failed with D-Bus NoReply before registration; user 3 state remains prepared with no assigned index. User 2 remains on the scale; user 1 re-selection has not been confirmed after this attempt. Wake the scale again and retry the same script; it reuses user 2 without re-registering and retains the saved user 3 state. Do not delete or reset either state. No all-user enumeration has been demonstrated.

The owner authorized creation of two synthetic profiles with expected scale-assigned indices 2 and 3, followed by readback. `scripts/test-multi-user.sh` is prepared; see the latest live attempt above. It saves separate ignored recovery states before registering, stops on ambiguous outcomes or unexpected indices, creates each profile on a fresh connection using the verified UDS flow, then separately authorizes and verifies indices 2 and 3 and finally user 1. Profiles 2 and 3 will remain on the scale; cleanup was not requested. A real user-list operation is still unverified: these readbacks demonstrate access to known indices, not enumeration or selection by birth date. Do not use the older deleted-user-2 state as the new registration state. The scale may need waking again between stages. Full offline Python suite: 50 tests passed. No Bluetooth command has been sent in preparation.

### Android navigation, chart ticks and birth-date verification: 2026-11-09

Navigation uses short Current/Timeline labels (Aktuell/Verlauf in German), the illustrative-range note is removed, and chart ticks are evenly spaced with integer steps where possible. Settings accepts an optional ISO-format birth date per selected index. After consent and selected-index verification, the Android client reads 181C/2A85 and refuses measurements if the date does not match or the read fails; incoming weight notifications before the date check finishes are ignored. Existing profiles without a date retain prior behavior. This Android sequence has not been tested against the physical scale. Full scale-user enumeration and selecting an index by birth date remain unimplemented and unverified; the settings page says so rather than claiming to show all users. Never probe unknown codes or infer an inaccessible slot is empty.

### Android settings and navigation polish: 2026-11-09

Settings selectors and profile fields are individually labeled in rounded, bordered cards. Top navigation buttons have spacing and a contrasting border; the title and current-user heading are localized. The current heading is kept to one line and truncates exceptionally long names. The debug build succeeded; visual verification on a phone remains outstanding.

### Android chart and navigation refinements: 2026-11-09

Chart titles are inside rounded cards; chart and measurement labels are larger, bold and theme-aware. Chart axes have additional padding and whole-number ticks. Default vertical ranges are weight 0–120 kg, body fat 10–40%, body water 30–80%, and muscle 15–70%; ranges expand to include readings outside those bounds. BMI uses an automatically chosen range. Horizontal swipes move between pages; vertical scrolling remains available. The debug APK built successfully; no emulator was available for this revision, so verify appearance and swipe interaction on a phone.

### Android design and localization: 2026-11-09

Current readings now use rounded, contrasting cards with the value and an illustrative colored scale. Scale ranges are fixed visual bounds, not personalized or clinical classifications; out-of-range indicators clamp to the ends and unavailable values have no indicator. Charts have rounded borders, navigation and range controls have rounded corners, and Settings offers light, dark, or system appearance. English, German and system-language choices are persisted; unsupported system languages fall back to English. User-facing consent terminology is now Password (4 digits); stored numeric credentials and the protocol are unchanged. Existing shorter entries remain accepted, and saved codes display zero-padded in the password field. Settings changes recreate the activity and end any active scale session. Some low-level exception details can still be in English.

The debug APK built successfully and launched on the API 36 emulator; navigation controls were present. The emulator disconnected during further interaction, so theme, language and card visual validation and phone testing remain outstanding. The previously recorded open work, including safe user onboarding, backup/restore and scale clock correction, remains open; these are not implemented by the design change. See [TODOS](TODOS.md).

### Offline protocol test foundation: 2026-11-08

Added an offline BLE advertising AD-structure parser and synthetic tests for complete, absent, malformed/truncated, unrelated, duplicate, unknown-field, multiple-index, and empty-pending cases. Raw advertising bytes are retained. The `0x181D` interpretation is labeled BF600 candidate only; no BF990 advertising semantics are verified. See [protocol test plan](PROTOCOL_TEST_PLAN.md) for the private evidence template, abort conditions, and coordinated live stages.

Candidate user-list behavior remains a test design only. BF600 entry/terminator/status layout is explicitly identified as hypothetical; no BF990 endpoint or parser is claimed. Full suite: **40 tests passed** using the command below. No live device operation occurred. Next action is owner-coordinated passive advertising/inventory before any request investigation.

### BF990 advertising scan observations: 2026-11-08

Two owner-coordinated 60-second BlueZ LE discovery scans were recorded while waking the scale; no measurement was taken during either scan, and neither connected to GATT or sent device writes. Each scan exposed one set of BF990 advertising properties, including ServiceData, but neither ServiceData key matched the BF600 candidate UUID `0x181D`. This does not show that BF990 uses another ID or identify the data: BlueZ exposed only one property set in each window, and the scans were not raw radio captures. Results are inconclusive for queued-data advertising.

Raw captures remain private in `database/captures/advertising-20261108T095640-084422Z.jsonl` and `database/captures/advertising-20261108T100416-807271Z.jsonl`. Do not copy their bytes, address, or device path into public notes. A new scanner entry point is `python3 -m beu_connect.advertise_capture`; it records BlueZ ServiceData/ManufacturerData properties without connecting. User-list request remains deferred: the existing inventory has not shown the BF600-required notification-capable endpoint, so do not write its candidate request.

### Before/after advertising attempt: 2026-11-08

An owner-coordinated baseline scan, one scale measurement with no app connected, and a post-measurement scan were completed. The user observed the Bluetooth icon appear late during measurement and blink after waking the scale for the second scan. Captures are `database/captures/advertising-20261108T100959-541110Z.jsonl` and `database/captures/advertising-20261108T101322-236314Z.jsonl`. Each contained exactly one property snapshot, recorded before discovery started, and no subsequent property events. The ServiceData, ManufacturerData and UUID properties matched, but these snapshots may be cached; the comparison is inconclusive and does not establish whether new advertising occurred or changed. Raw `btmon` capture failed with insufficient monitor-channel permissions; noninteractive sudo requires a password. No scale connection or write was performed. A raw HCI capture with administrator assistance and active discovery would be a useful next test; store it privately and avoid publishing other devices' traffic.

### Raw advertising capture after measurement: 2026-11-08

With the owner running `btmon` as administrator, an active 60-second discovery scan captured live HCI advertising events from the known scale after the earlier measurement. The private raw file is `database/captures/advertising-raw-test.btsnoop`; it may include traffic from other nearby devices. The scale address appeared in 379 HCI LE events, including packets with the scale name, so this is stronger evidence of live advertising than cached BlueZ properties. Two reported packet lengths were observed (30 and 14 bytes). This is a post-measurement capture only: no comparable raw pre-measurement baseline exists, and pending-data meaning remains unverified. No GATT connection or device write was made during this scan. Further analysis should compare raw advertisement structures across controlled states without exposing addresses or private payloads.

### Raw before/after advertising comparison: 2026-11-08

Owner ran a privileged monitor across two 60-second active scans, with a normal scale measurement between them and no app connection. HR was unavailable in that measurement. Private capture: `database/captures/advertising-raw-comparison.btsnoop` (may include nearby devices). The first scan contained 203 scale advertisement and 203 scan-response payloads; the second contained 260 of each. All baseline payload variants reappeared after the measurement. One additional 30-byte advertisement variant appeared 45 times after the measurement, differing from the baseline at zero-based payload offset 23, inside manufacturer-specific AD type FF; the remaining 215 advertisements matched baseline. The 14-byte scan-response payload did not change. This is an observed correlation, not proof that the changed byte is a pending-data counter or caused by the measurement: existing readings could already be pending, transient state and other explanations remain possible. Repeat with controlled state and timing before interpreting it. No GATT connection or scale write occurred.

### Disposable user creation, measurement and deletion: 2026-11-08

With explicit owner coordination, created disposable user 2 with synthetic profile in separate ignored state. The existing user 1 remained intact. Registration assigned index 2; consent, selected-index readback and synthetic profile readback succeeded. A measurement was captured under user 2; the owner saw user 2 on the scale and the 2A9D packet carried index 2. Private capture: `database/captures/setup-20261108T151011-967824Z.jsonl`.

After separately verifying consent for user 1 and then user 2 and checking the test profile, UDS 2A9F opcode 03 received a success indication and selected index read back FF. User 1 was reauthorized. On a fresh connection, the deleted user 2 credentials were rejected with unauthorized, and user 1 was authorized and selected again. This supports deletion for this BF990/firmware and selected disposable profile; it does not prove full slot enumeration, slot reuse, deletion of all stored measurements, or behavior on other firmware. Private deletion capture: `database/captures/delete-test-20261108T151332-405464Z.jsonl`. No actual profile, measurement or consent bytes are in public notes.

Test state remains in ignored `database/test-user-2-state.json` with phase deletion_acknowledged. Preserve it and the original user state. The scripts `setup-test-user.sh`, `delete-test-user.sh` and `verify-deleted-test-user.sh` are for the specific coordinated experiment; do not replay or create another user automatically. Index selection and uncertain registration/deletion outcomes are guarded. The full suite passed 45 tests. User-list enumeration remains unknown; verification of both users was by separate consent/readback, not a list.

### Battery display requirement

The user requests a scale battery percentage in the Android app. A live standard Battery Service 180F/2A19 read previously succeeded; the Python connection probe validates it. Display a fresh percentage when connected and indicate unavailable/stale data accurately. Android support remains to be implemented.

### Measurement freshness and user discovery decisions

The owner wants the app to discard incoming scale readings older than five minutes, including queued readings, because someone else may have used the scale under the selected user. Determine age from a trustworthy measurement timestamp and local clock; do not import a reading with an invalid, uncertain or implausibly future timestamp as a current measurement. The app must preserve raw bytes alongside normalized values for measurements it does accept. Existing private research captures remain untouched.

The owner proposes reading the scale clock and, if it differs from the phone's local clock by more than roughly one minute, setting it to local time. BF990 clock characteristic, encoding, timezone, write behavior and battery-change reset are hypotheses to verify before implementing synchronization. Assess timestamps against the clock state at receipt, not by silently re-dating old readings after a clock correction.

The owner suspects user discovery may involve probing indices up to 12 or 16, and suggests initials could identify users. No index-probing command, maximum, or writable initials capability is established for BF990. The BF600 list describes a three-byte initials field but marks it unsupported (FF bytes); do not treat it as a working BF990 identifier or substitute it for the saved consent code. Investigate safely without guessing codes or equating inaccessible indices with empty slots. Local names remain an available fallback.

The owner reports that HR has succeeded only rarely and considers it unimportant. Do not prioritize HR protocol research; leave unverified HR unavailable. Older captures and historical transfer behavior remain useful for protocol research but app import follows the five-minute rule above.

### BF990 clock read: 2026-11-08

A fresh connection verified BF990 identity and read standard Current Time 1805/2A2B, whose observed properties are read/write/notify. The ten-byte value decoded as a valid local date/time approximately 223 seconds behind the host local clock at that instant. It exceeded the owner's proposed one-minute correction threshold, so the five-minute freshness rule cannot safely rely on an uncorrected scale clock. Private raw report: `database/captures/clock-20261108T153931-291101Z.json`. The probe `scripts/check-clock.sh` only reads. No clock write was performed. One read does not establish ticking, timezone/DST behavior, persistence, or the effect of a time write; verify those separately before automatic correction.

### BF990 clock correction verified: 2026-11-08

With the owner's instruction, wrote host local time once to BF990 1805/2A2B using the standard ten-byte Current Time layout and an acknowledged write. The prior value and write intent were saved before the operation. Immediate fresh readback differed by about one second from host local time. After disconnecting and reconnecting, another live read was within two seconds and had advanced, establishing persistence and clock progression over that short interval. Private reports: `database/captures/clock-set-20261108T154051-974328Z.jsonl` and `database/captures/clock-20261108T154105-871166Z.json`. No user profile was changed. Timezone/DST behavior, long-term drift, battery replacement, and effect on already queued measurements remain unverified; do not assume time-setting retimestamps old records. `scripts/test-clock-set.sh` performs a real clock write and must only be used when explicitly intended; `scripts/check-clock.sh` is read-only.

### Clock correction and measurement ordering

On connection, read the scale clock before correcting it. Compare received measurement timestamps with the scale's pre-correction clock, accounting for elapsed time, and discard readings older than five minutes. Do not reinterpret queued timestamps against the corrected clock or silently treat invalid/uncertain/future timestamps as current. Once the relevant incoming data has been assessed, correct the scale to phone-local time if the difference exceeds about one minute. If setup or synchronization makes the active measurement window expire or no measurement arrives, report the timeout and offer another reading. The owner considers rare timezone-change retries acceptable. This is the requested app behavior; Android implementation and the interaction between transfer and clock writes still require validation. The earlier drift may date from factory setup but its cause is not established.

### Queued-versus-new measurement timing: 2026-11-08

Owner recorded a measurement while disconnected, then woke the scale for the existing-user capture and later made a fresh measurement. One trial produced 14 earlier weight frames, then one fresh weight frame. The explicit FFFF/FFF4 start was sent 1.80 s after consent success; the first earlier frame arrived almost immediately after that command (1.80 s after consent). Earlier frames continued until 29.16 s after consent, roughly 1.4–2.3 s apart. The owner confirmed being late for the fresh measurement; its weight frame arrived 97.97 s after consent, with a measurement timestamp about 8 s before receipt. FFF4 status 01 followed at 100.04 s. The first two earlier frames were about 28 and 128 seconds old on receipt, and the third about 350 seconds old, using local timestamp interpretation. Private full capture: `database/captures/setup-20261108T160312-336499Z.jsonl`.

This single run demonstrates that queued frames may continue for tens of seconds, not just milliseconds. No separate end-of-queue marker was identified; the status followed the fresh measurement. The explicit start command was sent before the first observed frame, so this trial cannot distinguish authorization-triggered from start-triggered history transfer. Do not classify by arrival delay alone or use a short silence as conclusive queue completion. Apply freshness based on the pre-correction scale clock and measurement timestamps; preserve timely fresh readings even while old records are transferring. Find a reliable transfer boundary or design clock correction/measurement retry around this uncertainty before implementing the requested ordering.

### Android current-reading implementation: 2026-11-08

The Android debug app now contains a foreground BLE client, runtime permission requests, BF990 identity and battery reads, pre-correction clock read, explicit existing-user index/consent authorization, measurement indications, explicit FFFF/FFF4 start, timestamp filtering against the advancing scale clock, bounded packet decoding, and a current-reading screen with explanatory operation/GATT errors and a repeat action. Accepted latest weight and body packet bytes are stored privately per user in app preferences and restored on startup. A later-arriving older reading cannot replace a more recent displayed reading. Emulator-only synthetic measurements exercise the same packet decoder and show a synthetic battery level; this is an app-level simulator, not Android Bluetooth radio emulation.

The debug APK built and the emulator displayed the synthetic weight, BMI, fat, water, muscle and battery. A separate offline synthetic Java decoder check passed. The real Android BLE session has NOT been tested against the physical scale. Existing user setup currently requires manually entering the saved index and consent code; no Android registration, scale user listing, date-of-birth verification or credential transfer exists. The code is stored in Android app-private preferences, not a backup. Scale clock correction and queue-completion detection are not implemented; no automatic time write occurs. Session handling and hardware interactions remain provisional. RRD retention, diagrams, backup/restore and profile management remain unimplemented. The simulator displays in-memory test data and does not represent a real device or validate GATT behavior. Do not claim the broader app is complete.

### Android diagrams and retention checkpoint

Android now stores accepted readings per scale user and local day in SQLite; a later reading replaces that day. Daily records older than 28 calendar days are condensed to weighted weekly summaries, split at month boundaries, and weekly groups older than six months are condensed to monthly summaries. Valid values are averaged using per-metric counts. Raw weight/body packet bytes are retained in a separate per-user/day archive; this archive grows over time and must be included in future backup/export design. The diagrams page selects metric and 28-day, six-month or all-time range. Emulator-only sample history is segregated under reserved synthetic index 255 and labelled; sample reset affects only this synthetic index.

Debug APK builds and was installed on the emulator. Synthetic history generated 80 observations with 10 retained daily, 53 weekly samples, 17 monthly samples and 80 raw entries; repeating generation produced the same counts. User confirmed charts are visible. Phone BLE, actual readings, clock correction, user setup, backup and long-term retention transitions remain to be tested; the existing-user screen currently requires index and consent code. This is a debug APK, not a signed release. Emulator sample creation is synchronous and may briefly block the UI.

### Android page navigation visibility fix

The owner reported top page selection was not visible on a phone. The app now uses a no-action-bar theme and applies system-bar/display-cutout insets to the root layout. The debug build passed; emulator inspection showed the tabs below the top system inset and the Settings tab opened successfully. Phone verification is pending. The rebuilt debug APK is `android/app/build/outputs/apk/debug/app-debug.apk`.

### Phone and diagram layout feedback

The owner installed the debug app on a phone, authorized the existing scale user with the saved consent code, and reported that connection and diagram values work. The current daily database key is user plus local day and later accepted readings replace that day; real same-day database contents were not separately inspected. The diagrams page now presents all five metrics vertically on one scrollable page with 28 days, six months and all time buttons. Debug build and emulator six-month button selection passed; phone verification of this updated layout is pending. User management, clock correction and backup remain incomplete.

### Earlier requirements: language and password wording

This historical request was implemented on 2026-11-09; see the latest design and localization section above.

The owner requests internationalization support with a language selector in Settings. No language set or fallback policy was specified; choose sensible defaults or clarify if needed. Move user-facing text to Android string resources and ensure the selection is applied consistently throughout the app. In the UI, replace the technical label “consent code” with approachable wording such as “Password (4 digits)”, including related help and error text. This refers to the existing scale user consent code; do not change the underlying protocol, credentials, or permit an error message to leak the password. These are documented requirements only and have not been implemented.

The owner tested the prior debug APK on a phone: authorization with the saved code worked, and diagram values looked correct. The subsequent APK shows all five charts vertically with three range buttons; it built and was tested on the emulator, but has not yet been confirmed on the phone. Same-day readings use one database row per user/day, so the last accepted reading replaces the earlier one. The owner plans to resume tomorrow. User onboarding, backup/restore, clock correction and other tasks remain open; see [TODOS](TODOS.md).

### Closing checkpoint: ready to resume

Saved on 2026-11-08 at the user's request to close the chat. No Beurer app/capture process is running and no setup lock remains. There is no background service to keep alive.

- Working: local Bluetooth connection, one persisted user, consent, profile readback, explicit measurement start, standard/private capture, and constrained offline decoding/comparison.
- Verified against the filled worksheet: weight, BMI, body fat, body water and muscle within display rounding. Both current packet candidates match both entries, so individual cycle numbering is ambiguous.
- Heart rate failed in the recorded cycles but **has worked previously**, per the user. Its private packet field is unidentified; keep it unavailable/null rather than zero. Do not interpret this as absent capability.
- Latest private capture: `database/captures/setup-20261107T153953-843965Z.jsonl` (6 weight/body pairs, 18 private payloads, 4 stored + 2 current by assumed local timestamps).
- Private comparison results: `database/analysis/observations-20261108.json` and `.md`. Preserve original `database/observations.md` and `database/profile-state.json`.
- Last implementation validation: **33 tests passed**. All four launchers have valid Bash syntax. This closing pass checks documentation/files, not another hardware session.
- Next useful evidence: a known successful displayed HR plus exact cycle time, or another known private metric. Coordinate any measurement window before starting it. Use a new local worksheet; do not overwrite the existing observations.
- Do not recreate the existing user, guess private field meanings, upload health data, or reintroduce unrelated-project references.

Offline inspection can resume immediately:

```bash
bash scripts/decode.sh database/captures/setup-20261107T153953-843965Z.jsonl --observations database/observations.md
```

This creates a new unique report by default. For a future coordinated capture, reuse `bash scripts/setup-profile.sh --start-measurement --listen-seconds 180 --timeout 35`; never delete profile state to retry.

### Current outcome

BF990 firmware V02.13 has been connected, configured with one local user, authorized, and made to send actual standard and private measurement packets over Bluetooth. Wi-Fi/cloud is unnecessary for this verified path. The observed protocol is summarized in [BF990-protocol.md](../docs/BF990-protocol.md).

The user supplied values in `database/observations.md`; the offline comparison now verifies five displayed metrics. Full private JSON/Markdown results are in `database/analysis/observations-20261108.*`. Next is identifying private fields with known successful observations, especially HR. No measurement capture is running. Do not start another timed window without coordinating with the user.

### User requirements and observations

- Keep all health data, profiles, credentials, and captures local. Wi-Fi setup failed; do not require cloud sharing.
- The official app never completed user-profile creation. Desktop Bluetooth pairing was confirmed by the user.
- Initially the scale showed weight, a person icon, BT indicator, then display-off. The manual's unknown-user icon was a possible match, not visually confirmed.
- The user supplied real profile details locally. JSON quotation marks were normalized with a local backup; details were never printed.
- The display changed after the explicit start command; actual measurement packets then arrived.
- Documentation must stand on its own, with no references to other application projects. Retain manufacturer/specification/dependency API references where useful.

### Commands

From the repository root:

```bash
bash scripts/beu-connect.sh --name BF990
bash scripts/capture.sh --seconds 60
bash scripts/decode.sh database/captures/setup-20261107T153953-843965Z.jsonl --observations database/observations.md
bash scripts/setup-profile.sh --start-measurement --listen-seconds 180 --timeout 35
env PYTHONPATH=src /usr/bin/python3 -B -m unittest discover -s tests -v
```

The proof command reads identity/battery/features. `capture.sh` only subscribes and records Value changes. The setup command reuses an existing configured user, performs consent, subscribes, then sends 00 to FFF4 under FFFF when `--start-measurement` is explicit. It skips demographics/revision writes for phase `configured`. Wait for LISTENING before stepping on the scale; the duration excludes connection/setup. It disconnects only a connection it opened.

The latest test run passed **33 unit tests**; the added decoder launcher passes Bash syntax. Earlier three launcher syntax checks also passed. No new hardware session was needed for offline validation. Runtime requires `/usr/bin/python3` with dbus and gi, a powered hci0, and access to host system D-Bus. Restricted sandbox execution could not access host D-Bus; approved host execution worked.

### Private local files: preserve them

- `database/profile-input.json`: validated user demographics. Do not print or copy into documentation.
- `database/profile-state.json`: phase configured, assigned user index, generated consent code, device binding, profile fingerprint, update time. **Do not delete it to retry**; losing it risks duplicate users/loss of access.
- `database/profile-state.json.lock`: transient lock directory. A crash can leave it behind; confirm no setup process remains before recovery. Do not bypass it automatically.
- `database/profile-input.before-json-fix.txt`: private original-input backup.
- `database/observations.md`: filled original display observations; preserve them.
- `database/captures/`: append-flushed, uniquely named JSONL recordings. Entire database directory is ignored by Git.

Useful captures, relative to repository root:

| File | Result |
|---|---|
| database/captures/20261107T143304-362701Z.jsonl | Initial 60 s, 21 subscriptions, identity-property events only |
| database/captures/setup-20261107T144619-900180Z.jsonl | Registration/profile readback succeeded; passive post-consent minute, no measurements |
| database/captures/setup-20261107T144911-351829Z.jsonl | First successful explicit-trigger transfer: weight/body + FFF5/FFF7/FFF8 |
| database/captures/setup-20261107T145037-930307Z.jsonl | Consent timed out before listening; no duplicate user created |
| database/captures/setup-20261107T145114-569511Z.jsonl | Successful 180 s repeat, 14:51:21-14:54:21 UTC, clean exit |

### Verified protocol behavior

Device identity: Beurer / BF990 / V02.13; battery was 100% at initial read. Weight feature 9f000000, body feature cf100000. Services include standard 181D/181B/181C and private FFFF/FFEF/FFCF.

UDS registration 01 and consent 02 returned matching success indications. User Index matched the assigned slot after consent. Date of birth (4 bytes), sex (1 byte), height (2-byte integer cm), and database revision (4 bytes) wrote/read back successfully. Weight-packet height metadata in 0.001 m units matches the local profile. Activity level was deliberately unchanged. New registration intent is persisted before sending; an unknown response outcome blocks another creation request. Later runs use the saved index/code.

After consent/private subscriptions, FFFF/FFF4 <- 00 produced:

- Weight 2A9D: 15 bytes, flags 0E.
- Body composition 2A9C: 14 bytes, flags 0398, no multipacket flag.
- Private FFF5/FFF7/FFF8: 20/20/6 bytes per observed set.
- FFF4 response 01, consistent with measurement success.

The last 180 s run had three distinct weight/body pairs, three each of FFF5/FFF7/FFF8, and one FFF4 response. Two weight timestamps predated the window and one fell within it, assuming host-local scale time. Do not call these three new cycles. Calendar/year and flag-derived length checks passed. See [DATA_FORMAT.md](DATA_FORMAT.md).

### Remaining work and implementation limits

A constrained offline decoder/comparison now supports the observed 0E/0398 metric layouts. No graphical comparison screen or private-field decoder exists. Heart rate, segmental values, visceral fat and private fields remain unidentified. Five standard displayed metrics now agree with observations; retain the limited sample/ambiguous cycle-assignment caveat. Do not guess from plausible numeric ranges. Validate standard units against display observations; BF600 prose has ambiguities. Preserve raw packets and handle history/deduplication by timestamp/user/packet identity.

Capture has no automatic reconnect. All subscriptions may succeed while no values arrive. Connection-time/cached identity Value changes are not measurement notifications. Setup success/exit 0 alone does not imply measurements were captured. A consent timeout occurred once; a fresh retry with timeout 35 succeeded. Never re-register merely because consent timed out.

### Next-session sequence

1. Read MAIN, this handover, TODOS, DATA_FORMAT and the newest validation section below.
2. Inspect private comparison files only when needed; do not print personal values. Do not overwrite the filled worksheet.
3. Expand the offline decoder only with verified packet/layout evidence. Preserve raw data and missing-value semantics.
4. When the user is ready, coordinate a capture with a successfully displayed HR and exact time, plus other private metrics if available. Do not guess HR offsets from plausible byte values.
5. Update status/log without reintroducing unrelated project references or personal data. No capture is currently running.

### Latest observation capture: 2026-11-07 15:40 UTC

User requested another session and was notified when LISTENING began. Command: `bash scripts/setup-profile.sh --start-measurement --listen-seconds 180 --timeout 35`. Capture: `database/captures/setup-20261107T153953-843965Z.jsonl`. Listening began at 15:40:02 UTC and completed the full 180 s with clean exit 0. Existing profile was authorized and reused without demographics/revision rewrites.

Received six weight frames, six body frames, six each of FFF5/FFF7/FFF8 (18 private payloads), and one FFF4 status 01. All six weight frames are distinct. Assuming a local-time scale clock, two readings fall within this window and four precede it. Do not count these as six new cycles. Metadata-only summary: `database/captures/latest-observation-capture-summary.json`.

At the end of that capture turn, display observations had not yet been analyzed. The subsequent 2026-11-08 offline comparison below supersedes that pending status for five standard metrics. Private metric/HR mapping remains pending; no capture is running.

### Display comparison verified: 2026-11-08

The user supplied two worksheet observations for the 2026-11-07 15:40 UTC capture. Both observations agree with both current packet candidates for weight, BMI, body fat, body water and muscle percentage within 0.05 of the respective displayed units. Because both candidates match the supplied values and timing notes are incomplete, numbered cycle-to-packet assignment is not unique. Do not force a one-to-one mapping.

Verified factors on these samples: weight uint16 × 0.005 kg; BMI × 0.1; body-fat and muscle percentages × 0.1; water-mass uint16 × 0.005 kg, then water mass / paired weight × 100 to obtain percent. This corrects reliance on the BF600 prose's 0.01 kg claim for BF990 decoding. Broader device/packet variants are not established by two similar observations.

An offline decoder/comparison command now exists. It accepts only the observed metric weight flags 0E/15-byte layout and body flags 0398/14-byte layout, validates boundaries, preserves raw bytes, avoids orphan/duplicate body associations, retains private packets undecoded, and leaves HR null. All-zero body payloads remain unavailable rather than becoming valid zero-valued physiology. Other flags/layouts generate warnings; this is not a universal Bluetooth decoder.

Private results: `database/analysis/observations-20261108.json` and its readable `.md` sibling. Six weight records decoded with zero warnings; both worksheet entries agree on all five metrics, with zero unique cycle assignments. Console/public documentation contains no actual health values. Command:

```bash
bash scripts/decode.sh database/captures/setup-20261107T153953-843965Z.jsonl --observations database/observations.md
```

Default outputs are unique local files under ignored `database/analysis/`; explicit existing output paths are not overwritten. No Bluetooth session or device writes were performed for this analysis.

### Heart-rate clarification

The user reports HR was unavailable in these cycles but had worked previously. Record this as an intermittent unsuccessful reading, not absent device capability. The observed standard packet layout has no HR field; private metric mapping is not yet identified. A previous valid HR could still exist in undecoded private/history packets. No packet-level HR error code has been identified, and null is not zero.

The [official manual, English page 13](https://res.cloudinary.com/beurer/image/upload/v1793003486/stibo-live/10379_BF990_2026-10-15_04_IM1_BEU.pdf) describes no HR/HR-- as failed HR measurement and recommends barefoot contact, correct hand-electrode grip, and remaining still through completion. The exact cause here is unknown. Do not attribute the failure to Bluetooth or diagnose a hardware problem from these observations. A future known successful displayed HR, with timestamp, is needed to validate candidate private fields.

### Validation

33 unit tests and the decoder-launcher syntax check pass. Decoder tests use synthetic values only, covering factors, raw retention, unknown/invalid dates, unsupported flags/lengths, unavailable body/HR, frame-pairing boundaries, current/history classification, comparison ambiguity, decimal-comma parsing and compact number-plus-kg notation.

### Android project preparation

Git has been initialized. Linux launcher scripts are now under `scripts/`; the Python package remains under `src/`. `codex-resume.sh` resumes the current session. `android/` contains an application skeleton, not a functional measurement app. Android Studio, SDK and Gradle are installed on this host. Implement BLE and safe user lifecycle first, preserving the verified protocol constraints above, then storage, retention, charts, and share/restore. The 33 existing Python tests passed after launcher relocation. No hardware session was performed.

Android setup is now documented in [DEVELOPMENT.md](DEVELOPMENT.md), with a pinned bootstrap installer and Gradle wrapper. AGP 9.1.1/Gradle 9.3.1/API 36 built the debug skeleton successfully; hardware implementation remains. The local Codex resume script is ignored for publication; AI documentation is included.

Android Studio and SDK command-line tools installed on this host after a first `/tmp` space failure; bundled Java 25.0.3 runs. The user accepted the SDK license and installed platform API 36 revision 2, build tools 36.0.0 and platform tools 37.0.1. `bash scripts/build-android.sh` passed assembleDebug on the network-share checkout; the SDK XML version warning was nonfatal. APK: `android/app/build/outputs/apk/debug/app-debug.apk`. No phone or hardware test was performed.

An API 36 emulator was installed and launched on 2026-11-08. The debug skeleton was installed and its placeholder activity reached the foreground; the emulator remains running. KVM was available on the host, and automatic graphics fell back to software. AVD creation reported a missing devices.xml despite producing a usable AVD. See DEVELOPMENT.md for repeat commands. The activity does not yet implement measurements or other requested app features.

Android UI now has a navigation preview for current values, diagrams and settings. Scale connection, enumeration, registration, storage, repeat and backup are not implemented; the disabled controls do not perform device operations. Scale-side user enumeration and deletion are unverified and must not be guessed. Build and emulator validation should be checked after the latest UI change.

The navigation preview built successfully and was installed and launched on the API 36 emulator. No Android scale interaction or storage validation was performed.

### Household user requirements

Household members agree which scale index belongs to each person. The app should list the scale’s available user indices and offer Add user. On a new phone the user chooses an index and provides a phone-local display name; the app should verify the selected profile by date of birth. If the user is demonstrably absent, offer registration. Allow modifying user data through settings; scale-side deletion is deferred. Index enumeration, verifying an existing profile on a new phone, recovery/transfer of the consent code, and safe update behavior remain unverified. Do not equate an unknown or inaccessible slot with an empty slot, and preserve the pending-registration safeguard. These are requirements and open protocol questions, not implemented functionality.

### Other-model protocol candidates

The BF600 reference describes a user-list operation, deletion of the selected user, pending-data advertisements, clock setting and other operations. Their details and staged verification plan are in [BF990 protocol](../docs/BF990-protocol.md#other-model-commands-to-investigate-unverified-on-bf990). None of those additional behaviors is established on BF990; observed FFFF differs from the BF600 private service FFF0. Deletion is destructive and must only be investigated with a disposable user and explicit coordination. No new device operations were performed.
