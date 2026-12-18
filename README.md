# Browser History and Bookmarks Search

The Workflow searches History and Bookmarks of the configured Browsers simultaneously.

## Supported Browsers

- Chromium
- Google Chrome
- Brave, Brave Origin and Brave Beta
- MS Edge
- Vivaldi
- Opera
- Sidekick
- Arc
- Dia
- Thorium
- Comet (Perplexity AI)
- Crest (history across all Spaces)
- Helium
- ChatGPT Atlas
- Safari

## Requires

* Python 3
* Alfred 5

## Usage

### History


Search History with keyword: `bh`

### Bookmarks

Search Bookmarks with keyword: `bm`

With **Google Chrome** enabled, set **Chrome bookmark profiles** in the workflow
configuration to comma-separated profile folder names, e.g. `Default, Profile 1`.
Use folder names, not full paths or Chrome display names. To find a folder name,
open `chrome://version` and check the last component of **Profile Path**.
An unset or blank setting searches `Default`.

The workflow searches both `Bookmarks` and `AccountBookmarks` under each selected
profile in `~/Library/Application Support/Google/Chrome`. Missing profiles or files
are skipped, and duplicate URLs appear only once. Results retain Google Chrome as
their source browser; this setting does not change history (`bh`) or other browsers.

### Searching

History (`bh`) and Bookmarks (`bm`) use the same search:

* `car travel`: words are combined with the **Default Search Operator** from the workflow configuration
  * `AND` (default): all words must match
  * `OR`: any word may match
* `car&travel`: all words must match, regardless of the setting
* `car|travel`: any word may match, regardless of the setting
* Word order does not matter and the search is case-insensitive

Results are ranked by match quality, best match first:

* Entries matching all words before entries matching only some
* Matches in the title (or bookmark name) before matches in the URL or bookmark folder
* Whole words before word beginnings before matches inside a word
* Small typos are tolerated for words with 5 or more letters, e.g. `githb` finds `GitHub` (ranked below exact matches)
* Equal matches keep the History order (most recent or most visited, depending on configuration)

### Other Actions

Pressing `CMD` to enter `Other Actions...`:

* `Copy to Clipboard`: Copies the URL into the Clipboard
* `Open Domain`: Opens the domain  (e.g. www.google.com) in default Browser
* `Open In...`: Opens the URL with the Alfred's build in Open-In other Browser
* `Open in Source Browser`: Opens the URL in the Browser of origin

### Bookmark Location

When viewing bookmarks, press `SHIFT` to see the bookmark's location in your browser's folder structure:

* The subtitle will show `Location: Bookmarks Bar > Folder Name > Subfolder` 
* Press `SHIFT + ENTER` to copy the location path to clipboard

This helps you quickly find where a bookmark is organized in your browser.

## Changelog

### v4.6.3
- Chrome folder changed from ../Bookmarks to ../AccountBookmarks for profiles with Google account sync enabled. This fixes missing bookmarks for some users.
- Add Chrome bookmark profile selection (e.g. `Default, Profile 1`), searching both `Bookmarks` and `AccountBookmarks` and deduplicating URLs across profiles.
- Add "Inbound Configurations" for `bh` and `bm` so they can be used from other workflows.

### v4.6.2
- Fix crash (`FileNotFoundError`) when Alfred's `Workflow Data` or cache folder is missing, e.g. after clearing the Alfred cache (#57, thanks @ruczhangxy)

### v4.6.1
- Add Crest browser support, including history across all Spaces

### v4.6.0
- Search results are ranked by match quality (all words first, title before URL)
- Typo-tolerant (fuzzy) search for words with 5 or more letters (#35)
- `car & travel` with spaces around `&` or `|` now works
- Visit counts and dates are no longer searched as text
- History and Bookmarks share the same search logic (`search_match.py`), no extra Python packages required

### v4.5.8
- Add support for Brave Origin browser

### v4.5.7
- Fix URLs with a fragment being re-encoded when opened (e.g. draw.io/diagrams.net links, where `#...%2F...#%7B` became `#...%252F...%23%257B` and the page failed to load)

### v4.5.6
- Fix Helium browser history path (missing `/History` filename)

### v4.5.5
- Remove `py3.sh` — call `python3` directly; fixes Code 126 permission error on fresh installs
