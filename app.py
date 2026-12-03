from flask import Flask, render_template_string, request, session, redirect
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret")

PASSWORD = os.environ.get("APP_PASSWORD", "123456")

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MIHOUUU 25</title>
<style>
body {
    background: #0b1120;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 30px;
}
.card {
    background: #172033;
    padding: 25px;
    border-radius: 15px;
    max-width: 450px;
    margin: 30px auto;
}
input, button {
    padding: 12px;
    margin: 10px;
    border-radius: 8px;
    border: none;
}
button {
    background: #00c896;
    color: white;
    cursor: pointer;
}
</style>
</head>
<body>
<h1>MIHOUUU 25</h1>
<div class="card">
<h2>لوحة تحليل السوق</h2>
<p>مرحبًا بك في بوت التحليل التعليمي</p>
<p>تحليل الشموع اليابانية والمؤشرات</p>
<p>المدة الزمنية: دقيقة واحدة</p>
<p>لا يتم تنفيذ أي صفقات حقيقية</p>
</div>
</body>
</html>
"""

LOGIN = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<title>تسجيل الدخول - MIHOUUU 25</title>
<style>
body {
    background: #0b1120;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 50px;
}
input, button {
    padding: 12px;
    margin: 10px;
    border-radius: 8px;
    border: none;
}
button {
    background: #00c896;
    color: white;
}
</style>
</head>
<body>
<h1>MIHOUUU 25</h1>
<h2>تسجيل الدخول</h2>
<form method="POST">
<input type="password" name="password" placeholder="أدخل كلمة المرور">
<br>
<button type="submit">دخول</button>
</form>
<p>{{ error }}</p>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if not session.get("logged_in"):
        error = ""
        if request.method == "POST":
            if request.form.get("password") == PASSWORD:
                session["logged_in"] = True
                return redirect("/")
            error = "كلمة المرور غير صحيحة"
        return render_template_string(LOGIN, error=error)

    return render_template_string(HTML)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
