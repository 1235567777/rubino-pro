from fastapi import FastAPI, Form, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import os
import secrets
from fastapi.responses import HTMLResponse, RedirectResponse
from pathlib import Path
import sqlite3
from datetime import datetime

ROOT = Path(__file__).parent
DB = ROOT / "rubino_pro.db"
security = HTTPBasic()
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")

def require_admin(credentials: HTTPBasicCredentials = Depends(security)):
    if not ADMIN_PASSWORD:
        raise HTTPException(status_code=503, detail="Admin password is not configured")
    user_ok = secrets.compare_digest(credentials.username, ADMIN_USERNAME)
    pass_ok = secrets.compare_digest(credentials.password, ADMIN_PASSWORD)
    if not (user_ok and pass_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="نام کاربری یا رمز عبور اشتباه است",
            headers={"WWW-Authenticate": "Basic"},
        )

app = FastAPI(title="Rubino PRO", dependencies=[Depends(require_admin)])

def connect():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    with connect() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            scheduled_at TEXT,
            status TEXT NOT NULL DEFAULT 'draft',
            created_at TEXT NOT NULL
        )""")
        c.execute("""CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY, value TEXT NOT NULL
        )""")
        c.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('page_name','صفحه روبینو من')")

init_db()

def render(body: str):
    return HTMLResponse(f"""<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rubino PRO</title><link rel="stylesheet" href="/style.css"></head>
<body><header><div class="brand">Rubino <b>PRO</b></div><span>پنل مدیریت یک صفحه روبینو</span></header>
<nav><a href="/">داشبورد</a><a href="/posts">مدیریت پست‌ها</a><a href="/comments">نظرات</a><a href="/settings">تنظیمات</a></nav>
<main>{body}</main><footer>Rubino PRO · نسخه اولیه</footer></body></html>""")

@app.get("/style.css")
def stylesheet():
    return HTMLResponse(STYLE, media_type="text/css")

STYLE = """*{box-sizing:border-box}body{margin:0;background:#0e1728;color:#eef3ff;font-family:Tahoma,Arial,sans-serif}header{display:flex;justify-content:space-between;align-items:center;padding:18px 6%;background:#121f35;border-bottom:1px solid #263958}.brand{font-size:22px;font-weight:bold}.brand b{color:#9d87ff}nav{display:flex;gap:10px;flex-wrap:wrap;padding:14px 6%;background:#14233b}a{color:#c9bdff;text-decoration:none}nav a{padding:9px 13px;background:#20324f;border-radius:9px}main{max-width:900px;margin:28px auto;padding:0 16px}.hero,.card,.stat{background:#182943;border:1px solid #2b4162;border-radius:17px;padding:22px;margin-bottom:18px}.hero h1{margin-top:0}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:18px}.stat{margin:0}.stat small,.post small{display:block;color:#aebbd1;margin-bottom:8px}.stat strong{font-size:30px}.stack{display:flex;flex-direction:column;gap:10px}input,textarea{width:100%;padding:13px;border:1px solid #425a7d;border-radius:10px;background:#0f1c30;color:white;font:inherit}textarea{min-height:130px;resize:vertical}.btn,button{display:inline-block;border:0;border-radius:10px;background:#7657ee;color:white;padding:12px 18px;font:inherit;cursor:pointer}.danger{background:#a83d54;padding:8px 12px}.post{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 0;border-bottom:1px solid #344963}.notice{background:#302b47;border-right:4px solid #a18bff;padding:13px;border-radius:8px;line-height:1.9}.muted,footer{color:#aebbd1}footer{text-align:center;padding:25px}@media(max-width:600px){.stats{grid-template-columns:1fr}.post{align-items:flex-start}}"""

@app.get("/", response_class=HTMLResponse)
def home():
    with connect() as c:
        total = c.execute("SELECT COUNT(*) n FROM posts").fetchone()["n"]
        scheduled = c.execute("SELECT COUNT(*) n FROM posts WHERE status='scheduled'").fetchone()["n"]
        drafts = c.execute("SELECT COUNT(*) n FROM posts WHERE status='draft'").fetchone()["n"]
    return render(f"""<section class="hero"><h1>خوش آمدی 👋</h1><p>پنل فارسی مدیریت صفحه روبینو</p></section>
<section class="stats"><div class="stat"><small>همه پست‌ها</small><strong>{total}</strong></div>
<div class="stat"><small>زمان‌بندی‌شده</small><strong>{scheduled}</strong></div>
<div class="stat"><small>پیش‌نویس‌ها</small><strong>{drafts}</strong></div></section>
<section class="card"><h2>وضعیت اتصال روبینو</h2><p class="notice">این نسخه پنل اولیه است. انتشار واقعی، دریافت نظرات و آمار زنده تا زمان فراهم‌شدن API رسمی یا دسترسی مجاز فعال نیست.</p><a class="btn" href="/posts">مدیریت پست‌ها</a></section>""")

@app.get("/posts", response_class=HTMLResponse)
def posts():
    with connect() as c:
        rows = c.execute("SELECT * FROM posts ORDER BY id DESC").fetchall()
    items = "".join(f"""<article class="post"><div><b>{r['content'][:100]}</b><small>{r['scheduled_at'] or 'بدون زمان'} · {r['status']}</small></div><form method="post" action="/posts/{r['id']}/delete"><button class="danger">حذف</button></form></article>""" for r in rows)
    return render(f"""<section class="card"><h1>مدیریت پست‌ها</h1>
<form method="post" action="/posts" class="stack"><label>متن پست</label><textarea name="content" required placeholder="متن پست را بنویس..."></textarea>
<label>زمان انتشار (اختیاری)</label><input name="scheduled_at" type="datetime-local"><button class="btn">ذخیره پست</button></form></section>
<section class="card"><h2>فهرست پست‌ها</h2>{items or '<p class="muted">هنوز پستی ثبت نشده است.</p>'}</section>""")

@app.post("/posts")
def add_post(content: str = Form(...), scheduled_at: str = Form("")):
    status = "scheduled" if scheduled_at else "draft"
    with connect() as c:
        c.execute("INSERT INTO posts(content,scheduled_at,status,created_at) VALUES(?,?,?,?)",
                  (content, scheduled_at or None, status, datetime.utcnow().isoformat()))
    return RedirectResponse("/posts", status_code=303)

@app.post("/posts/{post_id}/delete")
def delete_post(post_id: int):
    with connect() as c:
        c.execute("DELETE FROM posts WHERE id=?", (post_id,))
    return RedirectResponse("/posts", status_code=303)

@app.get("/comments", response_class=HTMLResponse)
def comments():
    return render("""<section class="card"><h1>نظرات</h1><p class="notice">مدیریت واقعی نظرات بعد از اتصال رسمی و مجاز روبینو فعال می‌شود.</p></section>""")

@app.get("/settings", response_class=HTMLResponse)
def settings():
    with connect() as c:
        name = c.execute("SELECT value FROM settings WHERE key='page_name'").fetchone()["value"]
    return render(f"""<section class="card"><h1>تنظیمات</h1><form method="post" action="/settings" class="stack"><label>نام صفحه</label><input name="page_name" value="{name}" required><button class="btn">ذخیره</button></form><p class="notice">رمز روبینو، کد یک‌بارمصرف یا توکن‌ها را در مخزن عمومی GitHub قرار نده.</p></section>""")

@app.post("/settings")
def save_settings(page_name: str = Form(...)):
    with connect() as c:
        c.execute("INSERT OR REPLACE INTO settings(key,value) VALUES('page_name',?)", (page_name,))
    return RedirectResponse("/settings", status_code=303)

@app.get("/health")
def health():
    return {"status": "ok"}
