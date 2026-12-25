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
- Roar (history across all Spaces, no bookmarks)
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

### Hotkeys and External Triggers

* **Hotkeys**: History and Bookmarks each have a Hotkey object in the workflow. No key is assigned by default, double-click the object in Alfred Preferences to set one
* **External triggers**: other workflows can open the search with a `Call External Trigger` object, using the trigger ID `BrowserHistory` or `Bookmarks` and the workflow bundle ID `com.apple.alfred.workflow.chromium-hist`. An argument passed along is used as the search text

### Browser Profiles

History and Bookmarks of **all profiles** of Chromium-based browsers are searched. The profiles are found automatically, nothing needs to be configured.

* Bookmarks are read from both bookmark stores of a profile: `Bookmarks` (local) and `AccountBookmarks` (bookmarks of the signed-in Google account)
* The same URL found in several profiles or stores is shown once
* Uncheck **Search all browser profiles** in the workflow configuration to search the `Default` profile only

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

* `Open in Default Browser`: Opens the URL in the default Browser
* `Copy to Clipboard`: Copies the URL into the Clipboard
* `Open Domain`: Opens the domain (e.g. www.google.com) in the default Browser
* `Open In...`: Opens the URL with the Alfred's build in Open-In other Browser
* `Open in Source Browser`: Opens the URL in the Browser of origin, in the profile it came from (e.g. `Open URL in Chrome · Work`)

### Bookmark Location

When viewing bookmarks, press `SHIFT` to see the bookmark's location in your browser's folder structure:

* The subtitle will show `Location: Bookmarks Bar > Folder Name > Subfolder` 
* Press `SHIFT + ENTER` to copy the location path to clipboard

This helps you quickly find where a bookmark is organized in your browser.

## Changelog

### v4.8.1
- Add Roar browser support: history across all Spaces, no bookmarks

### v4.8.0
- Add Hotkeys for History and Bookmarks (no key assigned by default) (#60, #61, thanks @cdouglasnet)
- History and Bookmarks can be opened from other workflows with the external triggers `BrowserHistory` and `Bookmarks` (#60, #61, thanks @cdouglasnet)

### v4.7.0
- Fix Chrome bookmarks not found: bookmarks are now also read from `AccountBookmarks`, where Chrome stores the bookmarks of a signed-in account (#58, thanks @cdouglasnet for the report and the first fix in #59, and FireFingers21 on the Alfred Forum for the background)
- History and Bookmarks of all profiles of Chromium-based browsers are searched, profiles are detected automatically
- New option **Search all browser profiles** (default on) to limit the search to the `Default` profile
- `Open in Source Browser` opens the URL in the profile it came from
- Fix `Open in Source Browser` doing nothing
- New first entry `Open in Default Browser` in `Other Actions...`
- A History database that cannot be read no longer stops the whole search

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
