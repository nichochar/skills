#!/usr/bin/env python3
"""Print only the domains Vercel's registrar can register right now, with prices.

Needs no account or token. Read-only: it calls the public domain search and TLD price
endpoints, and cannot buy.
"""

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter

API = "https://api.vercel.com/v1/registrar"
BATCH = 200  # documented maximum per search request
ATTEMPTS = 4


class CheckError(Exception):
    pass


def call(path, body=None):
    request = urllib.request.Request(
        API + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    for attempt in range(1, ATTEMPTS + 1):
        wait = 5 * 2 ** attempt  # the rate limit window is 60 seconds
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            detail = error.read().decode(errors="replace")[:500]
            problem = f"Vercel returned HTTP {error.code}: {detail}"
            if error.code != 429 and error.code < 500:
                raise CheckError(problem)
            retry_after = error.headers.get("Retry-After") or ""
            if retry_after.isdigit():
                wait = int(retry_after)
        except (OSError, ValueError) as error:
            problem = f"Could not reach Vercel: {error}"
        if attempt < ATTEMPTS:
            time.sleep(wait)
    raise CheckError(problem)


def parse(line, tld):
    """Return (domain, words). Spaces mark word boundaries: "form koi" is formkoi.com."""
    text = line.strip().lower()
    suffix = "." + tld
    if text.endswith(suffix):
        text = text[: -len(suffix)]
    words = text.split()
    name = "".join(words)
    if len(name) > 63 or not re.fullmatch(r"[a-z0-9]([a-z0-9-]*[a-z0-9])?", name):
        return None, words
    return name + suffix, words


def brand_fault(words):
    """The brand rules a machine can judge. Everything else needs a reader."""
    if any(a[-1] == b[0] for a, b in zip(words, words[1:])):
        return "doubled letter at a word junction"
    if len("".join(words)) > 13:
        return "longer than 13 letters"
    return None


def row(item, standard):
    above = (
        item["premium"]
        or item["price"] / item["years"] > standard["purchasePrice"] / standard["years"]
        or item["renewalPrice"] > standard["renewalPrice"]
    )
    return {
        "domain": item["domain"],
        "price": item["price"],
        "years": item["years"],
        "renewal_price": item["renewalPrice"],
        "above_standard": above,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help='names such as "form koi"; reads stdin, one per line, if omitted')
    parser.add_argument("--brand", action="store_true", help="drop names that break the junction or length rule first")
    parser.add_argument("--tld", default="com")
    parser.add_argument("--json", action="store_true", help="print JSON lines instead of a table")
    args = parser.parse_args(argv)

    tld = args.tld.lower().lstrip(".")
    domains, skipped = {}, Counter()
    for line in args.names or sys.stdin:
        if not line.strip():
            continue
        domain, words = parse(line, tld)
        fault = "not a valid domain name" if domain is None else brand_fault(words) if args.brand else None
        if fault:
            skipped[fault] += 1
        elif domain in domains:
            skipped["duplicate"] += 1
        else:
            domains[domain] = True

    names, checked, found, failure = list(domains), 0, [], None
    try:
        if names:
            standard = call(f"/tlds/{tld}/price")
        for start in range(0, len(names), BATCH):
            results = call("/domains/search", {"domains": names[start : start + BATCH]})["results"]
            checked += len(results)
            found += [row(item, standard) for item in results if item["available"] is True]
    except CheckError as error:
        failure = str(error)

    for item in found:
        if args.json:
            print(json.dumps(item))
        else:
            term = "1 year" if item["years"] == 1 else f"{item['years']} years"
            flag = "  ABOVE STANDARD" if item["above_standard"] else ""
            print(f"{item['domain']:<30} ${item['price']:.2f} for {term}, renews at ${item['renewal_price']:.2f}{flag}")

    # Counts only: names that cannot be registered are never printed.
    print(f"{len(found)} available of {checked} checked", file=sys.stderr)
    for reason, count in skipped.most_common():
        print(f"  skipped: {count} {reason}", file=sys.stderr)
    unchecked = len(names) - checked
    if unchecked:
        print(f"  NOT CHECKED: {unchecked}. Do not present these as available.", file=sys.stderr)
    if failure:
        print(failure, file=sys.stderr)
    return 1 if failure or unchecked else 0


if __name__ == "__main__":
    sys.exit(main())
