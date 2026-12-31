# 🚀 دليل النشر على Render/Railway — NeuroVet AI

## الخيار 1: Render (الأسهل والمجاني)

### الخطوات:

1. **اذهب إلى**: https://render.com
2. **سجل دخول** بحساب GitHub
3. **اضغط** "New +" → "Web Service"
4. **اختر** مستودع `neurovet-ai`
5. **اختر الإعدادات**:
   - Name: `neurovet-ai`
   - Runtime: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn api.main:app --host 0.0.0.0 --port $PORT`
   - Plan: `Free`
6. **اضغط** "Create Web Service"
7. **انتظر** 2-3 دقائق للنشر
8. **احصل على الرابط**: `https://neurovet-ai-xxxx.onrender.com`

---

## الخيار 2: Railway (أسرع)

### الخطوات:

1. **اذهب إلى**: https://railway.app
2. **سجل دخول** بحساب GitHub
3. **اضغط** "New Project" → "Deploy from GitHub repo"
4. **اختر** `neurovet-ai`
5. **اضغط** "Deploy"
6. **انتظر** 1-2 دقيقة
7. **احصل على الرابط**: `https://neurovet-ai.up.railway.app`

---

## الخيار 3: Fly.io (الأسرع أداءً)

### الخطوات:

```bash
# تثبيت flyctl
curl -L https://fly.io/install.sh | sh

# تسجيل الدخول
flyctl auth login

# النشر
cd neurovet-ai
flyctl launch
flyctl deploy
```

---

## ✅ بعد النشر:

### اختبار API:
```bash
# Health check
curl https://your-app.onrender.com/health

# Swagger docs
open https://your-app.onrender.com/docs

# Analyze X-ray
curl -X POST "https://your-app.onrender.com/api/v1/analyze/xray" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@xray.jpg"
```

---

## 📊 مقارنة المنصات:

| المنصة | السعر | السرعة | سهولة | ملاحظات |
|--------|-------|--------|-------|---------|
| **Render** | مجاني | متوسطة | ⭐⭐⭐⭐⭐ | الأفضل للمبتدئين |
| **Railway** | مجاني ($5 credit) | سريعة | ⭐⭐⭐⭐ | سريع جداً |
| **Fly.io** | مجاني (حصص) | سريعة جداً | ⭐⭐⭐ | يحتاج CLI |
| **Vercel** | مجاني | سريعة | ⭐⭐⭐⭐ | للـ frontend فقط |
| **PythonAnywhere** | مجاني | بطيئة | ⭐⭐⭐ | للـ Python فقط |

---

## 🎯 توصيتي:

**استخدم Render** — الأسهل والمجاني تماماً.

---

## 🔧 ملفات جاهزة:

| الملف | الاستخدام |
|-------|-----------|
| `render.yaml` | Render auto-deploy |
| `Procfile` | Heroku/Railway |
| `Dockerfile` | Docker deployment |
| `railway.json` | Railway config |

---

## ⚠️ ملاحظات مهمة:

1. **النموذج AI**: يحتاج ملف `.tflite` — يمكن رفعه كـ release asset
2. **CORS**: مفعّل — يمكن الاتصال من أي frontend
3. **Logs**: راقبها في Render Dashboard → Logs

---

## 📱 رابط Product Hunt:

بعد النشر، أضف الرابط في:
- GitHub README
- Product Hunt submission
- Social media

---

**جاهز للنشر؟ اختر المنصة وابدأ! 🚀**
