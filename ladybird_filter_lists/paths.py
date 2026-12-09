"""Paths for Ladybird filter lists."""
import os
import platform


def data_root():
    s = platform.system()
    if s == "Darwin":
        return os.path.expanduser("~/Library/Application Support/Ladybird")
    if s == "Linux":
        return os.path.expanduser("~/.local/share/Ladybird")
    if s == "Windows":
        return os.path.join(os.environ.get("LOCALAPPDATA", ""), "Ladybird")
    raise RuntimeError(s)


def profile_lists_dir(profile="default"):
    return os.path.join(data_root(), "Profiles", profile, "ContentBlocking", "Lists")


def list_installed(profile="default"):
    d = profile_lists_dir(profile)
    if not os.path.isdir(d):
        return []
    return sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f)))


# Well-known filter lists (name -> url)
KNOWN = {
    "easylist": "https://easylist.to/easylist/easylist.txt",
    "easyprivacy": "https://easylist.to/easylist/easyprivacy.txt",
    "ublock-filters": "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/filters.txt",
    "ublock-badware": "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/badware.txt",
    "ublock-privacy": "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/privacy.txt",
    "peter-lowe-ads": "https://pgl.yoyo.org/adservers/serverlist.php?hostformat=adblockplus&showintro=0&mimetype=plaintext",
    # Russian
    "ruadlist": "https://easylist-downloads.adblockplus.org/ruadlist+easylist.txt",
    "adguard-russian": "https://filters.adtidy.org/extension/ublock/filters/1.txt",
    "adguard-base": "https://filters.adtidy.org/extension/ublock/filters/2.txt",
    "adguard-tracking": "https://filters.adtidy.org/extension/ublock/filters/3.txt",
    "adguard-annoyance": "https://filters.adtidy.org/extension/ublock/filters/14.txt",
}
