#!/usr/bin/python3

import os
from urllib.parse import urlparse

from Alfred3 import Items, Tools
from browser_config import (BROWSER_APPS, CHROMIUM_ROOTS, chromium_profiles,
                            get_browser_display_name)
from url_opener import get_default_browser_app

"""
url_with_browser = Tools.getEnv('url')
# Parse URL and browser from pipe-separated string
if '|' in url_with_browser:
    url, browser = url_with_browser.split('|', 1)
else:
    url = url_with_browser
    browser = None

"""

url = Tools.getEnv('url')
browser = Tools.getEnv('browser')
profile = Tools.getEnv('profile', '')
domain = Tools.getDomain(url)

# Default browser, used for the first entry and its icon
default_app = get_default_browser_app() or '/Applications/Safari.app'
default_name = os.path.splitext(os.path.basename(default_app))[0]

# Script Filter item [Title, Subtitle, arg]
wf_items = [
    ['Open in Default Browser', f'Open URL in {default_name}', 'defaultbrowser'],
    ['Copy to Clipboard', 'Copy URL to Clipboard', 'clipboard'],
    ['Open Domain', f'Open {urlparse(domain).netloc or domain} in {default_name}', 'domain'],
    ['Open URL in...', 'Open URL in another Browser', 'openin'],
]

# Add "Open in Source Browser" option if browser info is available
if browser and browser in BROWSER_APPS:
    app_path = BROWSER_APPS[browser]
    # Check if the app exists
    if os.path.exists(app_path):
        browser_display_name = get_browser_display_name(browser)
        # Name the source profile for Chromium-based browsers
        if profile and browser in CHROMIUM_ROOTS:
            profile_name = chromium_profiles(browser).get(profile, profile)
            browser_display_name = f"{browser_display_name} · {profile_name}"
        wf_items.append(['Open in Source Browser',
                        f'Open URL in {browser_display_name}', 'sourcebrowser'])

# Create WF script filter output object and emit
wf = Items()
for w in wf_items:
    wf.setItem(
        title=w[0],
        subtitle=w[1],
        arg=w[2]
    )
    if w[2] == 'defaultbrowser' and os.path.isdir(default_app):
        # Show the icon of the default browser app
        wf.setIcon(default_app, m_type='fileicon')
    else:
        wf.setIcon(f'icons/{w[2]}.png', m_type='image')
    wf.addItem()
wf.write()
