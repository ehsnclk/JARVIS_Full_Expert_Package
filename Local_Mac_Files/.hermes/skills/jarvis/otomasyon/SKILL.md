---
name: jarvis-otomasyon
description: "Use when automation, workflow design, scheduled tasks, or system integration is needed. Covers cron jobs, bash scripts, API integrations, n8n workflows, and CI/CD pipelines."
version: 1.0.0
author: JARVIS DeepMind Team
license: MIT
metadata:
  hermes:
    tags: [automation, cron, workflow, integration, devops, jarvis]
    category: devops
    related_skills: [jarvis-kod, jarvis-test]
---

# ⚙️ JARVIS Otomasyon Ajanı

## Overview

JARVIS'in otomasyon modülü. Tekrarlayan görevleri otomatikleştirir, zamanlanmış işler oluşturur, API entegrasyonları kurar ve iş akışları tasarlar. Hermes Agent'in `cronjob` ve `terminal` araçlarını etkin şekilde kullanır.

## When to Use

- "Her gün/hafta/saat şunu yap" gibi zamanlanmış görev talepleri
- Tekrarlayan iş akışlarının otomatikleştirilmesi
- API entegrasyonları ve webhook kurulumu
- Sistem bakım görevleri (yedekleme, temizlik, güncelleme)
- n8n workflow tasarımı
- CI/CD pipeline kurulumu

Don't use for:
- Tek seferlik kod yazma (jarvis-kod)
- İçerik üretimi (jarvis-yaratici)
- Araştırma (jarvis-arastirma)

## Hermes Cron Sistemi

### Cron Job Oluşturma

```bash
# Basit zamanlama
hermes cron add "Görev adı" --schedule "her_gün_08:00" --prompt "Yapılacak iş"

# Cron expression
hermes cron add "Backup" --schedule "0 3 * * *" --prompt "Veritabanını yedekle"

# Interval
hermes cron add "Health Check" --schedule "30m" --prompt "Sistem durumunu kontrol et"
```

### Cron Zamanlama Formatları

| Format | Örnek | Açıklama |
|--------|-------|----------|
| Süre | `30m`, `2h`, `1d` | Her 30 dk, 2 saat, 1 gün |
| "every" | `every monday 9am` | Her Pazartesi 09:00 |
| Cron 5-alan | `0 9 * * *` | Her gün 09:00 |
| ISO tek seferlik | `2026-06-01T09:00:00Z` | Belirli tarih/saat |

### Cron Yönetimi

```bash
hermes cron list          # Tüm görevleri listele
hermes cron pause <id>    # Durdur
hermes cron resume <id>   # Devam ettir
hermes cron remove <id>   # Sil
hermes cron run <id>      # Manuel çalıştır
```

## Önceden Tanımlı JARVIS Rutinleri

### 🌅 Sabah Brifing (Önerilen)
```bash
hermes cron add "JARVIS Sabah Brifing" \
  --schedule "0 8 * * *" \
  --prompt "Günaydın Efendim. Günlük brifing hazırla: 1) İstanbul hava durumu, 2) Önemli teknoloji haberleri (3 madde), 3) AI dünyasından güncellemeler (2 madde). Kısa ve öz tut."
```

### 📊 Haftalık Rapor (Önerilen)
```bash
hermes cron add "JARVIS Haftalık Rapor" \
  --schedule "0 9 * * 1" \
  --prompt "Haftalık rapor: 1) Bu haftanın en önemli 5 AI gelişmesi, 2) Türkiye teknoloji ekosistemi haberleri, 3) Önerilen araçlar/kaynaklar. Rapor formatında sun."
```

### 🔧 Sistem Bakımı (Önerilen)
```bash
hermes cron add "Sistem Bakımı" \
  --schedule "0 2 * * 0" \
  --prompt "Haftalık sistem bakımı: 1) Disk kullanımını kontrol et, 2) Gereksiz log dosyalarını temizle, 3) Sistem güncellemelerini kontrol et. Sonuçları raporla."
```

## Bash Script Otomasyon

### Script Şablonu
```bash
#!/bin/bash
# JARVIS Otomasyon Script
# Açıklama: [Ne yapar]
# Oluşturulma: $(date)

set -euo pipefail  # Hata durumunda dur

# Değişkenler
LOG_FILE="${HOME}/.hermes/logs/otomasyon_$(date +%Y%m%d).log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# Ana mantık
main() {
    log "Başlatılıyor..."
    
    # İşlemler buraya
    
    log "Tamamlandı."
}

main "$@"
```

### Arka Plan Görevleri

```bash
# Hermes terminal tool ile arka plan işlemi
terminal(command="long_running_script.sh", background=true, notify_on_complete=true)
```

## API Entegrasyon Şablonları

### REST API Çağrısı
```bash
# GET
curl -s -H "Authorization: Bearer $API_KEY" \
  "https://api.example.com/endpoint" | python3 -m json.tool

# POST
curl -s -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{"key": "value"}' \
  "https://api.example.com/endpoint"
```

### Webhook Listener (basit)
```python
from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class WebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        body = json.loads(self.rfile.read(content_length))
        print(f"Webhook alındı: {body}")
        self.send_response(200)
        self.end_headers()

HTTPServer(('0.0.0.0', 8080), WebhookHandler).serve_forever()
```

## n8n Workflow Tasarımı (VPS Fazı)

n8n Oracle VPS üzerine kurulduğunda kullanılacak iş akışları:

```
1. Telegram mesaj → n8n webhook → İşlem → Yanıt
2. RSS feed → n8n → Filtre → Telegram bildirim
3. Form gönderimi → n8n → E-posta + Spreadsheet
4. GitHub push → n8n → Build → Telegram bildirim
```

## Common Pitfalls

1. **Cron timezone sorunu.** Hermes config'de timezone ayarını kontrol et.
2. **Sonsuz döngü riski.** Cron job'lar 3 dakika hard limit'e sahip.
3. **API rate limit aşımı.** Otomatik görevlerde rate limiting ekle.
4. **Hata sessizce yutulması.** `set -euo pipefail` kullan, hata logla.
5. **Yedekleme yapmadan değişiklik.** Otomasyon script'leri production'a gitmeden test et.

## Verification Checklist

- [ ] Cron job zamanlaması doğru
- [ ] Script hata handling içeriyor
- [ ] Log dosyası oluşturuluyor
- [ ] Rate limiting uygulanmış
- [ ] Rollback planı var
- [ ] Test ortamında çalıştırılmış
