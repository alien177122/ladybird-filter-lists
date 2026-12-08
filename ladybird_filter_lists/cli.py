"""CLI for ladybird-filter-lists."""
import argparse
import os
import sys
import urllib.request

from . import paths


def cmd_list(args):
    lists = paths.list_installed(args.profile)
    if not lists:
        print("No filter lists installed.")
        return
    for name in lists:
        p = os.path.join(paths.profile_lists_dir(args.profile), name)
        size = os.path.getsize(p)
        print(f"{name}\t{size // 1024} KB")


def cmd_known(args):
    for name, url in paths.KNOWN.items():
        print(f"{name}\t{url}")


def cmd_install(args):
    name = args.name
    if name in paths.KNOWN:
        url = paths.KNOWN[name]
    else:
        url = name  # treat as URL
    d = paths.profile_lists_dir(args.profile)
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, name if not name.startswith("http") else name.split("/")[-1])
    print(f"Downloading {url} -> {out}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ladybird-filter-lists/0.1"})
        with urllib.request.urlopen(req) as resp, open(out, "wb") as f:
            f.write(resp.read())
        print(f"Installed {os.path.basename(out)} ({os.path.getsize(out)} bytes)")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_remove(args):
    p = os.path.join(paths.profile_lists_dir(args.profile), args.name)
    if not os.path.exists(p):
        print(f"Not found: {args.name}", file=sys.stderr)
        sys.exit(1)
    os.remove(p)
    print(f"Removed {args.name}")


def cmd_update(args):
    lists = paths.list_installed(args.profile)
    if not lists:
        print("No lists to update.")
        return
    for name in lists:
        # try to find known url by basename
        url = None
        for k, v in paths.KNOWN.items():
            if k in name or name in k:
                url = v
                break
        if not url:
            print(f"Skip (no known URL): {name}")
            continue
        p = os.path.join(paths.profile_lists_dir(args.profile), name)
        try:
            urllib.request.urlretrieve(url, p)
            print(f"Updated {name} ({os.path.getsize(p)} bytes)")
        except Exception as e:
            print(f"Failed {name}: {e}")


def main():
    p = argparse.ArgumentParser(prog="ladybird-filters", description="Manage Ladybird filter lists")
    p.add_argument("--profile", default="default")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="List installed filter lists").set_defaults(func=cmd_list)
    sub.add_parser("known", help="List known filter lists").set_defaults(func=cmd_known)

    pi = sub.add_parser("install", help="Install a known list or URL")
    pi.add_argument("name")
    pi.set_defaults(func=cmd_install)

    pr = sub.add_parser("remove", help="Remove an installed list")
    pr.add_argument("name")
    pr.set_defaults(func=cmd_remove)

    sub.add_parser("update", help="Update all installed lists").set_defaults(func=cmd_update)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
