# Changelog

All notable changes to YARD are documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

`hemtt publish` uses the entry for the current version (`addons/main/script_version.hpp`) as the Steam Workshop change note.

## [Unreleased]

### Changed

- The Creator DLC terrain data (Global Mobilization, S.O.G. Prairie Fire, Western Sahara, CSLA Iron Curtain, Spearhead 1944) is now a separate download per DLC, `@yard_terrain_<dlc>`: YARD's download is about 72 MB instead of 337 MB. Load the matching one to have terrain in signal calculations on those maps.
- Terrain downloads use lossless compression. Use the matching YARD extension to load them. Existing uncompressed `.fakewrp` files still work.

### Fixed

- Signal on the Spearhead 1944 expansion terrains (Carentan, Utah Beach) didn't use their terrain data.

## [3.1.2] - 2026-12-20

### Fixed

- The Windows extension didn't load on servers and PCs without the Visual C++ Redistributable (since 3.1.1).
- Players who started spectating before they connected to the voice server weren't treated as spectators, and players not connected to voice could be treated as spectators instead.

## [3.1.1] - 2026-12-19

### Fixed

- Some players heard everyone without direction, distance or radio effects for a whole mission: they could get stuck in the briefing's audio mode.
- Players couldn't connect to the voice server in missions that restrict remote execution (`CfgRemoteExec`).
- A push-to-talk key held when a mission ended kept transmitting in the next mission.
- Push-to-talk could stay on after the key was released, e.g. when the radio was gone or someone else stopped transmitting on the same shared radio.
- Zeus speaking from the camera often couldn't be heard when their unit was far away.
- With two radios on the same channel, both used the signal of whichever got its result first, ignoring the other one's antenna and sensitivity.
- The first moment of a radio transmission had no signal quality, and changes in quality came one update late.
- Radios could be reset to a new ID and default settings while someone still had them, e.g. after being missed for a moment when moved between containers, or when inside a vest in a backpack.
- With the headset lowered, a radio got quieter with each person transmitting on it at the same time.
- Voices could stay muffled or flicker after a wall or object was no longer in the way.
- Swimmers at the surface were cut off when a wave trough took them below sea level.
- After overlapping transmissions, radios skipped the end sound and the next transmission's start sound.
- Wrong lower frequency limits in the ACE Arsenal for the BF-888S, SEM 52 SL and SEM 70, and a wrong upper limit for the BF-888S.
- Vehicle rack radios stopped working, or stayed listed after walking away, when a player respawned or switched units while their old body or unit was still in a vehicle.
- Changing a radio's channel while someone was transmitting reset their language to the default one (Babel).
- The intercom push-to-talk wasn't stopped when switching seats.
- Radios added to a container with `acre_sys_server_fnc_addComponentCargo` were never created.
- Some API functions (e.g. `acre_api_fnc_getVehicleRacks`, `acre_api_fnc_getMountedRackRadio`) returned nothing instead of an empty or `false` value when they failed.

## [3.1.0] - 2026-12-05

### Added

- **Voice quality** server setting (YARD Voice Server): Low, Standard, High or Highest (24 to 56 kbit/s per speaker).
- Automatic gain control, on by default, with settings for its target level and maximum boost (YARD addon options).

### Changed

- Voice is clearer: it's sent at 40 kbit/s with the full audio range by default (*High*). Before, it was 24 kbit/s, which often meant only up to 8 kHz.

### Fixed

- The AN/PRC-148's alternate display showed the receive CTCSS tone as the transmit tone too.
- `acre_api_fnc_babelAddLanguageType` accepted an empty language name.
- `acre_sys_components_fnc_sendComponentMessage`, used by mods to message a connected component, failed with a script error.

## [3.0.3] - 2026-11-30

### Fixed

- Radio transmissions couldn't be heard: every signal calculation failed (`Extension call signal:process … failed (312)`) because the omnidirectional radios setting reached the extension as a number. The signal map debug tool failed the same way.
- A script error (`Reserved variable in expression`, `fnc_remoteStartSpeaking.sqf`) whenever another player started speaking directly instead of on a radio.

## [3.0.2] - 2026-11-30

### Fixed

- Linux dedicated servers on older distros (glibc before 2.43) couldn't load the extension (`Call extension 'yard' could not be loaded:`). It now needs glibc 2.28 or newer.

## [3.0.1] - 2026-11-29

### Fixed

- Push-to-talk and the microphone mute key didn't work in spectator.
- The YARD Voice page on the map was added again after every respawn.

## [3.0.0] - 2026-11-28

First release of YARD, based on ACRE2 2.14.0.

### Added

- Built-in voice: the Arma server hosts the voice server, so no TeamSpeak or plugin is needed. Set the public address in the YARD Voice Server settings and open UDP port 9987.
- Voice activation with noise suppression and speech detection, or push-to-talk for direct speech.
- Microphone and speaker selection, a microphone test, a mute key (Ctrl+Shift+M), a push-to-talk release delay, and hearing yourself on your other radios.
- A YARD Voice page on the map: connection, latency, packet loss and who you're hearing.
- Linux dedicated server support.
- `acre_api_fnc_getAudioDevices`, `acre_api_fnc_getMicrophoneLevel` and `acre_api_fnc_openMicrophoneTest`.

### Changed

- One extension, `yard_x64.dll` / `yard_x64.so`, replaces ACRE2's signal extension and TeamSpeak plugin.
- The signal map debug tool works without ACRE2's developer tools.

### Fixed

- Longley-Rice (ITM) used placeholder `cos`/`sin` functions that returned -1.
- Longley-Rice (ITM) was given antenna heights above sea level instead of above the ground. ITM signals are now much weaker than in ACRE2.
- LOS Multipath results depended on what had been computed before.

### Removed

- TeamSpeak channel switching and the other TeamSpeak-only settings.
