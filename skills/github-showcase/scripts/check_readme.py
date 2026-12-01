#!/usr/bin/env python3
"""Read-only checks for common README mistakes, not a full Markdown validator.

Checks inline/reference Markdown and HTML links, local files, simple heading
anchors, image alt text, unresolved variables, local URLs and unsupported HTML.
Code fences and inline code are ignored. No network calls or project execution.
Complex Markdown constructs may require manual review.
"""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def prose(text):
    result, fence = [], None
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            result.append("")
        elif match:
            fence = match[1]
            result.append("")
        else:
            result.append(line)
    text = re.sub(r"<!--.*?-->", "", "\n".join(result), flags=re.S)
    return re.sub(r"(`+)([^`]*?)\1", "", text)


def anchors(text):
    result, counts = set(), {}
    for heading in re.findall(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        heading = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", heading)
        heading = re.sub(r"<[^>]*>", "", heading)
        slug = re.sub(r"[^\w\-\s]", "", heading.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(f"{slug}-{count}" if count else slug)
    return result


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"script", "style", "iframe", "video", "object", "embed"}:
            self.errors.append(f"Unsupported README HTML: <{tag}>")
        if "style" in attrs:
            self.errors.append("Inline CSS is not supported in a GitHub README")
        if tag == "img" and not (attrs.get("alt") or "").strip():
            self.errors.append("Image needs meaningful alt text")
        for key in ("href", "src", "poster"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if attrs.get("srcset"):
            self.links.extend(part.strip().split()[0] for part in attrs["srcset"].split(",") if part.strip())


def check(path, root):
    path, root = Path(path).resolve(), Path(root).resolve()
    issues, remote = [], set()

    def issue(message, level="error"):
        issues.append({"level": level, "message": message})

    if not path.is_relative_to(root):
        issue("README is outside the repository root")
        return {"file": str(path), "issues": issues, "remote_links_unchecked": []}
    raw = path.read_text(encoding="utf-8")
    body = prose(raw)
    # Unfilled template variables also matter inside example code fences.
    for token in sorted(set(re.findall(r"\{\{[A-Z][A-Z0-9_]*\}\}", raw))):
        issue(f"Unresolved template variable: {token}")
    if len(raw.encode("utf-8")) > 500 * 1024:
        issue("README exceeds GitHub's 500 KiB display limit")
    for pattern, label in [(r"/Users/[^\s<]+", "macOS user path"),
                           (r"/home/[^\s<]+", "Linux user path"),
                           (r"[A-Za-z]:\\Users\\[^\s<]+", "Windows user path")]:
        if re.search(pattern, body):
            issue(f"Public copy contains a private absolute path ({label})")
    html = Links()
    html.feed(body)
    for message in html.errors:
        issue(message)
    links = list(html.links)
    # Standard inline Markdown links; HTML or angle destinations handle spaces.
    for image, label, angle, simple in re.findall(r"(!?)\[([^]\n]*)\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+\"[^\"]*\")?\s*\)", body):
        links.append(angle or simple)
        if image and not label.strip():
            issue("Image needs meaningful alt text")
    # Linked images are common for badges and video covers. Check the outer
    # destination as well as the image already collected above.
    for angle, simple in re.findall(r"\[!\[[^]\n]*\]\([^\n]*?\)\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+\"[^\"]*\")?\s*\)", body):
        links.append(angle or simple)
    definitions = {}
    for key, angle, simple in re.findall(r"^ {0,3}\[([^]\n]+)\]:\s*(?:<([^>]+)>|(\S+))", body, re.M):
        definitions[key.casefold().strip()] = angle or simple
        links.append(angle or simple)
    for image, label, key in re.findall(r"(!?)\[([^]\n]+)\]\[([^]\n]*)\]", body):
        ref = (key or label).casefold().strip()
        if ref not in definitions:
            issue(f"Undefined reference link: {ref}")
    for link in sorted(set(links)):
        if not link or link == "#":
            issue("Empty placeholder link")
            continue
        try:
            url = urlsplit(link)
        except ValueError:
            issue(f"Malformed link: {link}")
            continue
        if url.scheme in {"http", "https"} or url.netloc:
            if url.hostname in {"localhost", "127.0.0.1", "0.0.0.0", "::1"}:
                issue(f"Local-only link: {link}")
            elif url.hostname in {"example.com", "example.org", "example.net"}:
                issue(f"Example-domain link must be replaced: {link}")
            else:
                remote.add(link)
            continue
        if url.scheme == "mailto":
            remote.add(link)
            continue
        if url.scheme:
            issue(f"Link scheme requires manual review: {link}", "warning")
            continue
        target_text = unquote(url.path)
        target = (root / target_text.lstrip("/") if target_text.startswith("/") else path.parent / target_text).resolve() if target_text else path
        if not target.is_relative_to(root):
            issue(f"Link escapes repository: {link}")
        elif not target.exists():
            issue(f"Missing local target: {link}")
        elif url.fragment and target.is_file() and target.suffix.lower() in {".md", ".markdown"}:
            fragment = unquote(url.fragment)
            if fragment not in anchors(prose(target.read_text(encoding="utf-8"))):
                issue(f"Heading anchor needs review: {link}", "warning")
    return {"file": str(path), "issues": issues, "remote_links_unchecked": sorted(remote)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readme", type=Path)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = check(args.readme, args.root)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for item in result["issues"]:
            print(f"{item['level'].upper()}: {item['message']}")
        errors = sum(item["level"] == "error" for item in result["issues"])
        warnings = sum(item["level"] == "warning" for item in result["issues"])
        print(f"{errors} errors, {warnings} warnings; {len(result['remote_links_unchecked'])} remote links not fetched.")
        print("Static checks only; review complex Markdown, rendering and factual claims separately.")
    return int(any(item["level"] == "error" for item in result["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
