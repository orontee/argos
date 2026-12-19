====
News
====

All notable changes to this project will be documented in this file.

The format is based on `Keep a Changelog
<https://keepachangelog.com/en/1.0.0/>`_, and this project adheres to
`Semantic Versioning <https://semver.org/spec/v2.0.0.html>`_.

[Unreleased]
============

Added
-----

Changed
-------

Removed
-------

[1.19.7] - 2026-12-19
=====================

Added
-----

- Add throttling to Musicbrainz requests `#222
  <https://github.com/orontee/argos/issues/222>`_

[1.19.6] - 2026-12-19
=====================

Changed
-------

- Update of Flatpak dependencies and runtime `#221
  <https://github.com/orontee/argos/issues/221>`_

[1.19.5] - 2026-10-03
=====================

Changed
-------

- New minor fixes related to Debian packaging `#208
  <https://github.com/orontee/argos/issues/208>`_

[1.19.4] - 2026-10-02
=====================

Changed
-------

- Minor fixes related to Debian packaging `#213
  <https://github.com/orontee/argos/issues/213>`_, `#214
  <https://github.com/orontee/argos/issues/214>`_, `#215
  <https://github.com/orontee/argos/issues/215>`_, `#216
  <https://github.com/orontee/argos/issues/216>`_, `#218
  <https://github.com/orontee/argos/issues/218>`_, `#219
  <https://github.com/orontee/argos/issues/219>`_

[1.19.3] - 2026-09-27
=====================

Added
-----

- Man page `#212 <https://github.com/orontee/argos/issues/212>`_

[1.19.2] - 2026-09-26
=====================

Added
-----

- Clarification of SVG license `#210
  <https://github.com/orontee/argos/issues/210>`_

[1.19.1] - 2026-06-21
=====================

Changed
-------

- Fix metadata validation and check validity in CI workflow `#209
  <https://github.com/orontee/argos/issues/209>`_

[1.19.0] - 2026-06-21
=====================

Changed
-------

- Fix unsafe use of markup language in labels of information page `#205
  <https://github.com/orontee/argos/issues/205>`_


- Fix runtime error with Python 3.14 after API change `#207
  <https://github.com/orontee/argos/issues/207>`_

Removed
-------

- Removed DEB packaging `#208
  <https://github.com/orontee/argos/issues/208>`_

[1.18.0] - 2026-05-04
=====================

Added
-----

- Color logs depending on level  `#206
  <https://github.com/orontee/argos/issues/206>`_

- Support for Mopidy 4.0  `#204
  <https://github.com/orontee/argos/issues/204>`_

[1.17.0] - 2026-04-05
=====================

Changed
-------

- Update Github actions  `#153
  <https://github.com/orontee/argos/issues/153>`_

- Welcome dialog is shown at most once `#196
  <https://github.com/orontee/argos/issues/196>`_

- Scale album and track images when main window is resized `#191
  <https://github.com/orontee/argos/issues/191>`_

- Fix possible exceptions when browsing library due to integer
  conversion errors `#200
  <https://github.com/orontee/argos/issues/200>`_

- Update of Flatpak runtime and dependencies `#194
  <https://github.com/orontee/argos/issues/194>`_

[1.16.0] - 2025-05-01
=====================

Added
-----

- Information page displays artist name and album image
  `#172 <https://github.com/orontee/argos/issues/172>`_

- Russian translations
  `#192 <https://github.com/orontee/argos/issues/192>`_


[1.15.0] - 2024-12-08
=====================

Added
-----

- Spanish and Tamoul translations `#187
  <https://github.com/orontee/argos/issues/187>`_

Changed
-------

- Update Gnome runtime and other dependencies `#186
  <https://github.com/orontee/argos/issues/186>`_

- Add track image to desktop notification and set a 5s timeout `#185
  <https://github.com/orontee/argos/issues/185>`_

- Weblate is used to host translations `#179
  <https://github.com/orontee/argos/issues/179>`_

- Support playlists without date of last modification `#177
  <https://github.com/orontee/argos/issues/177>`_

- Check whether Mopidy server is reachable `#181
  <https://github.com/orontee/argos/issues/181>`_


[1.14.0] - 2024-07-20
=====================

Added
-----

- Scan local network for Mopidy HTTP services, and propose to use such
  service address when one has been discovered `#175
  <https://github.com/orontee/argos/issues/175>`_

- Apply user custom styles found at ``.config/argos/style.css`` `#173
  <https://github.com/orontee/argos/issues/173>`_

- Home button in title bar to go back to library's default directory
  `#169 <https://github.com/orontee/argos/issues/169>`_

Changed
-------

- Update of Flatpak runtime and dependencies `#178
  <https://github.com/orontee/argos/issues/178>`_

- Welcome dialog now opens the preferences dialog on validation `#176
  <https://github.com/orontee/argos/issues/176>`_

- CLI argument to hide close button `#174
  <https://github.com/orontee/argos/issues/174>`_

- The exposed action ``update-library`` now takes a parameter to
  specify the URI of the directory to update `#149
  <https://github.com/orontee/argos/issues/149>`_

- The back button now behaves as hierarchy traversal, not history
  (sure I am not clear with that formulation 😔) `#171
  <https://github.com/orontee/argos/issues/171>`_

- Moved album and artist information from popover to the left panel
  `#170 <https://github.com/orontee/argos/issues/170>`_

- Improved speed of library filter `#166
  <https://github.com/orontee/argos/issues/166>`_

- Fixed filtering text is not kept when browsing an album details `#167
  <https://github.com/orontee/argos/issues/167>`_

- Playlist names aren't elided at an arbitrary length anymore `#162
  <https://github.com/orontee/argos/issues/162>`_

[1.13.0] - 2023-12-31
=====================

Added
-----

- Missing dependency in DEB package `#157
  <https://github.com/orontee/argos/issues/157>`_

- Button to change tracks order in tracks view `#156
  <https://github.com/orontee/argos/issues/156>`_

- Display volume button on playing box (if it makes sense to control
  volume) `#145 <https://github.com/orontee/argos/issues/145>`_

- Dialog to enter name of playlist to create `#45
  <https://github.com/orontee/argos/issues/45>`_

Changed
-------

- Ctrl+W close the application window, Escape closes the preferences
  dialog (like other dialogs) `#155
  <https://github.com/orontee/argos/issues/155>`_

- Lower page step of volume button scale for fine tuning volume  `#145
  <https://github.com/orontee/argos/issues/145>`_

- CSS name of track length box has been changed from
  ``track_length_box`` to ``track-length-box``; CSS name of volume buttons
  is set to ``condensed-playing-box-volume-button`` and
  ``playing-box-volume-button`` `#145
  <https://github.com/orontee/argos/issues/145>`_

- Fix possible exception when exiting directory containing albums
  `#144 <https://github.com/orontee/argos/issues/144>`_

[1.12.0] - 2023-05-11
=====================

Added
-----

- Playlist tracks use names set in playlists `#137
  <https://github.com/orontee/argos/issues/137>`_

- Download images for directories `#136
  <https://github.com/orontee/argos/issues/136>`_

Changed
-------

- Fix type error while sorting library `#139
  <https://github.com/orontee/argos/issues/139>`_

- Various minor fixes applied while writing automatic tests `#138
  <https://github.com/orontee/argos/issues/138>`_

Removed
-------

- Image requests aren't cached anymore since images are written to
  file system `#140 <https://github.com/orontee/argos/issues/140>`_

[1.11.0] - 2023-03-02
=====================

Added
-----

- Added Dutch translation `#135
  <https://github.com/orontee/argos/issues/135>`_

[1.10.0] - 2023-02-26
=====================

Added
-----
- Complete actions exposed through D-Bus `#134
  <https://github.com/orontee/argos/issues/134>`_
- Progress bar to track directory completion progress `#132
  <https://github.com/orontee/argos/issues/132>`_
- Choice to randomly generate a tracklist with length constraint `#131
  <https://github.com/orontee/argos/issues/131>`_
- Setting for the strategy used to select random tracks (default to random disc
  tracks) `#130 <https://github.com/orontee/argos/issues/130>`_

Changed
-------
- Avoid running concurrent tasks browsing the same directory `#133
  <https://github.com/orontee/argos/issues/133>`_
- Removing selected tracks don't remove all tracks when empty selection
  `#128 <https://github.com/orontee/argos/issues/128>`_
- Fix parse error when saving playlists that haven't been loaded `#128
  <https://github.com/orontee/argos/issues/128>`_
- Smarter dates in history playlist `#129
  <https://github.com/orontee/argos/issues/129>`_

[1.9.0] - 2023-01-30
====================

Added
-----
- Delete keys remove tracks from tracklist or playlist `#118
  <https://github.com/orontee/argos/issues/118>`_
- Browsing a directory with tracks only now displays a view with usual
  actions on tracks `#125 <https://github.com/orontee/argos/issues/125>`_
- A generic backend is added to display any directory `#123
  <https://github.com/orontee/argos/issues/123>`_

Changed
-------
- Only albums handled by Mopidy-Podcast are filtered out from random choice
  candidates `#123 <https://github.com/orontee/argos/issues/123>`_
- The Tracks directory exposed by Mopidy-Local isn't hidden anymore (better
  configure Mopidy-Local, see configuration key named ``directories``) `#123
  <https://github.com/orontee/argos/issues/123>`_
- Refresh library updates visited directory `#115
  <https://github.com/orontee/argos/issues/115>`_

[1.8.0] - 2023-01-16
====================

Added
-----
- HTTP session can use a SQLite cache when library
  ``aiohttp_client_cache`` is installed `#111
  <https://github.com/orontee/argos/issues/111>`_
- Generic library browser supporting Mopidy-File `#110
  <https://github.com/orontee/argos/issues/110>`_
- Support for Mopidy-SomaFM `#107
  <https://github.com/orontee/argos/issues/107>`_

Changed
-------
- Library browsing execute in a task to allow other tasks to run `#57
  <https://github.com/orontee/argos/issues/57>`_
- Default is now to enable all backends `#110
  <https://github.com/orontee/argos/issues/110>`_
- Artist name is extracted from album name for Mopidy-Bandcamp albums
  `#110 <https://github.com/orontee/argos/issues/110>`_

Removed
-------
- Recent playlist has been removed since Mopidy-Local exposes
  directories for last month and last week additions `#110
  <https://github.com/orontee/argos/issues/110>`_

[1.7.0] - 2022-12-31
====================

Added
-----
- Click on a disc number separator selects the corresponding album
  tracks `#108 <https://github.com/orontee/argos/issues/108>`_
- Information service collecting abstracts of album and artist pages
  from Wikipedia `#78 <https://github.com/orontee/argos/issues/78>`_

Changed
-------
- Take user locale into account when comparing strings `#105
  <https://github.com/orontee/argos/issues/105>`_
- Display close button in titlebar when window isn't fullscreen `#104
  <https://github.com/orontee/argos/issues/104>`_

[1.6.0] - 2022-12-12
====================

Added
-----
- Support fullscreen `#102
  <https://github.com/orontee/argos/issues/102>`_
- Display album name in bottom widget  `#101
  <https://github.com/orontee/argos/issues/101>`_
- Display time position in bottom widget `#94
  <https://github.com/orontee/argos/issues/94>`_

Changed
-------
- Labels automatically elide text `#99
  <https://github.com/orontee/argos/issues/99>`_
- Fix history playlist displaying more than "history max length" tracks `#97
  <https://github.com/orontee/argos/issues/97>`_

Removed
-------
- Removed ``start-maximized`` setting (use window's menu to toggle
  window state which is automatically restored at startup or use the
  new setting ``start-fullscreen``) `#102
  <https://github.com/orontee/argos/issues/102>`_

[1.5.0] - 2022-12-05
====================

Added
-----
- Bottom widget showing playing state `#93
  <https://github.com/orontee/argos/issues/93>`_
- Preference dialog switch to activate dark theme `#89
  <https://github.com/orontee/argos/issues/89>`_
- Add button to title bar to change album sort order `#85
  <https://github.com/orontee/argos/issues/85>`_
- New "by last modified date" entry in album sort choices `#84
  <https://github.com/orontee/argos/issues/84>`_
- Display disc numbers in album track list `#82
  <https://github.com/orontee/argos/issues/82>`_
- Display date in history playlist `#81
  <https://github.com/orontee/argos/issues/81>`_
- Setting to change size of images in albums window `#77
  <https://github.com/orontee/argos/issues/77>`_

Changed
-------
- Preference dialog switch to start maximized, replace command line option `#90
  <https://github.com/orontee/argos/issues/90>`_
- Use dialog to display random chosen album before enqueuing `#88
  <https://github.com/orontee/argos/issues/88>`_
- Don't clear albums search filter when entering album details page
  (reopened) `#46 <https://github.com/orontee/argos/issues/46>`_
- Center vertically playing track image and album image `#87
  <https://github.com/orontee/argos/issues/87>`_
- Toggle visibility of title bar search and sort buttons on main page change `#85
  <https://github.com/orontee/argos/issues/85>`_
- Fix duplicated tracks for albums handled by ``MopidyPodcastBackend``
  `#83 <https://github.com/orontee/argos/issues/83>`_
- Reorganize preferences dialog `#77
  <https://github.com/orontee/argos/issues/77>`_
- History playlist can contain duplicated tracks `#80
  <https://github.com/orontee/argos/issues/80>`_

Removed
-------
- Remove "needs attention" support since playback state is now always
  visible `#93 <https://github.com/orontee/argos/issues/93>`_
- Remove album sort choice from preferences dialog `#86
  <https://github.com/orontee/argos/issues/86>`_

[1.4.0] - 2022-10-19
====================

Added
-----
- German translation `#63
  <https://github.com/orontee/argos/issues/63>`_
- Welcome dialog for users to direct users to the preferences dialog `#43
  <https://github.com/orontee/argos/issues/43>`_
- CSS identifiers to allow for style customization  `#72
  <https://github.com/orontee/argos/issues/72>`_
- Display labels with links when tracklist is empty `#71
  <https://github.com/orontee/argos/issues/71>`_
- Fix playlist widgets sensitivity in preferences dialog `#70
  <https://github.com/orontee/argos/issues/70>`_
- Display placeholder for empty tracks box of playlist `#61
  <https://github.com/orontee/argos/issues/61>`_

Changed
-------
- Simplify playlists box layout `#74
  <https://github.com/orontee/argos/issues/74>`_
- Reorganize preferences dialog to fix album sort selection `#54
  <https://github.com/orontee/argos/issues/54>`_
- "Add stream to tracklist" action replaces "play stream" action, and
  choice is given to play stream immediately or not `#68
  <https://github.com/orontee/argos/issues/68>`_
- Complete desktop and AppStream metadata file `#62
  <https://github.com/orontee/argos/issues/62>`_
- Handle tracks without name `#66
  <https://github.com/orontee/argos/issues/66>`_
- Lazy load of playlist descriptions `#61
  <https://github.com/orontee/argos/issues/61>`_

[1.3.0] - 2022-09-17
====================

Added
-----
- Restore application window state at startup `#52
  <https://github.com/orontee/argos/issues/52>`_
- Document software architecture `#51
  <https://github.com/orontee/argos/issues/51>`_
- New setting to exclude backends from random album selection `#44
  <https://github.com/orontee/argos/issues/44>`_

Changed
-------
- Fix sensitivity of play and add buttons in playlist view `#59
  <https://github.com/orontee/argos/issues/59>`_
- Force update of current tracklist track identifier to synchronize
  views `#56 <https://github.com/orontee/argos/issues/56>`_
- Don't automatically select first album track `#53
  <https://github.com/orontee/argos/issues/53>`_

[1.2.0] - 2022-08-30
====================

Added
-----
- Start documentation page `#12
  <https://github.com/orontee/argos/issues/12>`_
- Support download of images with ``http`` URI scheme `#48
  <https://github.com/orontee/argos/issues/48>`_
- Support for Mopidy-Jellyfin backend `#48
  <https://github.com/orontee/argos/issues/48>`_

Changed
-------
- Make sure descriptions of static albums are collected only once `#49
  <https://github.com/orontee/argos/issues/49>`_
- Default is now to enable backend for Mopidy-Local `#43
  <https://github.com/orontee/argos/issues/43>`_
- Limit size of request to fetch album images URIs `#48
  <https://github.com/orontee/argos/issues/48>`_

[1.1.2] - 2022-08-26
====================

Changed
-------
- Listen to key events with Mod1 and Shift modifiers `#47
  <https://github.com/orontee/argos/issues/47>`_
- Don't clear albums search filter when entering album details page `#46
  <https://github.com/orontee/argos/issues/46>`_

[1.1.1] - 2022-08-21
====================

Changed
-------
- Remove usage of stock icon for the application icon `#12
  <https://github.com/orontee/argos/issues/12>`_
- Upgrade version of Flatpak runtime version  `#12
  <https://github.com/orontee/argos/issues/12>`_

[1.1.0] - 2022-08-21
====================

Added
-----
- Add a stream URI to the tracklist `#38
  <https://github.com/orontee/argos/issues/38>`_
- Play or enqueue a track selection `#33
  <https://github.com/orontee/argos/issues/33>`_
- Option to disable/enable Mopidy backends in preference dialog `#23
  <https://github.com/orontee/argos/issues/23>`_
- Option to disable/enable history and recent additions playlists in
  preference dialog `#20
  <https://github.com/orontee/argos/issues/20>`_
- CLI argument to hide album search widget `#15
  <https://github.com/orontee/argos/issues/15>`_
- Automatically hide volume button when Mopidy mixer is disabled `#16
  <https://github.com/orontee/argos/issues/16>`_
- Virtual playlists for recently added and recently played tracks `#4
  <https://github.com/orontee/argos/issues/4>`_
- Listen to playlists related events `#1 <https://github.com/orontee/argos/issues/1>`_
- Support desktop notifications `#2
  <https://github.com/orontee/argos/issues/2>`_

Changed
-------
- Computation of album artist name `#39
  <https://github.com/orontee/argos/issues/39>`_
- Album cover don't show up for albums discovered after user clicked
  on "refresh album library" `#31
  <https://github.com/orontee/argos/issues/31>`_
- Album details page shouldn't display previously selected album
  details temporarily `#28
  <https://github.com/orontee/argos/issues/28>`_
- Window height isn't constant `#27
  <https://github.com/orontee/argos/issues/27>`_
- Entering album details page twice shows wrong album details `#26
  <https://github.com/orontee/argos/issues/26>`_
- Playlist and albums browse happen too early `#9
  <https://github.com/orontee/argos/issues/9>`_

Removed
-------
- Remove hardcoded URI from support for Mopidy-Podcast `#19
  <https://github.com/orontee/argos/issues/19>`_

[1.0.0] - 2022-05-22
====================

First version with most notable features:

- Library browser populated with albums from Mopidy-Local,
  Mopidy-Bandcamp and Mopidy-Podcast
- View of Mopidy-M3U playlists
- Playback state & tracklist view
