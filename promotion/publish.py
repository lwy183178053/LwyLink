#!/usr/bin/env python3
"""Publish curated LwyLink updates to configured developer channels."""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parent
CAMPAIGN_FILE = ROOT / "campaign.json"
STATE_FILE = ROOT / "state.json"
USER_AGENT = "LwyLink-Promoter/1.0"

CREDENTIALS = {
    "devto": ("DEVTO_API_KEY",),
    "telegram": ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"),
    "discord": ("DISCORD_WEBHOOK_URL",),
    "mastodon": ("MASTODON_INSTANCE_URL", "MASTODON_ACCESS_TOKEN"),
    "bluesky": ("BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"),
}


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_state(state: dict[str, Any]) -> None:
    temporary = STATE_FILE.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    temporary.replace(STATE_FILE)


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def tracked_url(url: str, source: str, campaign: str, content: str) -> str:
    separator = "&" if "?" in url else "?"
    query = urlencode(
        {
            "utm_source": source,
            "utm_medium": "referral",
            "utm_campaign": campaign,
            "utm_content": content,
        }
    )
    return f"{url}{separator}{query}"


def render_text(
    template: str,
    site: dict[str, str],
    platform: str,
    post_id: str,
) -> str:
    campaign = "developer_hub"
    replacements = {
        "${site_url}": tracked_url(site["site_url"], platform, campaign, post_id),
        "${pricing_url}": tracked_url(
            site["pricing_url"], platform, campaign, post_id
        ),
        "${signup_url}": tracked_url(
            site["signup_url"], platform, campaign, post_id
        ),
        "${base_url}": site["base_url"],
    }
    rendered = template
    for marker, value in replacements.items():
        rendered = rendered.replace(marker, value)
    return rendered


def http_json(
    method: str,
    url: str,
    *,
    headers: dict[str, str] | None = None,
    payload: dict[str, Any] | None = None,
    timeout: int = 30,
) -> Any:
    body = None
    request_headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
    if headers:
        request_headers.update(headers)
    if payload is not None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        request_headers["Content-Type"] = "application/json"

    request = Request(url, data=body, headers=request_headers, method=method)
    try:
        with urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8")
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"HTTP {error.code} from {url}: {details}") from error
    except URLError as error:
        raise RuntimeError(f"Network error while calling {url}: {error.reason}") from error

    if not raw:
        return {}
    return json.loads(raw)


def publish_devto(
    post: dict[str, Any], rendered_body: str, _rendered_title: str
) -> dict[str, Any]:
    result = http_json(
        "POST",
        "https://dev.to/api/articles",
        headers={"api-key": os.environ["DEVTO_API_KEY"]},
        payload={
            "article": {
                "title": post["title"],
                "body_markdown": rendered_body,
                "published": True,
                "tags": post.get("tags", []),
            }
        },
    )
    return {"id": result.get("id"), "url": result.get("url")}


def publish_telegram(
    _post: dict[str, Any], rendered_body: str, _rendered_title: str
) -> dict[str, Any]:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    result = http_json(
        "POST",
        f"https://api.telegram.org/bot{token}/sendMessage",
        payload={
            "chat_id": chat_id,
            "text": rendered_body,
            "disable_web_page_preview": False,
        },
    )
    if not result.get("ok"):
        raise RuntimeError("Telegram rejected the message")
    message = result.get("result", {})
    return {"id": message.get("message_id"), "url": None}


def publish_discord(
    _post: dict[str, Any], rendered_body: str, _rendered_title: str
) -> dict[str, Any]:
    result = http_json(
        "POST",
        os.environ["DISCORD_WEBHOOK_URL"],
        payload={"content": rendered_body, "allowed_mentions": {"parse": []}},
    )
    return {"id": result.get("id"), "url": None}


def publish_mastodon(
    _post: dict[str, Any], rendered_body: str, _rendered_title: str
) -> dict[str, Any]:
    instance = os.environ["MASTODON_INSTANCE_URL"].rstrip("/")
    result = http_json(
        "POST",
        f"{instance}/api/v1/statuses",
        headers={"Authorization": f"Bearer {os.environ['MASTODON_ACCESS_TOKEN']}"},
        payload={"status": rendered_body, "visibility": "public"},
    )
    return {"id": result.get("id"), "url": result.get("url")}


def publish_bluesky(
    _post: dict[str, Any], rendered_body: str, _rendered_title: str
) -> dict[str, Any]:
    handle = os.environ["BLUESKY_HANDLE"]
    session = http_json(
        "POST",
        "https://bsky.social/xrpc/com.atproto.server.createSession",
        payload={"identifier": handle, "password": os.environ["BLUESKY_APP_PASSWORD"]},
    )
    result = http_json(
        "POST",
        "https://bsky.social/xrpc/com.atproto.repo.createRecord",
        headers={"Authorization": f"Bearer {session['accessJwt']}"},
        payload={
            "repo": session["did"],
            "collection": "app.bsky.feed.post",
            "record": {
                "$type": "app.bsky.feed.post",
                "text": rendered_body,
                "langs": ["zh-CN"],
                "createdAt": utc_now().isoformat().replace("+00:00", "Z"),
            },
        },
    )
    record_uri = result.get("uri", "")
    record_key = record_uri.rsplit("/", 1)[-1] if record_uri else ""
    profile_url = (
        f"https://bsky.app/profile/{handle}/post/{record_key}" if record_key else None
    )
    return {"id": result.get("cid"), "url": profile_url}


PUBLISHERS: dict[
    str,
    Callable[[dict[str, Any], str, str], dict[str, Any]],
] = {
    "devto": publish_devto,
    "telegram": publish_telegram,
    "discord": publish_discord,
    "mastodon": publish_mastodon,
    "bluesky": publish_bluesky,
}


def is_configured(platform: str) -> bool:
    return all(bool(os.environ.get(name)) for name in CREDENTIALS[platform])


def build_post(
    campaign: dict[str, Any], platform: str, post: dict[str, Any]
) -> tuple[str, str]:
    title = post.get("title", "")
    body = render_text(post["body"], campaign["site"], platform, post["id"])
    return title, body


def preview(campaign: dict[str, Any]) -> int:
    failures = 0
    for platform, settings in campaign["platforms"].items():
        print(f"\n[{platform}]")
        for post in settings["posts"]:
            title, body = build_post(campaign, platform, post)
            limit = settings.get("max_characters")
            if limit and len(body) > limit:
                print(
                    f"- ERROR {post['id']}: {len(body)} characters exceeds limit {limit}"
                )
                failures += 1
                continue
            print(f"- READY {post['id']}" + (f": {title}" if title else ""))
    print(f"\nPreview complete: {failures} validation error(s).")
    return 1 if failures else 0


def next_due_post(
    settings: dict[str, Any],
    channel_state: dict[str, Any],
    now: datetime,
) -> dict[str, Any] | None:
    published_ids = set(channel_state.get("published_ids", []))
    due_at = parse_time(channel_state.get("next_due_at"))
    if due_at and now < due_at:
        return None
    for post in settings["posts"]:
        if post["id"] not in published_ids:
            return post
    return None


def run_live(campaign: dict[str, Any], state: dict[str, Any]) -> int:
    now = utc_now()
    successes = 0
    failures = 0

    for platform, settings in campaign["platforms"].items():
        if not is_configured(platform):
            missing = [
                name for name in CREDENTIALS[platform] if not os.environ.get(name)
            ]
            print(f"[skip] {platform}: missing {', '.join(missing)}")
            continue

        channel_state = state.setdefault("posts", {}).setdefault(platform, {})
        post = next_due_post(settings, channel_state, now)
        if not post:
            print(f"[skip] {platform}: nothing due")
            continue

        title, body = build_post(campaign, platform, post)
        limit = settings.get("max_characters")
        if limit and len(body) > limit:
            print(f"[error] {platform}/{post['id']}: exceeds {limit} characters")
            failures += 1
            continue

        try:
            result = PUBLISHERS[platform](post, body, title)
        except Exception as error:  # Continue so one platform cannot block the rest.
            print(f"[error] {platform}/{post['id']}: {error}")
            failures += 1
            continue

        channel_state.setdefault("published_ids", []).append(post["id"])
        channel_state["last_published_at"] = now.isoformat().replace("+00:00", "Z")
        interval = int(settings.get("min_interval_hours", 72))
        next_due = now + timedelta(hours=interval)
        channel_state["next_due_at"] = next_due.isoformat().replace("+00:00", "Z")
        channel_state.setdefault("results", {})[post["id"]] = {
            "published_at": channel_state["last_published_at"],
            **result,
        }
        save_state(state)
        successes += 1
        print(f"[published] {platform}/{post['id']} {result.get('url') or ''}".rstrip())

    print(f"\nRun complete: {successes} published, {failures} failed.")
    return 1 if failures else 0


def status(campaign: dict[str, Any], state: dict[str, Any]) -> int:
    print(f"Site: {campaign['site']['site_url']}")
    for platform, settings in campaign["platforms"].items():
        channel_state = state.get("posts", {}).get(platform, {})
        configured = "configured" if is_configured(platform) else "not configured"
        published = len(channel_state.get("published_ids", []))
        total = len(settings["posts"])
        print(
            f"- {platform}: {configured}; {published}/{total} posts published; "
            f"next due {channel_state.get('next_due_at', 'now')}"
        )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--preview", action="store_true", help="Validate all post copy")
    mode.add_argument("--live", action="store_true", help="Publish due content")
    mode.add_argument("--status", action="store_true", help="Show configuration status")
    args = parser.parse_args()

    campaign = load_json(CAMPAIGN_FILE)
    state = load_json(STATE_FILE)
    if args.live:
        return run_live(campaign, state)
    if args.status:
        return status(campaign, state)
    return preview(campaign)


if __name__ == "__main__":
    sys.exit(main())
