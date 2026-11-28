# Browser History and Bookmarks Search

The Workflow searches History and Bookmarks of the configured Browsers simulatiously.

## Supported Browsers

- Chromium
- Google Chrome
- Brave, Brave Origin and Brave Beta
- MS Edge
- Vivaldi
- Opera
- Sidekick
- Arc
- Comet (Perplexity AI)
- Helium
- ChatGPT Atlas
- Safari

## Requires

* Python 3
* Alfred 5

## Usage

### History


Search History with keyword: `bh`

Type `&` in between of the search terms to search for multiple entries e.g.:
 `Car&Bike` match entries with `Car or Bike rental` but NOT `Car driving school`

### Bookmarks

Search Bookmarks with keyword: `bm`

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

### v4.5.8
- Add support for Brave Origin browser

### v4.5.7
- Fix URLs with a fragment being re-encoded when opened (e.g. draw.io/diagrams.net links, where `#...%2F...#%7B` became `#...%252F...%23%257B` and the page failed to load)

### v4.5.6
- Fix Helium browser history path (missing `/History` filename)

### v4.5.5
- Remove `py3.sh` — call `python3` directly; fixes Code 126 permission error on fresh installs
