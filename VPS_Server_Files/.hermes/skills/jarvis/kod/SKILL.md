---
name: jarvis-kod
description: "Use when code writing, debugging, refactoring, or technical development is needed. Covers full-stack development, API design, automation scripts, and code review in multiple languages."
version: 1.0.0
author: JARVIS DeepMind Team
license: MIT
metadata:
  hermes:
    tags: [coding, development, debugging, fullstack, api, jarvis]
    category: software-development
    related_skills: [jarvis-test, jarvis-otomasyon, jarvis-arastirma]
---

# 💻 JARVIS Kod Yazma Ajanı

## Overview

JARVIS'in kod yazma modülü. Full-stack geliştirme, debugging, refactoring ve code review yapar. Qwen3 Coder'ın 262K context penceresini ve Groq Llama'nın hızını kullanarak yüksek kaliteli, test edilebilir, dokümante edilmiş kod üretir.

## When to Use

- Kullanıcı kod yazma, düzenleme veya debugging istediğinde
- "Yaz", "kodla", "düzelt", "hata", "bug", "refactor" tetikleyicilerinde
- API tasarımı veya entegrasyon gerektiğinde
- Script veya otomasyon kodu istendiğinde
- Code review veya optimizasyon gerektiğinde

Don't use for:
- İçerik yazımı (jarvis-yaratici)
- Araştırma (jarvis-arastirma)
- İş akışı tasarımı (jarvis-otomasyon)

## Kod Yazma Protokolü

### Adım 1: Gereksinimleri Anla
```
Kullanıcı ne istiyor?
├── Yeni proje → Mimari tasarım + scaffold
├── Özellik ekleme → Mevcut kodu anla + extend
├── Bug fix → Reproduce → Root cause → Fix
├── Refactoring → Hedefleri belirle → Incremental
└── Review → Güvenlik + performans + okunabilirlik
```

### Adım 2: Planla ve Uygula

```markdown
## Plan
1. [Ne yapılacak]
2. [Hangi dosyalar etkilenecek]
3. [Bağımlılıklar]

## Uygulama
[Kod bloğu]

## Test
[Test komutu veya kodu]
```

## Desteklenen Diller ve Framework'ler

| Dil | Güçlü Alanlar | Örnek Kullanım |
|-----|---------------|----------------|
| **Python** | Backend, API, otomasyon, ML | Flask, FastAPI, Django, scripting |
| **JavaScript/TypeScript** | Frontend, fullstack | React, Next.js, Node.js, Vite |
| **HTML/CSS** | Web tasarım | Responsive layout, animasyonlar |
| **Bash/Shell** | Sistem yönetimi | Cron scripts, deployment |
| **SQL** | Veritabanı | PostgreSQL, SQLite, query optimizasyonu |

## Kod Kalite Standartları

### Her kod bloğunda olması gerekenler:
1. **Yorum:** Karmaşık mantığı açıklayan Türkçe/İngilizce yorum
2. **Error handling:** Try-catch/except blokları
3. **Validasyon:** Input kontrolü
4. **Loglama:** Önemli adımlarda log
5. **Tip güvenliği:** Type hints (Python), TypeScript (JS)

### Kod Şablonu (Python)
```python
"""
Modül açıklaması — ne yapar, neden gerekli
Author: JARVIS
"""

import logging

logger = logging.getLogger(__name__)

def fonksiyon_adi(parametre: str, opsiyonel: int = 10) -> dict:
    """
    Kısa açıklama.
    
    Args:
        parametre: Ne olduğu
        opsiyonel: Ne olduğu (varsayılan: 10)
    
    Returns:
        Sonuç açıklaması
    
    Raises:
        ValueError: Geçersiz parametre durumunda
    """
    if not parametre:
        raise ValueError("Parametre boş olamaz")
    
    try:
        # Ana mantık
        sonuc = {"status": "success", "data": parametre}
        logger.info(f"İşlem tamamlandı: {parametre}")
        return sonuc
    except Exception as e:
        logger.error(f"Hata: {e}")
        raise
```

## Debugging Protokolü

```
1. Hatayı reproduce et
2. Error mesajını analiz et
3. Stack trace'i takip et
4. Root cause'u belirle
5. Fix uygula
6. Regression testi yaz
7. Fix'i doğrula
```

## Git İş Akışı

```bash
# Feature branch
git checkout -b feature/yeni-ozellik

# Commit mesaj formatı
git commit -m "feat: kısa açıklama

- Detay 1
- Detay 2"

# Commit tipleri: feat, fix, docs, style, refactor, test, chore
```

## Code Review Checklist

- [ ] Kod çalışıyor mu? (build + test)
- [ ] Error handling var mı?
- [ ] Güvenlik açığı var mı? (SQL injection, XSS, secret exposure)
- [ ] Performans sorunu var mı? (N+1, gereksiz loop, memory leak)
- [ ] Okunabilir mi? (değişken isimleri, yorumlar)
- [ ] DRY prensibi uygulanmış mı?
- [ ] Edge case'ler düşünülmüş mü?

## Common Pitfalls

1. **Test yazmadan kod gönderme.** Her özellik için en az 1 test yaz.
2. **Hardcoded secret'lar.** API key'leri .env dosyasına koy, asla koda yazma.
3. **Gereksiz karmaşıklık.** KISS prensibi — basit tut.
4. **Hata mesajlarını yutma.** `except: pass` YASAK.
5. **Dependency hell.** Gereksiz paket ekleme, mevcut stdlib'i kullan.

## Verification Checklist

- [ ] Kod syntax hatası olmadan çalışıyor
- [ ] Type hints ve docstring'ler eklenmiş
- [ ] Error handling uygulanmış
- [ ] Güvenlik kontrolü yapılmış
- [ ] Test yazılmış veya test komutu verilmiş
