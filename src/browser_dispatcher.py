#!/usr/bin/python3
# -*- coding: utf-8 -*-
import sys

from Alfred3 import Tools
from browser_config import BROWSER_APPS, CHROMIUM_ROOTS
from url_opener import open_url, open_url_in_profile


def open_url_in_browser(app_path: str, url: str, browser: str = "",
                        profile: str = "") -> bool:
    """
    Opens a URL in the specified browser application, in the source profile
    for Chromium-based browsers.

    Args:
        app_path (str): Path to the browser application (e.g., /Applications/Safari.app)
        url (str): URL to open
        browser (str, optional): Browser key, e.g. 'chrome'
        profile (str, optional): Profile directory name, e.g. 'Profile 1'

    Returns:
        bool: True if successful, False otherwise
    """
    if profile and browser in CHROMIUM_ROOTS:
        return open_url_in_profile(url, app_path, profile)
    return open_url(url, app_path)


def main():
    # Get the action argument passed from Alfred
    action = Tools.getArgv(1)

    if not action:
        Tools.log("No action provided")
        sys.exit(1)

    # Execute the action
    if action == "sourcebrowser":
        # URL, browser and profile are set as variables by the workflow
        # (split from "url|browser|profile")
        url = Tools.getEnv('url')
        browser = Tools.getEnv('browser')
        profile = Tools.getEnv('profile', '')

        if not url:
            Tools.log("No URL provided in environment")
            sys.exit(1)

        Tools.log(f"URL: {url}")
        Tools.log(f"Browser: {browser}")
        Tools.log(f"Profile: {profile}")

        # Get the app path for the browser
        if browser not in BROWSER_APPS:
            Tools.log(f"Unknown browser: {browser}")
            sys.exit(1)

        app_path = BROWSER_APPS[browser]
        Tools.log(f"App Path: {app_path}")

        # Open the URL in the specified browser
        success = open_url_in_browser(app_path, url, browser, profile)
        if not success:
            sys.exit(1)
    else:
        Tools.log(f"Unknown action: {action}")
        sys.exit(1)


if __name__ == "__main__":
    main()
