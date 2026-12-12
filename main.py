
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Rubino PRO")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="fa" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
        content="width=device-width, initial-scale=1">
        <title>Rubino PRO</title>
        <style>
            body {
                background: #101827;
                color: white;
                font-family: Tahoma;
                text-align: center;
                padding: 30px;
            }
            .card {
                background: #1c2b43;
                padding: 25px;
                border-radius: 18px;
                margin: 20px auto;
                max-width: 400px;
            }
            button {
                background: #7657ee;
                color: white;
                border: 0;
                padding: 14px;
                border-radius: 10px;
                width: 100%;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Rubino PRO</h1>
            <p>پنل مدیریت روبینو</p>
            <p>به پنل اختصاصی خودت خوش آمدی!</p>
            <button>مدیریت صفحه</button>
        </div>
    </body>
    </html>
    """

@app.get("/health")
def health():
    return {"status": "
    ok"}
