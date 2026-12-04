#!/usr/bin/env python3
"""丢一个抖音链接/分享口令/作品ID，拉齐拆解原料：元数据+互动+全文稿+高赞评论。

    python3 breakdown.py '<链接或分享文案或ID>' [--comments 60]
输出 JSON 到 stdout，给 agent 写拆解用。只读。
"""
import json, re, sys, subprocess, urllib.request
from collect import call


def resolve(s):
    s = s.strip()
    if re.fullmatch(r"\d{15,20}", s):
        return s
    m = re.search(r"https?://[^\s，。]+", s)
    url = m.group(0) if m else s
    for pat in (r"/(?:video|note|share/video|share/note)/(\d{15,20})", r"modal_id=(\d{15,20})", r"item_ids?=(\d{15,20})"):
        if (mm := re.search(pat, url)):
            return mm.group(1)
    # v.douyin.com 短链：只取跳转地址，不下载页面
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener(NoRedirect)
    try:
        opener.open(req, timeout=15)
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location", "")
        for pat in (r"/(?:video|note)/(\d{15,20})", r"modal_id=(\d{15,20})"):
            if (mm := re.search(pat, loc)):
                return mm.group(1)
    raise SystemExit(f"认不出作品ID：{s[:80]}")


def main():
    vid = resolve(sys.argv[1])
    n = int(sys.argv[sys.argv.index("--comments") + 1]) if "--comments" in sys.argv else 60
    g = call("video", "get", "--video-id", vid)
    info = (g.get("VideoInfo") or {}).get(vid, {}).get("ItemInfo", {})
    if not info:
        raise SystemExit(f"作品不存在或不可访问：{vid} {g.get('NotExistVideos')}")
    b, st = info.get("BaseInfo", {}), info.get("StatisticsInfo", {})
    try:
        text = call("video", "text", "--video-id", vid).get("high_quality_text", "") or ""
    except RuntimeError as e:  # 没生成文稿的视频，CLI 直接报 item_id not available
        text = ""
        print(f"[文稿] {e}", file=sys.stderr)
    if not text.strip():
        print(f"[注意] {vid} 没有文稿：抖音只给部分视频生成文稿，CLI 也不提供下载视频，拆解只能靠标题、简介和评论", file=sys.stderr)
    comments, token = [], "0"
    while len(comments) < n:
        r = subprocess.run(["douyin-open-cli", "comment", "list", "--video-id", vid, "--page-size", "50",
                            "--page-token", token], capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout).get("data", {})
        body = (d.get("result") or {})
        body = body.get("data", body) if isinstance(body, dict) else {}
        if not body.get("comments"):
            # 有的版本业务体在 http_responses 里
            for h in d.get("http_responses") or []:
                bb = h.get("body") or {}
                if isinstance(bb, dict) and bb.get("data", {}).get("comments"):
                    body = bb["data"]
        cs = body.get("comments") or []
        comments += [{"text": c.get("text"), "digg": c.get("digg_count"), "replies": c.get("reply_comment_total"),
                      "time": c.get("create_time")} for c in cs]
        if not body.get("has_more") or not cs:
            break
        token = str(body.get("cursor"))
    comments.sort(key=lambda c: -(c["digg"] or 0))
    print(json.dumps({
        "id": vid, "title": b.get("ItemTitle"), "desc": b.get("Desc"), "create_time": b.get("CreateTime"),
        "stats": {"digg": st.get("DiggCountI64"), "comment": st.get("CommentCountI64"),
                  "share": st.get("ShareCountI64"), "collect": st.get("CollectCount")},
        "url": (info.get("ShareInfo") or {}).get("Url"),
        "transcript": text,
        "transcript_status": "ok" if text.strip() else "missing: 抖音没给这条生成文稿（约两成视频没有），只能按标题、简介和评论拆，要告诉用户",
        "comments_sampled": len(comments), "top_comments": comments[:30],
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
