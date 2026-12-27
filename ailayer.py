"""RecArch AI-native layer: machine-readable outputs, FAQ gate, Agent Skill copy.

Everything published here is derived from our own interpretation fields of a card (see PUBLIC_*). Nothing from source PDFs is read or written:
the card dict has no PDF text, and the `fulltext` block and `deployment.fulltext_refs` are never copied.

Used by build.py via a few hooks: faq_section() for card pages, build_ai_outputs() once per language, ai_page() for /ai/.
Data: data/faq/<id>.yaml (written by scripts/gen_faq.py, published only when `reviewed: true`).
"""
import copy, datetime, glob, json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SCHEMA_VERSION = "1.0"
NR = "not_reported"
NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
CJK = re.compile(r"[\u3400-\u9fff]")
PARENS = re.compile(r"[()\uff08\uff09]")
MCP_PLACEHOLDER = "https://mcp.recarch.example/mcp"

def numbers(text):
    """Same number tokens as build._NUM: digits with inner . or , groups, commas stripped first."""
    return set(NUM_RE.findall(str(text).replace(",", "")))

def mcp_url(): return os.environ.get("RECARCH_MCP_URL", "").strip().rstrip("/") or MCP_PLACEHOLDER
def mcp_is_placeholder(): return mcp_url() == MCP_PLACEHOLDER

# ---------------------------------------------------------------- FAQ data

FAQ_KEYS = ("key", "q_en", "a_en", "q_zh", "a_zh", "fields")

def load_faq(card_ids):
    """data/faq/<id>.yaml -> {id: {"reviewed": bool, "drop": set, "items": [...]}}. Structure errors stop the build."""
    import yaml
    out, errs = {}, []
    for f in sorted(glob.glob(os.path.join(ROOT, "data/faq/*.yaml"))):
        n = os.path.basename(f); d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        i = n[:-5]
        if d.get("id") != i: errs.append(f"faq/{n}: id must equal filename"); continue
        if i not in card_ids: continue     # FAQ of a retired or unknown card is never published
        if not isinstance(d.get("reviewed"), bool): errs.append(f"faq/{n}: reviewed must be true or false")
        keys = set()
        for k, it in enumerate(d.get("items") or []):
            miss = [x for x in FAQ_KEYS if not it.get(x)]
            if miss: errs.append(f"faq/{n}: item {k} missing {miss}")
            if it.get("key") in keys: errs.append(f"faq/{n}: duplicate item key {it.get('key')}")
            keys.add(it.get("key"))
            if PARENS.search(str(it.get("q_zh", "")) + str(it.get("a_zh", ""))): errs.append(f"faq/{n}: item {k}: no parentheses in Chinese copy")
        out[i] = {"reviewed": d.get("reviewed") is True, "drop": set(d.get("drop") or []), "items": d.get("items") or []}
    if errs: raise SystemExit("FAQ ERRORS:\n  " + "\n  ".join(errs))
    return out

FAQ = {}
def set_faq(f): FAQ.clear(); FAQ.update(f)

def published_faq(card_id, lang):
    """The only way FAQ text reaches any output: file reviewed: true, item not in `drop`."""
    e = FAQ.get(card_id)
    if not e or not e["reviewed"]: return []
    sfx = "zh" if lang == "zh" else "en"
    return [{"key": it["key"], "q": it["q_" + sfx], "a": it["a_" + sfx], "fields": it["fields"]} for it in e["items"] if it["key"] not in e["drop"]]

FAQ_HEAD = {"zh": "常见问题", "en": "Frequently asked questions"}
FAQ_NOTE = {"zh": "问答依据本卡编写。引用结果时，请一并核对测试场景、对照和来源。", "en": "These answers are based on this card. Check the setting, comparison, and source when citing a result."}
def faq_section(card_id, lang, E):
    items = published_faq(card_id, lang)
    if not items: return ""
    body = "".join(f'<details class="faq-i"><summary>{E(x["q"])}</summary><p>{E(x["a"])}</p></details>' for x in items)
    return f'<section class="blk faq" id="faq"><h2>{E(FAQ_HEAD[lang])}</h2><p class="stage-d">{E(FAQ_NOTE[lang])}</p>{body}</section>'

# ---------------------------------------------------------------- the public card

def _nr(v, nr_label):
    return nr_label if v == NR else v

def public_card(c, L, lang, site_url, nr_label):
    """Whitelist of published fields. L = label tables of the language (era, evid, code, depev, stage)."""
    pre = "" if lang == "zh" else "en/"
    d = c.get("deployment") or {}
    dep = {"checked_on": d["checked_on"]} if d.get("checked_on") else {}
    for k in ("online_evidence", "scenario", "ab_traffic", "ab_duration", "baseline", "training_compute", "serving_latency", "serving_qps", "inference_cost", "hardware"):
        if k in d: dep[k] = _nr(d[k], nr_label)
    if dep.get("online_evidence") in L["depev"]: dep["online_evidence_label"] = L["depev"][dep["online_evidence"]]
    if isinstance(d.get("online_lifts"), list): dep["online_lifts"] = [dict(x) for x in d["online_lifts"]]
    elif "online_lifts" in d: dep["online_lifts"] = nr_label
    if d.get("notes"): dep["notes"] = list(d["notes"])
    cd = c.get("code") or {}
    card = {
        "id": c["id"], "name": c["name"], "company": c["company"], "surface": c.get("surface"), "year": c["year"], "first_public": c.get("first_public"),
        "venue": c.get("venue"), "published_version_checked": c.get("published_version_checked"), "system_type": c["system_type"],
        "era": c["era"], "era_label": L["era"][c["era"]], "era_reason": c.get("era_reason"),
        "evidence_level": c["evidence_level"], "evidence_label": L["evid"][c["evidence_level"]],
        "tldr": c["tldr"].strip(), "summary": c["summary"].strip(), "core_idea": c.get("core_idea"), "deployed_in": c.get("deployed_in"),
        "scale_short": c.get("scale_short"), "key_result": c.get("key_result"), "paradigms": list(c.get("paradigms") or []),
        "stages": [{"stage": s["stage"], "stage_label": L["stage"].get(s["stage"], s["stage"]), "model_family": s.get("model_family"), "details": (s.get("details") or "").strip()} for s in c["stages"]],
        "id_tokenization": dict(c.get("id_tokenization") or {}), "features_signals": list(c.get("features_signals") or []),
        "training": dict(c.get("training") or {}), "serving_infra": c.get("serving_infra"),
        "scale": [dict(x) for x in c.get("scale") or []], "results_reported": c.get("results_reported"),
        "results_table": copy.deepcopy(c.get("results_table") or {}), "deployment": dep,
        "caveats": list(c.get("caveats") or []), "unknown_fields": list(c.get("unknown_fields") or []),
        "code": {"status": cd.get("status"), "status_label": L["code"].get(cd.get("status")), "repos": [{k: r.get(k) for k in ("url", "official", "owner", "note")} for r in cd.get("repos") or []]},
        "sources": [{"title": s["title"], "url": s["url"], "type": s["type"]} for s in c["sources"]], "primary_source": c["primary_source"],
        "version_note": c.get("version_note"), "added_on": c["added_on"], "last_verified": c["last_verified"],
        "updates": [dict(u) for u in c.get("updates") or []],
        "url": f"{site_url}/{pre}systems/{c['id']}/", "md_url": f"{site_url}/{pre}cards/{c['id']}.md",
    }
    if c.get("versions"):
        card["version"] = c["version"]
        card["versions"] = [{k: v[k] for k in ("name", "first_public", "source", "venue", "note") if k in v}
                            for v in c["versions"]]
    card["facts"] = facts(card, nr_label)
    card["faq"] = [{"q": x["q"], "a": x["a"], "fields": x["fields"]} for x in published_faq(c["id"], lang)]
    return {k: v for k, v in card.items() if v is not None}

def facts(card, nr_label):
    """Every numeric statement of the card with the path of the field it comes from, or the not-reported marker. Paths resolve inside the card entry."""
    out = [{"label": "year", "value": card["year"], "source": "year"}, {"label": "first_public", "value": card["first_public"], "source": "first_public"}]
    for i, s in enumerate(card.get("scale") or []):
        out.append({"label": s["metric"], "value": s.get("value"), "source": f"scale.{i}.value"})
    for g in ("online", "offline", "other"):
        for i, r in enumerate((card.get("results_table") or {}).get(g) or []):
            out.append({"label": f'{r.get("metric")} | {r.get("setting")}', "value": r.get("result"), "versus": r.get("versus"), "group": g, "source": f"results_table.{g}.{i}.result"})
    dep = card.get("deployment") or {}
    lifts = dep.get("online_lifts")
    if isinstance(lifts, list):
        for i, x in enumerate(lifts): out.append({"label": x["metric"], "value": x["value"], "source": f"deployment.online_lifts.{i}.value"})
    for k in ("ab_traffic", "ab_duration", "training_compute", "serving_latency", "serving_qps", "inference_cost", "hardware"):
        if k in dep:
            v = dep[k]
            out.append({"label": k, "value": None if v == nr_label else v, "reported": v != nr_label, "source": f"deployment.{k}", **({"status": nr_label} if v == nr_label else {})})
    return out

# ---------------------------------------------------------------- Markdown

MD = {
 "zh": {"by": "公司", "year": "年份", "venue": "发表", "preprint": "预印本", "era": "时代", "evid": "证据等级", "type": "类型", "page": "网页", "verified": "最近核对", "summary": "它是怎么做的", "stages": "所处阶段与模型",
        "idtok": "ID 与 token 化", "features": "输入特征", "training": "训练", "serving": "服务与规模", "results": "报告的结果", "deploy": "上线证据", "caveats": "读结果时要注意", "unknown": "文中未报告",
        "code": "代码", "sources": "来源", "faq": "常见问题", "scope": "说明", "nr": "未报告", "mode": "训练方式", "obj": "训练目标", "official": "官方", "unofficial": "非官方", "key": "核心思路", "dep": "部署场景",
        "online": "线上", "offline": "离线", "other": "其他", "vs": "对比", "notes": "备注", "unaff": "本文件由 RecArch 依据公开来源整理，只含我们自己的解读，不含论文原文。RecArch 问答与论文作者无关，也不代表作者。数字只来自卡片字段，未报告的写作未报告。"},
 "en": {"by": "Company", "year": "Year", "venue": "Venue", "preprint": "Preprint", "era": "Era", "evid": "Evidence level", "type": "Type", "page": "Page", "verified": "Last verified", "summary": "How it works", "stages": "Stages and models",
        "idtok": "IDs and tokenization", "features": "Input features", "training": "Training", "serving": "Serving and scale", "results": "Reported results", "deploy": "Deployment evidence", "caveats": "Caveats when reading the results", "unknown": "Not reported",
        "code": "Code", "sources": "Sources", "faq": "FAQ", "scope": "Notice", "nr": "not reported", "mode": "Mode", "obj": "Objectives", "official": "official", "unofficial": "unofficial", "key": "Core idea", "dep": "Deployment scenario",
        "online": "Online", "offline": "Offline", "other": "Other", "vs": "versus", "notes": "Notes", "unaff": "This file is written by RecArch from public sources. It holds our own interpretation only, never text from the papers. The RecArch Q&A is not affiliated with the paper authors and does not speak for them. Numbers come only from the card fields; anything not reported is marked as such."},
}
DEP_LABEL = {
 "zh": {"ab_traffic": "A/B 流量", "ab_duration": "A/B 时长", "baseline": "对比基线", "training_compute": "训练算力", "serving_latency": "服务延迟", "serving_qps": "服务 QPS", "inference_cost": "推理成本", "hardware": "硬件"},
 "en": {"ab_traffic": "A/B traffic", "ab_duration": "A/B duration", "baseline": "Baseline", "training_compute": "Training compute", "serving_latency": "Serving latency", "serving_qps": "Serving QPS", "inference_cost": "Inference cost", "hardware": "Hardware"},
}

def card_md(card, lang):
    m = MD[lang]; nr = m["nr"]; o = []
    a = o.append; sep = "\n"
    a(f'# {card["name"]}'); a(""); a(f'> {card["tldr"]}'); a("")
    a(f'- {m["by"]}: {card["company"]}'); a(f'- {m["year"]}: {card["year"]} ({card["first_public"]})' if lang == "en" else f'- {m["year"]}: {card["year"]}，{card["first_public"]}')
    a(f'- {m["venue"]}: {card.get("venue") or m["preprint"]}'); a(f'- {m["era"]}: {card["era_label"]}'); a(f'- {m["evid"]}: {card["evidence_label"]}')
    if card.get("venue"):
        verified = card["published_version_checked"]
        a("- " + (("已核对出版全文" if verified else "尚未核对出版全文") if lang == "zh" else
                  ("Published full text checked" if verified else "Published full text not yet checked")))
    a(f'- {m["page"]}: {card["url"]}'); a(f'- {m["verified"]}: {card["last_verified"]}'); a("")
    if card.get("core_idea"): a(f'**{m["key"]}**: {card["core_idea"]}'); a("")
    a(f'## {m["summary"]}'); a(""); a(card["summary"]); a("")
    a(f'## {m["stages"]}'); a("")
    for s in card["stages"]:
        a(f'- **{s["stage_label"]}**: {s.get("model_family") or nr}'); 
        if s.get("details"): a(f'  {s["details"]}')
    a("")
    idt = card.get("id_tokenization") or {}
    if idt.get("approach") or idt.get("details"):
        a(f'## {m["idtok"]}'); a("")
        if idt.get("approach"): a(idt["approach"]); a("")
        if idt.get("details"): a(idt["details"]); a("")
    if card.get("features_signals"):
        a(f'## {m["features"]}'); a("")
        for f in card["features_signals"]: a(f"- {f}")
        a("")
    tr = card.get("training") or {}
    if tr:
        a(f'## {m["training"]}'); a("")
        if tr.get("mode"): a(f'- {m["mode"]}: {tr["mode"]}')
        if tr.get("objectives"): a(f'- {m["obj"]}: ' + "; ".join(tr["objectives"]))
        if tr.get("notes"): a(f'- {tr["notes"]}')
        a("")
    if card.get("serving_infra") or card.get("scale"):
        a(f'## {m["serving"]}'); a("")
        if card.get("serving_infra"): a(card["serving_infra"]); a("")
        for s in card.get("scale") or []: a(f'- {s["metric"]}: {s.get("value")}')
        a("")
    a(f'## {m["results"]}'); a("")
    if card.get("results_reported"): a(card["results_reported"]); a("")
    rt = card.get("results_table") or {}
    for g in ("online", "offline", "other"):
        for r in rt.get(g) or []:
            a(f'- [{m[g]}] {r["setting"]}: {r["method"]}, {r["metric"]} {r["result"]}, {m["vs"]} {r["versus"]}')
    a("")
    dep = card.get("deployment") or {}
    if dep:
        a(f'## {m["deploy"]}'); a("")
        a(f'- {m["evid"]}: {dep.get("online_evidence_label", "")}')
        if dep.get("checked_on"):
            a("- " + ("部署复核日期" if lang == "zh" else "Deployment checked") + " · " + dep["checked_on"])
        if dep.get("scenario"): a(f'- {m["dep"]}: {dep["scenario"]}')
        for k in ("ab_duration", "ab_traffic", "baseline", "training_compute", "serving_latency", "serving_qps", "inference_cost", "hardware"):
            if k in dep: a(f'- {DEP_LABEL[lang][k]}: {dep[k]}')
        if isinstance(dep.get("online_lifts"), list):
            for x in dep["online_lifts"]: a(f'- {x["metric"]}: {x["value"]}')
        for x in dep.get("notes") or []: a(f"- {x}")
        a("")
    if card.get("versions"):
        a("## 版本沿革" if lang == "zh" else "## Version history")
        a("")
        for v in card["versions"]:
            label = v["name"]
            if label == card["version"]:
                label += " · 本卡版本" if lang == "zh" else " · Featured version"
            a(f'- {v["first_public"]} **{label}** — {v["note"]} <{v["source"]}>')
        a("")
    if card.get("caveats") or card.get("version_note"):
        a(f'## {m["caveats"]}'); a("")
        for x in card.get("caveats") or []: a(f"- {x}")
        if card.get("version_note"): a(f'- {card["version_note"]}')
        a("")
    if card.get("unknown_fields"):
        a(f'## {m["unknown"]}'); a("")
        for x in card["unknown_fields"]: a(f"- {x}")
        a("")
    a(f'## {m["code"]}'); a(""); a(f'- {card["code"].get("status_label")}')
    for r in card["code"]["repos"]: a(f'- {r["url"]} ({m["official"] if r["official"] else m["unofficial"]}): {r["note"]}' if lang == "en" else f'- {r["url"]}，{m["official"] if r["official"] else m["unofficial"]}：{r["note"]}')
    a("")
    a(f'## {m["sources"]}'); a("")
    for s in card["sources"]: a(f'- [{s["title"]}]({s["url"]})')
    a("")
    if card.get("faq"):
        a(f'## {m["faq"]}'); a("")
        for x in card["faq"]: a(f'**{x["q"]}**'); a(""); a(x["a"]); a("")
    a("---"); a(m["unaff"]); a("")
    return sep.join(o)

def topic_md(t, lang, site_url):
    pre = "" if lang == "zh" else "en/"
    o = [f'# {t["title"]}', "", f'> {t["summary"]}', "", f'{site_url}/{pre}topics/{t["slug"]}/', "", t["problem"], "", t["question"], ""]
    o += [*t["framing"], ""]
    for m in t["members"]: o.append(f'- {m["id"]}: {m["approach"]}')
    o.append("")
    for d in t["decisions"]: o.append(f'- {d["when"]} {d["then"]} [{", ".join(d["cards"])}]')
    o.append("")
    for s in t["differences"]: o += [f'### {s["heading"]}', "", s["text"], f'[{", ".join(s["cards"])}]', ""]
    return "\n".join(o)

# ---------------------------------------------------------------- llms.txt, llms-full.txt, cards.json

HEAD = {
 "zh": {"title": "RecArch", "blurb": "RecArch 是工业推荐、搜索和排序系统的结构化架构库，每张卡片依据公开来源的全文整理，未报告的信息一律写作未报告。以下内容只含我们自己的解读，不含论文原文。RecArch 问答与论文作者无关，也不代表作者。",
        "cards": "系统卡片", "topics": "专题", "optional": "可选", "full": "全部卡片的 Markdown 合集，只含我们的解读", "json": "结构化数据，每个数字字段带来源字段路径或未报告", "mcp": "只读 MCP 服务，工具为 search_cards、get_card、compare_topic", "ai": "用 AI 查阅 RecArch", "skill": "Agent Skill 包", "maintainer": "维护者研究主页与专题索引", "en": "English version"},
 "en": {"title": "RecArch", "blurb": "RecArch is a structured database of industrial recommender, search and ranking architectures. Every card is written from the full text of its public sources and anything unreported is marked not reported. This content holds our own interpretation only, never text from the papers. The RecArch Q&A is not affiliated with the paper authors and does not speak for them.",
        "cards": "System cards", "topics": "Topics", "optional": "Optional", "full": "All cards as one Markdown file, our interpretation only", "json": "Structured data; every numeric field carries its source field path or not reported", "mcp": "Read-only MCP server with the tools search_cards, get_card and compare_topic", "ai": "Use RecArch with your AI", "skill": "Agent Skill pack", "maintainer": "Maintainer research index", "en": "中文版"},
}

def oneline(s): return " ".join(str(s).split())

def llms_txt(cards, topics, lang, site_url):
    h = HEAD[lang]; pre = "" if lang == "zh" else "en/"; other = f"{site_url}/" + ("en/llms.txt" if lang == "zh" else "llms.txt")
    o = [f'# {h["title"]}', "", f'> {h["blurb"]}', "", f'## {h["cards"]}', ""]
    for c in cards: o.append(f'- [{c["name"]}, {c["company"]}, {c["year"]}]({c["md_url"]}): {oneline(c["tldr"])}')
    o += ["", f'## {h["topics"]}', ""]
    for t in topics: o.append(f'- [{t["title"]}]({site_url}/{pre}topics/{t["slug"]}/): {oneline(t["summary"])}')
    o += ["", f'## {h["optional"]}', "",
          f'- [llms-full.txt]({site_url}/{pre}llms-full.txt): {h["full"]}', f'- [cards.json]({site_url}/{pre}cards.json): {h["json"]}',
          f'- [{h["ai"]}]({site_url}/{pre}ai/)', f'- [{h["skill"]}]({site_url}/skill/recarch/SKILL.md)',
          f'- [{h["maintainer"]}](https://jdding.github.io/llms.txt)', f'- [{h["en"]}]({other})', ""]
    if not mcp_is_placeholder(): o.insert(-2, f'- [MCP]({mcp_url()}): {h["mcp"]}')
    return "\n".join(o)

def llms_full(cards, topics, lang, site_url):
    h = HEAD[lang]; o = [f'# {h["title"]}', "", f'> {h["blurb"]}', ""]
    for t in topics: o += ["", topic_md(t, lang, site_url), "", "-----", ""]
    for c in cards: o += ["", card_md(c, lang), "-----", ""]
    return "\n".join(o)

def cards_json(cards, topics, lang, site_url, generated):
    pre = "" if lang == "zh" else "en/"
    return {"schema_version": SCHEMA_VERSION, "site": "RecArch", "language": "zh-CN" if lang == "zh" else "en", "base_url": f"{site_url}/{pre}", "generated": generated,
            "notice": HEAD[lang]["blurb"], "count": len(cards),
            "numeric_fields": ("每个数字都在 facts 里带 source，即它在本条目里的字段路径；没有报告的数字写作未报告。" if lang == "zh" else "Every number appears in facts with `source`, the field path inside this entry; a number the source does not report is marked not reported."),
            "cards": cards,
            "topics": [{"slug": t["slug"], "title": t["title"], "summary": t["summary"], "problem": t["problem"], "question": t["question"], "framing": t["framing"],
                        "members": t["members"], "decisions": t["decisions"], "differences": t["differences"], "url": f'{site_url}/{pre}topics/{t["slug"]}/'} for t in topics]}

def build_ai_outputs(write, lang, active_cards, topics, L, site_url, nr_label):
    """Called once per language by build.main(). `write(path, text)` is relative to the language root."""
    cards = [public_card(c, L, lang, site_url, nr_label) for c in active_cards]
    generated = max(c["last_verified"] for c in cards)
    for c in cards: write(f"cards/{c['id']}.md", card_md(c, lang))
    write("llms.txt", llms_txt(cards, topics, lang, site_url)); write("llms-full.txt", llms_full(cards, topics, lang, site_url))
    write("cards.json", json.dumps(cards_json(cards, topics, lang, site_url, generated), ensure_ascii=False, indent=1) + "\n")
    return cards

# ---------------------------------------------------------------- Skill, analytics, /ai/ page

def render_skill(out_dir):
    src = os.path.join(ROOT, "skill", "recarch", "SKILL.md")
    if not os.path.exists(src): return
    site = os.environ.get("SITE_URL", "https://jdding.github.io/recarch").rstrip("/")
    t = open(src, encoding="utf-8").read().replace("https://jdding.github.io/recarch", site)
    if mcp_is_placeholder():
        t = re.sub(r"<!-- MCP_LIVE_START -->.*?<!-- MCP_LIVE_END -->\n?", "", t, flags=re.S)
        t = t.replace("<!-- STATIC_ONLY_START -->\n", "").replace("\n<!-- STATIC_ONLY_END -->", "")
    else:
        t = re.sub(r"<!-- STATIC_ONLY_START -->.*?<!-- STATIC_ONLY_END -->\n?", "", t, flags=re.S)
        t = t.replace("<!-- MCP_LIVE_START -->\n", "").replace("\n<!-- MCP_LIVE_END -->", "")
        t = t.replace(MCP_PLACEHOLDER, mcp_url())
    os.makedirs(os.path.join(out_dir, "skill", "recarch"), exist_ok=True)
    open(os.path.join(out_dir, "skill", "recarch", "SKILL.md"), "w", encoding="utf-8").write(t)

def analytics_snippet():
    """Cloudflare Web Analytics beacon, only when RECARCH_CF_BEACON_TOKEN is set. Default: off, nothing is injected."""
    tok = os.environ.get("RECARCH_CF_BEACON_TOKEN", "").strip()
    if not tok: return ""
    if not re.fullmatch(r"[A-Za-z0-9]{16,64}", tok): raise SystemExit("RECARCH_CF_BEACON_TOKEN must be the 32-character token from Cloudflare Web Analytics")
    return f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{tok}"}}\'></script>'


PAGE = {
 "zh": {
  "title": HEAD["zh"]["ai"],
  "desc": "用你常用的 AI 助手查找工业推荐、搜索和排序系统，对比架构与上线证据。立即试用示例提示词，或读取公开数据和 Agent Skill。",
  "lead": "用你常用的 AI 助手查找工业推荐、搜索和排序系统，对比方案，再沿系统卡核对上线证据和原始来源。",
  "coverage": "{cards} 张系统卡 · {topics} 个专题 · 中英双语", "index": "打开索引", "skill_jump": "安装 Skill",
  "prompt_h": "试一次方案对比", "prompt_help": "复制提示词，粘贴到你常用的 AI 助手。",
  "prompt": "请读这两张 RecArch 卡片，比较 EdgeRec 和 RecGPT-Mobile。候选从哪里来？手机和云端各负责什么？请分开说明 A/B 结果和上线覆盖，注明对照、测试场景及未报告项，附上卡片和原始来源链接。",
  "copy": "复制提示词", "copied": "已复制", "copy_failed": "已选中提示词，请手动复制。",
  "data_h": "按需读取数据", "card_md": "单卡 Markdown",
  "ls": "查找系统卡和专题，按链接继续阅读。", "lm": "只问一个系统时，打开对应卡片的 Markdown。此链接以 EdgeRec 为例。",
  "lj": "批量筛选或对比，数字可追溯到卡片字段。", "lf": "一次读取全部系统卡和专题。",
  "skill_h": "安装 Agent Skill", "skill": "让支持 Agent Skills 的工具按同一套规则查卡、引用来源，保留未报告项。把文件放进工具的 skills 目录。",
  "skill_cmd_h": "查看 Claude Code 安装命令", "skill_link": "下载 SKILL.md",
  "faq_h": "常见问题", "feedback": "提交纠错",
  "access_q": "我的 AI 打不开链接怎么办？", "access_a": "先在浏览器打开单卡 Markdown，把正文粘贴到对话，或上传文件。直接用链接时，你的工具需要能读取网页。",
  "sources_q": "怎样核对 AI 回答里的数字？", "sources_a": "先打开它引用的卡片，核对场景、对照和测试条件，再沿来源链接读论文或官方工程资料。用 JSON 时，可通过 facts 里的 source 找到数字所在的字段。原文未报告的结果保留为未报告。",
  "coverage_q": "为什么有些卡片没有常见问题？", "coverage_a": "每张卡都有 Markdown 和 JSON 条目。经复核的卡片问答会同时出现在网页、单卡 Markdown 和 JSON 里。",
  "privacy_q": "RecArch 会收到我的提示词吗？", "privacy_a": "使用本页的静态文件时，提示词发给你选择的 AI 助手。RecArch 通过 GitHub Pages 提供文件，接收不到你的提示词。",
  "what_h": "远程 MCP 服务", "what": "只读 MCP 服务提供三个工具：search_cards 按关键词搜卡片，get_card 取一张卡片的完整内容，compare_topic 按专题或按卡片对比。它读到的只有我们自己的解读，不含论文原文。",
  "mcp_h": "接入远程 MCP", "mcp_note": "选择以下任意客户端配置只读 MCP 连接。",
  "claude_h": "Claude", "claude_a": "Claude 网页版或桌面版：设置，连接器，添加自定义连接器，名称填 RecArch，地址填下面这一行。", "claude_b": "Claude Code 命令行：",
  "cursor_h": "Cursor", "cursor_a": "把下面的内容加入 ~/.cursor/mcp.json，项目级配置放在 .cursor/mcp.json：",
  "chatgpt_h": "ChatGPT", "chatgpt_a": "ChatGPT 网页版：Plugins，加号，Add custom MCP server，名称填 RecArch，连接地址填下面这一行，认证选 No authentication，勾选风险提示后创建。是否可用取决于你的套餐和工作区策略。",
  "mcp_privacy": "远程 MCP 只读且无需登录。它记录每日调用次数、分工具调用次数、由 IP 与日期单向哈希生成的匿名会话标识，以及零结果关键词，不保存 IP 原文。"},
 "en": {
  "title": HEAD["en"]["ai"],
  "desc": "Find and compare industrial recommender, search, and ranking systems with your AI assistant. Try the example prompt or use the open data and Agent Skill.",
  "lead": "Find and compare industrial recommender, search, and ranking systems with your AI assistant. Follow each system card back to its deployment evidence and original sources.",
  "coverage": "{cards} system cards · {topics} topics · Chinese and English", "index": "Open the index", "skill_jump": "Install the skill",
  "prompt_h": "Try a system comparison", "prompt_help": "Copy this prompt into your AI assistant.",
  "prompt": "Read these two RecArch cards and compare EdgeRec with RecGPT-Mobile. Where do candidates come from, and what runs on the phone and in the cloud? Keep A/B results and serving coverage separate. Include the baseline, test setting, and any unreported details, and link to the cards and original sources.",
  "copy": "Copy prompt", "copied": "Copied", "copy_failed": "Prompt selected. Copy it manually.",
  "data_h": "Choose what to read", "card_md": "Single-card Markdown",
  "ls": "Find a system card or topic and follow its link.", "lm": "Read one system card. This link opens the EdgeRec example.",
  "lj": "Filter and compare cards in code, with field paths for reported numbers.", "lf": "Read all system cards and topics in one file.",
  "skill_h": "Install the Agent Skill", "skill": "Give tools that support Agent Skills instructions for finding cards, citing sources, and keeping unreported details explicit. Put the file in your tool’s skills directory.",
  "skill_cmd_h": "Show the Claude Code install command", "skill_link": "Download SKILL.md",
  "faq_h": "Frequently asked questions", "feedback": "Report a correction",
  "access_q": "What if my AI can’t open links?", "access_a": "Open a card’s Markdown in your browser, then paste the text into the chat or upload the file. Reading a link directly requires web access in your AI tool.",
  "sources_q": "How do I check a number in an AI answer?", "sources_a": "Open the cited card to check the setting, baseline, and test conditions, then follow its links to the paper or official engineering write-up. In JSON, the source field in facts tells you where the number is recorded. Keep anything the source leaves out marked as not reported.",
  "coverage_q": "Why don’t all cards have an FAQ?", "coverage_a": "Every card has a Markdown file and a JSON entry. Reviewed Q&A appears on the card page, in the Markdown, and in JSON.",
  "privacy_q": "Does RecArch receive my prompts?", "privacy_a": "When you use the static files on this page, your prompts go to the AI assistant you choose. RecArch serves the files through GitHub Pages and does not receive your prompts.",
  "what_h": "Remote MCP server", "what": "A read-only MCP server with three tools: search_cards finds cards by keyword, get_card returns one full card, compare_topic compares a topic or a set of cards. It reads only our own interpretation, never text from the papers.",
  "mcp_h": "Connect over MCP", "mcp_note": "Configure the read-only MCP endpoint in any supported client below.",
  "claude_h": "Claude", "claude_a": "Claude on web or desktop: Settings, Connectors, Add custom connector, name it RecArch and paste the URL below.", "claude_b": "Claude Code in the terminal:",
  "cursor_h": "Cursor", "cursor_a": "Add this to ~/.cursor/mcp.json, or to .cursor/mcp.json for one project:",
  "chatgpt_h": "ChatGPT", "chatgpt_a": "ChatGPT on the web: Plugins, the plus button, Add custom MCP server, name it RecArch, paste the URL below, choose No authentication, accept the risk notice and create it. Availability depends on your plan and workspace policy.",
  "mcp_privacy": "Remote MCP is read-only and requires no sign-in. It records daily and per-tool call counts, anonymous session IDs derived from a one-way hash of IP and date, and zero-result queries. Raw IP addresses are never stored."},
}

def ai_page_body(lang, site_url, E, cards, topics):
    p = PAGE[lang]; pre = "" if lang == "zh" else "en/"
    if lang == "zh":
        for k, v in p.items():
            if PARENS.search(v): raise SystemExit(f"ai page zh copy has parentheses: {k}")
    code = lambda s: f'<pre class="code"><code>{E(s)}</code></pre>'
    site_files = f"{site_url}/{pre}"
    edge_md = "cards/alibaba-edgerec-2020.md"
    mobile_md = "cards/taobao-recgpt-mobile.md"
    prompt = f'{p["prompt"]}\n\n{site_files}{edge_md}\n{site_files}{mobile_md}'
    timing = ("比较 NAR4Rec、NextGen 和 DeGRe。分别列出对照、分流、耗时单位与测量范围。哪些是整批、阶段或相对基线的增量？缺项写未报告，并给出卡片和原文链接。" if lang == "zh" else
              "Compare NAR4Rec, NextGen and DeGRe. Give the control, traffic split, timing unit and scope. Which times cover batches, stages or increments over a baseline? Mark missing values as unreported. Link the cards and original sources.")
    timing_files = ("kuaishou-nar4rec-2024", "taobao-nextgen-2026", "alibaba-degre-2026")
    timing_prompt = timing + "\n\n" + "\n".join(f"{site_files}cards/{cid}.md" for cid in timing_files)
    skill = "skill/recarch/SKILL.md"
    install_cmd = f"mkdir -p ~/.claude/skills/recarch && curl -fsSL {site_url}/{skill} -o ~/.claude/skills/recarch/SKILL.md"
    files = (("llms.txt", "llms.txt", "ls"), (edge_md, p["card_md"], "lm"),
             ("cards.json", "cards.json", "lj"), ("llms-full.txt", "llms-full.txt", "lf"))
    links = "".join(f'<li><a href="../{path}">{E(label)}</a><span>{E(p[key])}</span></li>' for path, label, key in files)
    faq = "".join(
        f'<details class="faq-i" id="{k}"><summary>{E(p[k + "_q"])}</summary><p>{E(p[k + "_a"])}</p></details>'
        for k in ("access", "sources", "coverage", "privacy")
    )
    mcp_blk = ""
    if not mcp_is_placeholder():
        url = mcp_url()
        cj = json.dumps({"mcpServers": {"recarch": {"url": url}}}, indent=2)
        what_blk = f'<section class="blk" id="what"><h2>{E(p["what_h"])}</h2><p>{E(p["what"])}</p></section>'
        mcp_blk = (
            f'<section class="blk" id="mcp"><h2>{E(p["mcp_h"])}</h2><p class="stage-d">{E(p["mcp_note"])}</p>'
            f'<h3>{E(p["claude_h"])}</h3><p>{E(p["claude_a"])}</p>{code(url)}<p>{E(p["claude_b"])}</p>{code("claude mcp add --transport http recarch " + url)}'
            f'<h3>{E(p["cursor_h"])}</h3><p>{E(p["cursor_a"])}</p>{code(cj)}'
            f'<h3>{E(p["chatgpt_h"])}</h3><p>{E(p["chatgpt_a"])}</p>{code(url)}</section>'
        )
        mcp_blk = what_blk + mcp_blk + f'<p>{E(p["mcp_privacy"])}</p>'
    return f"""<div class="wrap"><article class="sys ai">
<div class="ai-start">
  <div>
    <h1>{E(p["title"])}</h1>
    <p class="lead">{E(p["lead"])}</p>
    <p class="ai-coverage">{E(p["coverage"].format(cards=cards, topics=topics))}</p>
    <div class="ai-actions"><a class="btn btn-alt" href="../llms.txt">{E(p["index"])}</a><a href="#skill">{E(p["skill_jump"])}</a></div>
  </div>
  <section class="ai-example" aria-labelledby="ai-example-title">
    <h2 id="ai-example-title">{E(p["prompt_h"])}</h2>
    <p>{E(p["prompt_help"])}</p>
    <pre id="ai-prompt">{E(prompt)}</pre>
    <div class="ai-actions">
      <button class="btn" type="button" data-copy-prompt data-copied="{E(p["copied"])}" data-copy-failed="{E(p["copy_failed"])}" aria-controls="ai-prompt" hidden>{E(p["copy"])}</button>
      <span id="ai-copy-status" role="status"></span>
    </div>
  </section>
</div>
<div class="ai-access">
  <section class="blk" id="nomcp"><h2>{E(p["data_h"])}</h2><ul class="ai-files">{links}</ul>
    <details class="faq-i"><summary>{"实战示例 · 比较重排耗时" if lang == "zh" else "Worked example · Comparing reranking latency"}</summary>
      {code(timing_prompt)}
      <a href="../compare/?ids={','.join(timing_files)}">{"查看三张卡的对照" if lang == "zh" else "Inspect the three cards side by side"}</a>
    </details></section>
  <section class="blk ai-skill" id="skill">
    <h2>{E(p["skill_h"])}</h2><p>{E(p["skill"])}</p>
    <p><a class="btn btn-alt" href="../{'../' if pre else ''}{skill}" download>{E(p["skill_link"])}</a></p>
    <details><summary>{E(p["skill_cmd_h"])}</summary>{code(install_cmd)}</details>
  </section>
</div>
<section class="blk ai-faq" id="notice"><h2>{E(p["faq_h"])}</h2>{faq}<p><a href="../about/#feedback">{E(p["feedback"])}</a></p></section>
{mcp_blk}
</article></div>"""
