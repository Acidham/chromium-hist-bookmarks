#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""
Centralized browser configuration for the Alfred workflow.
Contains all browser-related paths and mappings.
"""

import glob
import json
import os
from fnmatch import fnmatchcase

# Browser application paths
BROWSER_APPS = {
    "brave": "/Applications/Brave Browser.app",
    "brave_origin": "/Applications/Brave Origin.app",
    "brave_beta": "/Applications/Brave Browser Beta.app",
    "chromium": "/Applications/Chromium.app",
    "chrome": "/Applications/Google Chrome.app",
    "opera": "/Applications/Opera.app",
    "sidekick": "/Applications/Sidekick.app",
    "vivaldi": "/Applications/Vivaldi.app",
    "edge": "/Applications/Microsoft Edge.app",
    "arc": "/Applications/Arc.app",
    "dia": "/Applications/Dia.app",
    "thorium": "/Applications/Thorium.app",
    "comet": "/Applications/Comet.app",
    "crest": "/Applications/Crest.app",
    "helium": "/Applications/Helium.app",
    "roar": "/Applications/Roar.app",
    "atlas": "/Applications/ChatGPT Atlas.app",
    "safari": "/Applications/Safari.app"
}

# Browser history database paths (relative to user home directory)
HISTORY_MAP = {
    "brave": "Library/Application Support/BraveSoftware/Brave-Browser/Default/History",
    "brave_origin": "Library/Application Support/BraveSoftware/Brave-Origin/Default/History",
    "brave_beta": "Library/Application Support/BraveSoftware/Brave-Browser-Beta/Default/History",
    "chromium": "Library/Application Support/Chromium/Default/History",
    "chrome": "Library/Application Support/Google/Chrome/Default/History",
    "opera": "Library/Application Support/com.operasoftware.Opera/History",
    "sidekick": "Library/Application Support/Sidekick/Default/History",
    "vivaldi": "Library/Application Support/Vivaldi/Default/History",
    "edge": "Library/Application Support/Microsoft Edge/Default/History",
    "arc": "Library/Application Support/Arc/User Data/Default/History",
    "dia": "Library/Application Support/Dia/User Data/Default/History",
    "thorium": "Library/Application Support/Thorium/Default/History",
    "comet": "Library/Application Support/Comet/Default/History",
    "crest": "Library/Application Support/Crest/Chromium/*/History",
    "helium": "Library/Application Support/net.imput.helium/Default/History",
    # Roar keeps its first Space in "Default" and the others in "Space-<id>".
    # Its bookmarks are not in Chromium's format, so it has no BOOKMARKS_MAP
    # entry. A link from another app cannot name a Space, so it is not listed
    # in CHROMIUM_ROOTS.
    "roar": "Library/Application Support/Roar/[DS]*/History",
    "atlas": "Library/Application Support/com.openai.atlas/browser-data/host/*/History",
    "safari": "Library/Safari/History.db"
}

# Browser bookmark file paths (relative to user home directory)
BOOKMARKS_MAP = {
    "brave": "Library/Application Support/BraveSoftware/Brave-Browser/Default/Bookmarks",
    "brave_origin": "Library/Application Support/BraveSoftware/Brave-Origin/Default/Bookmarks",
    "brave_beta": "Library/Application Support/BraveSoftware/Brave-Browser-Beta/Default/Bookmarks",
    "chrome": "Library/Application Support/Google/Chrome/Default/Bookmarks",
    "chromium": "Library/Application Support/Chromium/Default/Bookmarks",
    "opera": "Library/Application Support/com.operasoftware.Opera/Bookmarks",
    "sidekick": "Library/Application Support/Sidekick/Default/Bookmarks",
    "vivaldi": "Library/Application Support/Vivaldi/Default/Bookmarks",
    "edge": "Library/Application Support/Microsoft Edge/Default/Bookmarks",
    "arc": "Library/Application Support/Arc/User Data/Default/Bookmarks",
    "dia": "Library/Application Support/Dia/User Data/Default/Bookmarks",
    "thorium": "Library/Application Support/Thorium/Default/Bookmarks",
    "comet": "Library/Application Support/Comet/Default/Bookmarks",
    "crest": "Library/Application Support/Crest/Chromium/Default/Bookmarks",
    "helium": "Library/Application Support/net.imput.helium/Default/Bookmarks",
    # Atlas stores per-profile data under a "user-<UUID>__<UUID>" directory
    # rather than the conventional "Default/" — use a glob; chrom_bookmarks.py
    # and chrom_history.py expand wildcards in BOOKMARKS_MAP/HISTORY_MAP entries.
    "atlas": "Library/Application Support/com.openai.atlas/browser-data/host/*/Bookmarks",
    "safari": "Library/Safari/Bookmarks.plist"
}


# Chromium-based browsers with per-profile data directories, mapped to their
# user-data root (relative to the user home directory). Each root contains a
# "Local State" file listing its profiles and one directory per profile
# ("Default", "Profile 1", ...). Browsers not listed here (Opera, Safari,
# Atlas) keep the fixed or glob paths from HISTORY_MAP/BOOKMARKS_MAP.
CHROMIUM_ROOTS = {
    "brave": "Library/Application Support/BraveSoftware/Brave-Browser",
    "brave_origin": "Library/Application Support/BraveSoftware/Brave-Origin",
    "brave_beta": "Library/Application Support/BraveSoftware/Brave-Browser-Beta",
    "chromium": "Library/Application Support/Chromium",
    "chrome": "Library/Application Support/Google/Chrome",
    "sidekick": "Library/Application Support/Sidekick",
    "vivaldi": "Library/Application Support/Vivaldi",
    "edge": "Library/Application Support/Microsoft Edge",
    "arc": "Library/Application Support/Arc/User Data",
    "dia": "Library/Application Support/Dia/User Data",
    "thorium": "Library/Application Support/Thorium",
    "comet": "Library/Application Support/Comet",
    "crest": "Library/Application Support/Crest/Chromium",
    "helium": "Library/Application Support/net.imput.helium",
}

# Chromium keeps two independent bookmark stores per profile: "Bookmarks"
# (local) and "AccountBookmarks" (bookmarks of the signed-in account).
# Both can hold bookmarks, so both are read.
BOOKMARK_FILES = ("Bookmarks", "AccountBookmarks")
HISTORY_FILES = ("History",)

DEFAULT_PROFILE = "Default"


def _root_dir(browser: str) -> str:
    return os.path.join(os.path.expanduser("~"), CHROMIUM_ROOTS[browser])


def chromium_profiles(browser: str) -> dict:
    """
    Get the profiles of a Chromium-based browser.

    Profiles are read from the browser's "Local State" file. If it is missing
    or unreadable, "Default" and "Profile *" directories are used instead.

    Args:
        browser (str): Browser key from CHROMIUM_ROOTS

    Returns:
        dict: profile directory name -> profile display name
    """
    root = _root_dir(browser)
    profiles = {}
    try:
        with open(os.path.join(root, "Local State"), encoding="utf-8") as fp:
            info_cache = json.load(fp).get("profile", {}).get("info_cache", {})
        for folder, info in info_cache.items():
            if os.path.isdir(os.path.join(root, folder)):
                name = info.get("name") if isinstance(info, dict) else None
                profiles[folder] = name or folder
    except (OSError, ValueError, AttributeError):
        pass
    if not profiles:
        for d in [os.path.join(root, DEFAULT_PROFILE)] + sorted(
                glob.glob(os.path.join(glob.escape(root), "Profile *"))):
            if os.path.isdir(d):
                folder = os.path.basename(d)
                profiles[folder] = folder
    return profiles or {DEFAULT_PROFILE: DEFAULT_PROFILE}


def profile_files(browser: str, filenames: tuple, all_profiles: bool = True) -> list:
    """
    Get existing per-profile files of a Chromium-based browser.

    Args:
        browser (str): Browser key from CHROMIUM_ROOTS
        filenames (tuple): File names inside a profile, e.g. BOOKMARK_FILES
        all_profiles (bool): Search all profiles, otherwise only "Default"

    Returns:
        list: absolute paths of the files that exist
    """
    root = _root_dir(browser)
    folders = chromium_profiles(browser) if all_profiles else [DEFAULT_PROFILE]
    return [os.path.join(root, folder, name)
            for folder in folders for name in filenames
            if os.path.isfile(os.path.join(root, folder, name))]


def get_profile_from_path(file_path: str) -> str:
    """
    Get the Chromium profile directory name from a per-profile file path.

    Args:
        file_path (str): Path to a History or bookmark file

    Returns:
        str: Profile directory name (e.g. 'Profile 1') or '' if not a
             Chromium profile file
    """
    for root in CHROMIUM_ROOTS.values():
        marker = f"/{root}/"
        if marker in file_path:
            rest = file_path.split(marker, 1)[1]
            if "/" in rest:
                return rest.split("/", 1)[0]
    return ""


def get_browser_name_from_path(file_path: str, map_type: str = "history") -> str:
    """
    Get browser name from file path by matching against the appropriate map.

    Args:
        file_path (str): Path to history/bookmark file
        map_type (str): Type of map to use - "history", "bookmarks", or "app"

    Returns:
        str: Browser name (e.g., 'chrome', 'brave', 'safari') or 'unknown'
    """
    if map_type == "history":
        path_map = HISTORY_MAP
    elif map_type == "bookmarks":
        path_map = BOOKMARKS_MAP
    elif map_type == "app":
        path_map = BROWSER_APPS
    else:
        return "unknown"

    if map_type in ("history", "bookmarks"):
        for browser_name, root in CHROMIUM_ROOTS.items():
            if f"/{root}/" in file_path:
                return browser_name

    for browser_name, path in path_map.items():
        if path in file_path or fnmatchcase(file_path, f"*{path}"):
            return browser_name

    return "unknown"


def get_browser_display_name(browser: str) -> str:
    """
    Convert browser key to display-friendly name.

    Args:
        browser (str): Browser key (e.g., 'brave_beta')

    Returns:
        str: Display name (e.g., 'Brave Beta')
    """
    return browser.replace('_', ' ').title()
