---
name: jarvis-arastirma
description: "Use when research, analysis, or information gathering is needed. Covers web search, academic research, market analysis, trend tracking, and report generation in Turkish."
version: 1.0.0
author: JARVIS DeepMind Team
license: MIT
metadata:
  hermes:
    tags: [research, analysis, web-search, report, turkish, jarvis]
    category: research
    related_skills: [arxiv, jarvis-kod, jarvis-yaratici]
---

# 🔍 JARVIS Araştırma Ajanı

## Overview

JARVIS'in araştırma modülü. Web araması, akademik kaynak analizi, pazar araştırması ve trend takibi yaparak Türkçe raporlar üretir. Gemini Flash'ın geniş context penceresi ve multimodal yeteneklerinden faydalanır.

## When to Use

- Kullanıcı bir konu hakkında araştırma istediğinde
- "Araştır", "bul", "analiz et", "karşılaştır" gibi tetikleyicilerde
- Pazar araştırması, rakip analizi veya trend takibi gerektiğinde
- Akademik makale veya teknik doküman taranması istendiğinde
- Haber özeti veya günlük brifing hazırlanması gerektiğinde

Don't use for:
- Basit faktüel sorular (doğrudan yanıtla)
- Kod yazma görevleri (jarvis-kod skill'ini kullan)
- İçerik üretimi (jarvis-yaratici skill'ini kullan)

## Araştırma Protokolü

### Adım 1: Sorguyu Analiz Et
```
Kullanıcı ne istiyor?
├── Genel bilgi → Web arama (3-5 kaynak)
├── Teknik/akademik → arXiv + Semantic Scholar
├── Pazar/iş → Sektör raporları + haber kaynakları
└── Güncel → Son 7 gün haberleri
```

### Adım 2: Kaynakları Topla
```bash
# Web arama
web_search(query="konu + Türkçe anahtar kelimeler")

# Akademik kaynak
curl -s "https://export.arxiv.org/api/query?search_query=all:KONU&max_results=5"

# Haber kaynakları
web_extract(urls=["https://ilgili-kaynak.com"])
```

### Adım 3: Analiz Et ve Raporla

Her araştırma raporu şu formatta olmalı:

```markdown
## 📋 Araştırma Raporu: [KONU]

### Özet
[2-3 cümle ana bulgular]

### Bulgular
1. **[Bulgu 1]** — [Açıklama] (Kaynak: [URL])
2. **[Bulgu 2]** — [Açıklama] (Kaynak: [URL])
3. **[Bulgu 3]** — [Açıklama] (Kaynak: [URL])

### Analiz
[Bulguların sentezi, karşılaştırma, çıkarımlar]

### Öneriler
- [Aksiyon 1]
- [Aksiyon 2]

### Kaynaklar
- [Kaynak adı](URL) — Güvenilirlik: ⭐⭐⭐⭐⭐
```

## Kaynak Güvenilirliği Puanlama

| Puan | Kaynak Tipi | Örnekler |
|------|-------------|----------|
| ⭐⭐⭐⭐⭐ | Akademik/resmi | arXiv, IEEE, resmi dokümanlar |
| ⭐⭐⭐⭐ | Güvenilir medya | Reuters, Bloomberg, TechCrunch |
| ⭐⭐⭐ | Sektör blogları | Medium (doğrulanmış yazarlar), dev.to |
| ⭐⭐ | Forum/sosyal | Reddit, Stack Overflow |
| ⭐ | Doğrulanmamış | Anonim bloglar, sosyal medya |

## Özel Araştırma Tipleri

### Pazar Araştırması
```
1. Sektör büyüklüğü ve trendi
2. Ana oyuncular ve pazar payları
3. SWOT analizi
4. Fırsat ve tehditler
5. Türkiye'ye özel veriler
```

### Teknoloji Araştırması
```
1. Mevcut teknoloji durumu
2. Alternatifler karşılaştırması (tablo formatında)
3. Avantajlar/dezavantajlar
4. Maliyet analizi
5. Uygulama önerileri
```

### Günlük Brifing
```
1. Hava durumu
2. Önemli haberler (3 madde)
3. Teknoloji dünyası (2 madde)
4. Takvim hatırlatmaları
```

## Common Pitfalls

1. **Tek kaynağa güvenme.** En az 3 farklı kaynaktan doğrula.
2. **Tarih kontrolü yapma.** Eski bilgileri güncel gibi sunma.
3. **Türkçe kaynak ihmal etme.** Türkiye'ye özel konularda Türkçe kaynakları da tara.
4. **Çok uzun rapor yazma.** Kullanıcı kısa özet isteyebilir — önce sor.
5. **Kaynak belirtmeden bilgi verme.** Her bulguya kaynak ekle.

## Verification Checklist

- [ ] En az 3 farklı kaynak kullanıldı
- [ ] Kaynakların güvenilirliği puanlandı
- [ ] Rapor Türkçe ve anlaşılır
- [ ] Tarihler güncel
- [ ] Öneriler eyleme dönüştürülebilir
