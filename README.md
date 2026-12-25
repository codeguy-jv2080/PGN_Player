# PGN Player

A local Windows desktop player and trainer for PGN chess games. Open a file,
press Play, and watch its games continuously. Use Guess the Move to study the
recorded moves for White, Black, or both sides.

![PGN Player showing the chessboard, move notation, and game list](docs/images/game-list.png)

**Resize the panes:** Hover your mouse between the board and notation to
highlight the divider, then drag left or right. To resize the game list, hover
just above its search box to highlight the horizontal divider, then drag up or
down. The board automatically scales to the available space.

**More room for the board:** A narrow notation pane with the game list hidden.

![PGN Player with a large board, narrow notation pane, and highlighted vertical resize divider](docs/images/resizable-board-notation.png)

**More room for the game list:** An expanded game list with the horizontal resize
divider highlighted above its search box.

![PGN Player with an expanded game list and highlighted horizontal resize divider](docs/images/resizable-game-list.png)

## Demo

[![Watch the PGN Player demo on YouTube](https://img.youtube.com/vi/f0BgU_3JqvU/hqdefault.jpg)](https://youtu.be/f0BgU_3JqvU)

[Watch the 75-second narrated demo on YouTube](https://youtu.be/f0BgU_3JqvU).

## Windows downloads

Published Windows packages are listed on [GitHub Releases](https://github.com/codeguy-jv2080/PGN_Player/releases).
Locally built packages are written to `dist/`:

- **PGN Player Portable.zip** — extract the entire folder to a writable location,
  then run `PGN Player.exe`. Keep its `_internal` runtime folder and `edition.json`
  beside the executable. No Python installation is needed.
- **PGN Player Setup.exe** — per-user Windows installer, Start Menu shortcut,
  optional desktop shortcut, optional registration in Windows Open with for PGNs,
  and normal uninstall support. Windows lets you choose the default PGN app.
- **PGN Player Source.zip** — application source, tests, fixtures, build scripts,
  pinned dependency versions and license notices.
- **SHA256SUMS.txt** — SHA-256 checksums for the three packages.

Windows 10/11, 64-bit. The application works offline. It has no account, cloud
service, telemetry, embedded browser or chess-engine download dependency.

The current Windows builds are not code-signed. Windows SmartScreen or another
reputation-based security prompt may therefore appear on first launch or install.

## What's new

Since the first release, PGN Player has added:

- **Spoken moves (1.0.9)** — enable **View → Announce Moves** to follow games
  by ear with Microsoft David Desktop. This offline option is off by default.
- **Safer cached reopening and saved positions (1.0.8)** — lightweight content
  checks catch more changed PGNs without scanning the whole file on every open.
  Saved positions are checked against the game before restoring a move. Older
  indexes rebuild once as each file is next opened; preferences are preserved.
- **More reliable PGN parsing (1.0.8)** — recognize consecutive games without
  blank-line separators and recover supported malformed variations and internal
  blank lines while preserving the original PGN.
- **Chess960 compatibility (1.0.8)** — load and replay Chess960 games and handle
  Chess960 castling correctly during Guess the Move.
- **Chess-piece sounds** — move sounds and distinct capture sounds. Enable them
  through **View → Sound**.
- **Mouse-wheel navigation** — hover over the board and scroll down to advance
  or up to go back.
- **Numeric keypad controls** — navigate moves, switch games, and jump to the
  beginning or end.
- **Refreshed board and themes** — a classic brown chessboard with improved
  light and dark interface colors.
- **Hide/show notation** — hide the sidebar to give the board more room without
  interrupting playback or training.
- **Optional board coordinates** — show or hide the file letters and rank numbers.
- **Clearer variations** — alternative lines now appear separately with
  indentation, making them easier to follow.
- **Clear Recent Files** — clear the recent-file list without deleting your PGNs
  or settings.

For the full version history, see [GitHub Releases](https://github.com/codeguy-jv2080/PGN_Player/releases).

## Using the player

1. Open a `.pgn` using File → Open, Ctrl+O, or drag a file onto the window.
2. Select a game in the Games panel. Search names, events, openings or ECO codes;
   narrow by result. The game number always refers to the original file.
3. Use arrows or playback buttons to move through the game. Click notation to
   jump directly to a mainline or variation position. You can also use the
   [mouse wheel and numeric keypad](#mouse-wheel-and-keypad-navigation).
4. Press Space or Play for autoplay. Choose a move delay in the control bar.
   Automatic next-game continuation is enabled by default. Enable Loop playback
   beside it to repeat the current game, or the whole PGN when continuation is
   enabled. Preferences provide the pause between games and optional variation
   traversal.
5. Toggle Games to give more space to the board. Drag pane dividers to resize.
   Flip changes orientation, and the theme control switches light/dark mode.
   **Hide notation** hides the right-hand sidebar, including game details, and
   gives its space to the board. Use **Show notation** or **View → Show notation**
   to bring it back. Notation is visible by default; each edition remembers your
   choice and pane width. Toggling it leaves playback and Guess the Move running.

**View → Show board coordinates** separately shows or hides the **a–h** and
**1–8** labels around the board. Coordinates are shown by default, and each
edition remembers your choice. The board size and notation sidebar stay as they are.

**View → Announce Moves** reads forward moves aloud using Microsoft David Desktop,
an offline Windows voice. For example, Nf3 is spoken as “Knight F three.” Announcements
start off and are independent of piece sounds. Each edition remembers its choice.
Autoplay and automatic replies wait for speech to finish if needed. Stepping
manually interrupts the previous announcement. Guess the Move speaks only moves
that have been played on the board. David Desktop must be installed. The player
leaves your default Windows voice unchanged.

**View → Sound** enables recorded chess-piece sounds, with a distinct sound for captures.
Sound is off by default, and each edition remembers its own setting.
Sounds accompany forward moves in manual
navigation, autoplay, and Guess the Move. Loading games, rewinding, manual jumps
over moves, and incorrect guesses are silent. You can turn sound on or off during
playback without pausing it.

Choose **File → Export current game…** to save the selected game as a separate
PGN file, including its metadata, comments, and variations. The original PGN
remains unchanged.

**File → Recent files** remembers the 10 most recently opened PGNs. Choose
**Clear Recent Files** in that menu to empty the list for this edition. Your PGN
files, cached indexes, saved positions, and preferences are preserved.
Opening a file adds it to the list again, including automatic reopening if enabled.

The default move delay is two seconds and the between-game pause is one second.
Comments, NAGs, variations, metadata and FEN starting positions are supported.
Comments appear inline in the move list. View → Notation Font Size offers 10,
12, 14, 16 and 18 pt, with 12 pt as the default. Moves, comments, variations and
NAG symbols use the same selected size while keeping their colors and emphasis.
Changes apply immediately and are remembered for this edition. Ctrl++ and Ctrl+-
adjust the size; Ctrl+0 restores 12 pt. These shortcuts are inactive in text-entry
fields. Other interface text sizes stay unchanged, and resizing keeps the current
move in view without interrupting playback or Guess the Move.
The current move is highlighted and notation follows playback. Missing optional
metadata is omitted. Malformed games display useful warnings where recovery is
possible; the original PGN is never rewritten.

The first open builds and saves a PGN index. Later opens check the file's path,
size, modification time and file identity, plus small content samples before
reusing its offsets and headers. Each sample check reads at most **32 KiB**;
an ordinary saved-index reopen checks twice, reading at most **64 KiB** of the
PGN regardless of its size. It does not rescan the whole file or parse every
game. Games still load only when selected, with at most eight parsed games kept
in memory. Loading a saved index uses a brief status message; full indexing
progress appears only when an index must be built.

Detected changes or invalid offsets trigger a background rebuild. Saved positions
also check the selected game's content identity before restoring a move. Small
samples cannot detect every edit between sampled areas when file metadata is
preserved. An already loaded game remains an in-memory snapshot during playback;
move-by-move navigation does not reread the source. See the
[cache validation details and limits](docs/ARCHITECTURE.md#cache-validation-and-resume-integrity).

### Mouse wheel and keypad navigation

With the pointer over the board squares, **scroll up for the previous move** or
**scroll down for the next move**. Each standard wheel notch moves one ply
(one player's move). Notation and the game list still scroll normally when the
pointer is outside the board.

Use the physical numeric keypad with **Num Lock on or off**:

| Key | Action |
| --- | --- |
| Numpad 8 | Next game |
| Numpad 2 | Previous game |
| Numpad 4 | Previous move |
| Numpad 6 | Next move |
| Numpad 7 | Starting position of the current game |
| Numpad 9 | Last position in the current line, including a selected variation |

The regular number row keeps its normal behavior. Keypad navigation is inactive
while typing in search boxes or editing other controls, and existing keyboard
shortcuts still work.

These controls use the same navigation as the playback buttons. Move navigation
stops at the beginning or end of the current line; game navigation stops at the
first or last game without wrapping. Manual navigation pauses autoplay; press
Play or Space to resume when Guess the Move is off. Guess the Move stays active
while navigating, preserving the selected side and variation setting while
continuing to hide upcoming notation.

### Large-file testing

Tested indexing and cached reopening with a **5.08 GB PGN containing 5,591,913
games**, including loading sampled games. Indexing peaked at approximately
**12.9 GiB of RAM**. Performance and memory requirements vary by hardware and
PGN contents.

![PGN Player showing game 8,339,594 of 8,339,604](docs/images/large-file-example.png)

Additional playback check: opened and played games from a PGN containing
**8,339,604 games**. The screenshot shows game **8,339,594**.

### Guess the Move

Choose White, Black or Both. Future notation and annotations are concealed.
Click a piece and its destination, or drag it, to submit a move. Promotions offer
a piece choice. A recorded move is correct; a different legal move is incorrect,
without any engine judgment. The recorded answer is shown and Continue advances
along that line. Illegal attempts do not affect the score. In one-color modes,
the recorded opponent reply is automatic. Reset clears only session statistics.

Enable variation acceptance to accept an immediate recorded alternative and
continue along that branch. Session counts cover correct and incorrect guesses
and percentage correct; no scores or game records are written into the PGN.

Guess the Move stays active when you change games, navigate positions or open
another PGN. Your selected side and scores carry across those drills. Click
Guess the Move again or press Ctrl+G to leave training; autoplay is available
after you turn training off.

### Variations and playback

Variations appear on separate, indented lines, with nested alternatives indented
further and the main line resuming at its original margin. Main-line moves stay
bold; variation moves use regular text and comments retain their muted color.
All use your selected notation font size. Click any move to navigate as before.

Mainline playback is the default. With Loop off, playing from a manually selected
variation follows that branch and stops at its end. Return to main line restores the
mainline at the corresponding depth. Optional all-variation playback visits
nodes in deterministic depth-first order, first child before later siblings;
the board visibly returns to the correct branch point when changing branches.
Loop playback is off by default and is saved with the other local playback
preferences. Its behavior combines with Continue to next game:

| Continue to next game | Loop playback | At the end |
| --- | --- | --- |
| Off | Off | Stop after the current game. |
| On | Off | Continue through the PGN, then stop after the final game. |
| Off | On | Return to this game's starting position and repeat it. |
| On | On | Continue through the PGN, then return to Game 1 and repeat. |

The between-game pause also applies to repeating a game and wrapping to Game 1.
The starting position is shown before the first move, using the normal move
delay. Pause stops looping; Play resumes from the displayed position. Search
filters are for finding games; continuous playback follows the original file's
order. Autoplay remains unavailable while Guess the Move is active.

## Screenshots

### Guess the Move

Practice recorded moves with future notation hidden and session scores visible.

![PGN Player in Guess the Move mode with future notation hidden and training controls visible](docs/images/guess-the-move.png)

### Dark Mode

The game list can be collapsed in both Light and Dark Mode to give the board more room.

![PGN Player in Dark Mode with a large chessboard and move notation](docs/images/dark-mode.png)

## Local data and safe updates

- Portable: `data/pgn-player.sqlite3` beside that copy's executable.
- Installed: `%LOCALAPPDATA%/PGN Player/Installed/data/pgn-player.sqlite3`.
- Development: `.local-data/pgn-player.sqlite3` inside the source project.

These stores are independent. Neither edition imports from or falls back to the
other. If portable storage is unwritable, the app reports the problem rather
than using installed-edition storage. Settings and resume positions stay local.
Each edition also keeps its own `pgn-index-cache.sqlite3` in that data directory.
This disposable cache contains PGN headers, offsets, file metadata and a small
content-sample fingerprint, separate from preferences and resume positions.
Older cache entries rebuild once as each PGN is next opened; entries for other
files remain stored. Cache problems fall back to normal PGN indexing. An
unreadable cache database may be preserved beside it as a `.bak` before rebuilding;
personal settings and original PGNs are never reset.
Session guess statistics last for the current session. Reopening the last file
is opt-in. Detected file changes are reindexed and outdated resume locations are
ignored. The settings upgrade backs up the edition's database before adding a
saved-game identity field, preserving preferences, recent files and saved positions.
An older saved position can be restored after a fresh index confirms the original
whole-file fingerprint. If an older position has no game identity and only a
cached index is available, the player rebuilds that index once in the background
to verify the source. If unchanged, it restores the position and saves its game
identity for later cached opens.

Close the relevant edition before updating it. Replace application files in its
existing folder and keep `data/` untouched. The build script updates the same
portable folder in place and creates ZIPs from clean compiler output, never from
the working data folder. Installer updates and uninstall do not remove the
installed edition's separate data directory. Do not put the installer edition
into a portable folder; the installer rejects this.

## Source and build

See [build instructions](docs/BUILD.md), [architecture](docs/ARCHITECTURE.md), and
[keyboard and mouse controls](docs/SHORTCUTS.md). Run `scripts/test.ps1` for automated tests.
All automated UI checks use offscreen rendering and temporary user data.

PGN Player is licensed under GPL-3.0-or-later. See LICENSE and
THIRD_PARTY_NOTICES.md. Chess PGN Master is the workflow reference; PGN Player is
an independent Windows implementation.
