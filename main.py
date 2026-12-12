from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from .config import ADMIN_TOKEN
from .db import Session, Post
from .rubino_adapter import RubinoAdapter
from datetime import datetime, timezone

app = FastAPI(title="Rubino PRO")
rubino = RubinoAdapter()

def page(token: str):
    db = Session()
    posts = db.query(Post).order_by(Post.id.desc()).limit(25).all()
    drafts = db.query(Post).filter_by(status="draft").count()
    scheduled = db.query(Post).filter_by(status="scheduled").count()
    rows = "".join(
        f"<article><b>#{p.id} · {p.status}</b><p>{p.caption.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')}</p></article>"
        for p in posts
    ) or "<p class='muted'>هنوز پیش‌نویسی ندارید.</p>"
    db.close()
    return f'''<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Rubino PRO</title><style>
    *{{box-sizing:border-box}}body{{margin:0;background:#0d1524;color:#edf2ff;font-family:Tahoma,Arial}}
    header{{padding:22px 5%;background:#17243a}}main{{max-width:1000px;margin:25px auto;padding:0 16px}}
    .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}}
    .card{{background:#17243a;border:1px solid #293b58;border-radius:16px;padding:18px}}
    .muted{{color:#a9b8d0;font-size:13px}}.num{{font-size:26px;font-weight:bold;margin:8px 0}}
    textarea,input,button{{font:inherit;width:100%;padding:12px;border-radius:10px;margin-top:9px}}
    textarea,input{{border:1px solid #354969;background:#0d192b;color:white}}button{{background:#7157e8;color:white;border:0;cursor:pointer}}
    article{{border-top:1px solid #30415d;padding:10px 0}}.warn{{color:#f6cb74}}
    </style><header><b>Rubino PRO</b><div class="muted">پنل مدیریت صفحه روبینو · یک صفحه</div></header>
    <main><div class="grid">
    <section class="card"><div class="muted">وضعیت اتصال روبینو</div><div class="num warn">متصل نشده</div><p class="muted">انتشار زنده تا تأیید روش اتصال مجاز غیرفعال است.</p></section>
    <section class="card"><div class="muted">پیش‌نویس‌ها</div><div class="num">{drafts}</div></section>
    <section class="card"><div class="muted">زمان‌بندی‌شده</div><div class="num">{scheduled}</div></section>
    </div><div class="grid" style="margin-top:15px">
    <section class="card"><h3>ساخت پیش‌نویس</h3><form method="post" action="/draft"><input type="hidden" name="token" value="{token}">
    <textarea name="caption" rows="5" placeholder="متن پست و کپشن..." required></textarea><button>ذخیره پیش‌نویس</button></form></section>
    <section class="card"><h3>قابلیت‌ها</h3><p>✓ پنل واکنش‌گرا برای موبایل و کامپیوتر</p><p>✓ ذخیره پیش‌نویس</p><p>✓ آماده‌سازی صف زمان‌بندی</p><p class="warn">○ انتشار، کامنت و آمار زنده: در انتظار اتصال مجاز</p></section>
    </div><section class="card" style="margin-top:15px"><h3>آخرین محتواها</h3>{rows}</section></main></html>'''

@app.get("/", response_class=HTMLResponse)
def home(token: str = ""):
    if token != ADMIN_TOKEN:
        return '''<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font-family:Tahoma;background:#101827;color:white;display:grid;place-items:center;min-height:90vh"><form method="post" action="/login"><h2>ورود به Rubino PRO</h2><input name="token" type="password" placeholder="رمز مدیریت" required><button>ورود</button></form></body></html>'''
    return page(token)

@app.post("/login")
def login(token: str = Form(...)):
    if token != ADMIN_TOKEN:
        return HTMLResponse("رمز نادرست است", status_code=401)
    return RedirectResponse(f"/?token={token}", status_code=303)

@app.post("/draft")
def draft(caption: str = Form(...), token: str = Form(...)):
    if token != ADMIN_TOKEN:
        return HTMLResponse("دسترسی غیرمجاز", status_code=401)
    db = Session()
    db.add(Post(caption=caption.strip()))
    db.commit()
    db.close()
    return RedirectResponse(f"/?token={token}", status_code=303)

@app.get("/health")
def health():
    return {"ok": True, "rubino_connected": rubino.enabled, "utc": datetime.now(timezone.utc).isoformat()}
