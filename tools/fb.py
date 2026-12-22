# Facebook carousel posts (her ask Dec 13, 2026: "Backfill Facebook").
# Facebook takes clickable links, so the caption swaps "link in bio" for the
# real guide URL + the tagged Amazon book link, keeping the #ad disclosure.
# Usage: python3 tools/fb.py <slug> "<tiktok caption>" <guide_url> [YYYY-MM-DDTHH:MM:SS]
#   prints the Metricool info JSON for a Facebook POST with the 4:5 ig/ slides.
import glob, json, os, subprocess, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import data_punch as p

DISCLOSE = p.DISCLOSE
REPO = "https://raw.githubusercontent.com/rogenie/ia-social-media"


def fb_caption(tt_caption, guide_url, slug):
    """TikTok/IG caption -> Facebook caption with clickable links."""
    base, _, rest = tt_caption.partition(" 📚 ")
    tags = rest.split("qualifying purchases.", 1)[-1].strip() if rest else ""
    name, amazon = p.book(slug)
    return (f"{base.strip()}\n\nFull guide: {guide_url}\n"
            f"📚 {name} on Amazon: {amazon}\n{DISCLOSE}\n{tags}").strip()


def media(slug, sha=None):
    sha = sha or subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    n = len(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12", slug, "ig", "slide*.jpg")))  # 5, or 4 for said-*
    return [f"{REPO}/{sha}/2026-12/{slug}/ig/slide{i}.jpg" for i in range(1, n + 1)]


def info(slug, tt_caption, guide_url, when, sha=None):
    return {"autoPublish": True, "draft": False, "descendants": [], "firstCommentText": "",
            "hasNotReadNotes": False, "shortener": False, "media": media(slug, sha),
            "mediaAltText": [], "providers": [{"network": "facebook"}],
            "publicationDate": {"dateTime": when, "timezone": "America/Los_Angeles"},
            "text": fb_caption(tt_caption, guide_url, slug),
            "facebookData": {"type": "POST"}}


if __name__ == "__main__":
    slug, cap, url = sys.argv[1:4]
    when = sys.argv[4] if len(sys.argv) > 4 else "2026-12-20T10:00:00"
    print(json.dumps(info(slug, cap, url, when), ensure_ascii=False))
