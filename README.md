# Kodi Drive Repository

Install the [repository ZIP](https://raw.githubusercontent.com/Flashlab2/repository.kodidrive/main/zips/repository.kodidrive/repository.kodidrive-0.0.1.zip) once. Refresh repositories in Kodi, then choose Install from repository → Kodi Drive Repository → Look and feel → Skin → Kodi Drive Calibration.

Version 0.0.6 adds Volgende aflevering for JellyCon Next Up. Kijk verder retries separate movie and episode lists if JellyCon Resume yields no recognized playback links. Disney+ stays in Kijk verder. Sign in through JellyCon and SlyGuy Disney+ and enable Disney+ Sync Playback. Reopen Kijk verder to refresh. The hub asks both installed add-ons for their lists and hands playback back to them. Results alternate by source when available together. Resume behavior depends on the add-ons. This is a device test.

For Invoertest, use the Home button labeled Invoertest. Tap Testknop, then try the dial while parked. Sluiten or Back exits. Only Kodi actions reaching the open dialog are visible. The input test does not save or transmit input. Check the corner guides at 0 (grey), 24 (amber), 48 (mint) and 64 (blue) design units. Check the physical corners for clipping. It targets the Kodi 21.2 Omega GUI API. Test on the phone first and only while parked. Allow the confirmation to expire if unusable. To switch back, choose Interface / Skin → Skin → Skin → Estuary. After switching displays try Reload skin, then restart Kodi if dimensions are stale.

Derived from [Estuary 21.2-Omega](https://github.com/xbmc/xbmc/tree/21.2-Omega/addons/skin.estuary) by phil65 and Ichabod Fletchman. The ZIP includes the editable skin XML, media, changes and notices. Estuary code is GPL v2 and artwork CC BY-SA 4.0. Font notices are in fonts/.

Maintainers run `python3 bootstrap.py` to verify the bootstrap and refresh the index, or `python3 publish.py path/to/skin.kodi.drive-X.Y.Z.zip` after build validation. Commit ZIP, index and exact-byte MD5 together. Keep existing versions immutable. Kodi checks for index changes and compares add-on versions independently. No repository version bump is needed for a new skin.
