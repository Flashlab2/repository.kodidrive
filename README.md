# Kodi Drive Repository

Install the [repository ZIP](https://raw.githubusercontent.com/Flashlab2/repository.kodidrive/main/zips/repository.kodidrive/repository.kodidrive-0.0.1.zip) once. Refresh repositories in Kodi, then choose Install from repository → Kodi Drive Repository → Look and feel → Skin → ParkView.

Version 0.3.7 matches the reference with a single glass edge, broad diagonal reflection, no focus tint, controlled HBO cover fill and Disney scene labels. Fully exit and restart Kodi after updating. Version 0.3.6 introduces layered optical glass, equal vertical shelf spacing and HBO Max background-first artwork when available. Fully exit and restart Kodi after updating. Version 0.3.5.2 softens ribbon highlights, separates the shelves, hard-disables overlay logos and marks the active art key in the Artwork test. Fully exit and restart Kodi after updating. Version 0.3.5.1 preserves provider thumbnails, removes separate title logos, tightens the 16:9 shelf layout and clarifies ribbon folds. Restart Kodi after updating. Version 0.3.3 fixes preview borders, masks card corners and prefers clean backdrops behind logos. Open weather settings from Home if weather is missing. Restart Kodi after updating.

Version 0.3.2 adds glass frames, dynamic row headings, adjacent row previews and the Kodi weather location. Restart Kodi once after updating.

Version 0.3.1 adds nine redesigned ribbons and matching progress bars. HBO uses white for contrast.

Version 0.3.0 brings brushed graphite Home, provider ribbons, finite carousels and a profile-local session cache. Find services, management, calibration and refresh under the gear. Restart Kodi once after upgrading from 0.2.x. Test while parked.

Version 0.2.8 replaces the old Home menu with ParkView. Calibration → Home returns to the dashboard. Back stays at the root. NPO profile selection is under Beheer.

Version 0.2.7 aligns title logos with provider badges and limits their width while preserving aspect ratios.

Version 0.2.6 keeps neighbouring cards visible at the edges during dragging, reversal and settling. Test while parked.

Version 0.2.5 moves the entire card row together and checks for touch input more frequently. Test while parked.

Version 0.2.4 reuses card artwork while scrolling and adjusts frame timing and deceleration. Test while parked.

Version 0.2.3 adds speed-dependent horizontal scrolling after release. Drag again to interrupt it. Test while parked.

Version 0.2.2 lets you drag through multiple cards and reverse direction without lifting your finger. ParkView hides the previous Home screen while open. Test while parked.

Version 0.2.1 adds slow single-finger drag recognition and circular rows. Test horizontal and vertical movements while parked.

Version 0.2.0 renames the skin ParkView while preserving its Kodi ID. Open ParkView for the category dashboard. Use the arrow buttons if gestures are unavailable. Tap the time limit to show videos that fit. Provider rows depend on enabled add-ons and their menus. Back returns to the previous home with Settings and Calibration. Test while parked.

Version 0.1.0 adds the first graphical home and landscape viewing shelf. Update the existing skin. Calibration and Settings remain on Home. More opens installed video add-ons. If cached titles have no artwork, use Refresh. Use while parked.

Version 0.0.15 adds Beheer → Diensten testen for installed HBO Max, Netflix, YouTube and F1 TV add-ons. Sign-in and playback depend on each provider. F1 TV is launch-only here. The jimmiepsj fork stores credentials in its settings. No third-party add-ons are bundled.
Version 0.0.14 adds a native Invoertest with Test A/B/C, a Python comparison and Logboek. Test while parked. Session history records Kodi focus, selections and actions delivered to the Python test. It cannot identify raw vehicle inputs.

Version 0.0.13 loads Artwork sources one at a time and cancels pending requests when closing. A running add-on request can still finish. Please try Sluiten and Back while Artwork is loading.

Version 0.0.12 changes how Kijk verder, Artwork and Invoertest close and pauses new scheduled requests during modal dialogs. Please test closing while loading and reopening on Android.

Version 0.0.11 adds Beheer for source selection, video folders and refresh settings. Select your NPO Start profile again in Kijk verder. Supported title lists and item identifiers are cached locally per Kodi profile for up to 24 hours. Use Beheer → Cache wissen to clear them. Disney+ and custom folders load live. Generic folder playback and resume depend on the add-on.

Version 0.0.10 requests automatic resume from Kodi’s local bookmark for NPO Start playback. The same Kodi profile and Retrospect link are required. No cross-device synchronization is provided.

Kodi Drive includes an optional Retrospect NPO Start trial. Open Kijk verder → NPO Start and choose your profile for this Kodi session. Use the same button to disconnect. Entries marked map open folders. Resume support is unverified.

The skin includes Home → Artwork for a separate metadata and image test. Cycle titles with Vorige and Volgende. Use Volgende aflevering for JellyCon Next Up. Each image caption identifies the supplied Kodi key. Ontbreekt means no reference was supplied. Actual rendering requires a device test. For playback choose Kijk verder.

Kijk verder shows provider timings and displays results as they arrive. JellyCon titles and IDs may be reused for 45 seconds in Kodi Home memory scoped to the current Kodi profile, Jellyfin server and user. Other local Kodi add-ons can access Home properties. Disney+ reloads each time. The hub includes Volgende aflevering for JellyCon Next Up. Kijk verder retries separate movie and episode lists if JellyCon Resume yields no recognized playback links. Disney+ stays in Kijk verder. Sign in through JellyCon and SlyGuy Disney+ and enable Disney+ Sync Playback. Tap the active Kijk verder tab after loading to refresh both providers. The hub asks both installed add-ons for their lists and hands playback back to them. Results alternate by source when available together. Resume behavior depends on the add-ons. This is a device test.

For Invoertest, use the Home button labeled Invoertest. Tap Testknop, then try the dial while parked. Sluiten or Back exits. Only Kodi actions reaching the open dialog are visible. The input test does not save or transmit input. Check the corner guides at 0 (grey), 24 (amber), 48 (mint) and 64 (blue) design units. Check the physical corners for clipping. It targets the Kodi 21.2 Omega GUI API. Test on the phone first and only while parked. Allow the confirmation to expire if unusable. To switch back, choose Interface / Skin → Skin → Skin → Estuary. After switching displays try Reload skin, then restart Kodi if dimensions are stale.

Derived from [Estuary 21.2-Omega](https://github.com/xbmc/xbmc/tree/21.2-Omega/addons/skin.estuary) by phil65 and Ichabod Fletchman. The ZIP includes the editable skin XML, media, changes and notices. Estuary code is GPL v2 and artwork CC BY-SA 4.0. Font notices are in fonts/.

Maintainers run `python3 bootstrap.py` to verify the bootstrap and refresh the index, or `python3 publish.py path/to/skin.kodi.drive-X.Y.Z.zip` after build validation. Commit ZIP, index and exact-byte MD5 together. Keep existing versions immutable. Kodi checks for index changes and compares add-on versions independently. No repository version bump is needed for a new skin.
