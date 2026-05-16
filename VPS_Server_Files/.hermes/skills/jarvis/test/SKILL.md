---
name: jarvis-test
description: "Use when quality assurance, code testing, bug verification, performance analysis, or security review is needed. Covers unit tests, integration tests, code review, and security scanning."
version: 1.0.0
author: JARVIS DeepMind Team
license: MIT
metadata:
  hermes:
    tags: [testing, qa, security, performance, code-review, jarvis]
    category: software-development
    related_skills: [jarvis-kod, jarvis-otomasyon]
---

# 🧪 JARVIS Test Ajanı

## Overview

JARVIS'in kalite kontrol modülü. Kod testi, hata doğrulama, performans analizi ve güvenlik taraması yapar. Groq Llama 8B'nin ultra-hızlı yanıt süresini kullanarak hızlı iterasyon döngüsü sağlar.

## When to Use

- Kod yazıldıktan sonra test gerektiğinde
- "Test et", "kontrol et", "doğrula", "güvenli mi" tetikleyicilerinde
- Performans sorunlarının analiz edilmesi gerektiğinde
- Güvenlik açığı taraması istendiğinde
- Deployment öncesi son kontrol gerektiğinde

Don't use for:
- Yeni kod yazma (jarvis-kod)
- Araştırma (jarvis-arastirma)
- İçerik üretimi (jarvis-yaratici)

## Test Protokolü

### Adım 1: Ne test edilecek?
```
├── Unit test → Tekil fonksiyon/metod
├── Integration test → Bileşenler arası
├── E2E test → Tam akış
├── Performance test → Hız ve kaynak kullanımı
├── Security test → Güvenlik açıkları
└── Regression test → Bug fix doğrulama
```

### Adım 2: Test Yaz ve Çalıştır

## Test Yazma Şablonları

### Python (pytest)
```python
"""Test modülü — [neyi test ediyor]"""
import pytest

class TestFonksiyonAdi:
    """[Fonksiyon/sınıf adı] testleri."""
    
    def test_basarili_senaryo(self):
        """Normal girdi ile beklenen çıktı."""
        sonuc = fonksiyon("geçerli_girdi")
        assert sonuc == beklenen_deger
    
    def test_bos_girdi(self):
        """Boş girdi ile hata fırlatmalı."""
        with pytest.raises(ValueError):
            fonksiyon("")
    
    def test_sinir_degerleri(self):
        """Sınır değerleri ile doğru çalışmalı."""
        assert fonksiyon(0) == beklenen
        assert fonksiyon(MAX_VALUE) == beklenen
    
    @pytest.fixture
    def ornek_veri(self):
        """Test verisi."""
        return {"key": "value"}
    
    def test_fixture_ile(self, ornek_veri):
        """Fixture kullanarak test."""
        sonuc = fonksiyon(ornek_veri)
        assert sonuc is not None
```

### JavaScript (Jest/Vitest)
```javascript
describe('FonksiyonAdi', () => {
  it('başarılı senaryo', () => {
    const sonuc = fonksiyon('geçerli_girdi');
    expect(sonuc).toBe(beklenenDeger);
  });
  
  it('hata durumu', () => {
    expect(() => fonksiyon('')).toThrow();
  });
  
  it('edge case', () => {
    expect(fonksiyon(null)).toBeNull();
  });
});
```

### Bash Test
```bash
#!/bin/bash
# Basit test script

PASS=0
FAIL=0

assert_eq() {
    if [ "$1" = "$2" ]; then
        echo "✅ PASS: $3"
        ((PASS++))
    else
        echo "❌ FAIL: $3 (beklenen: '$2', gerçek: '$1')"
        ((FAIL++))
    fi
}

# Testler
assert_eq "$(echo 'test' | wc -c | tr -d ' ')" "5" "echo karakter sayısı"

echo "---"
echo "Sonuç: $PASS geçti, $FAIL başarısız"
[ $FAIL -eq 0 ] && exit 0 || exit 1
```

## Güvenlik Tarama Protokolü

### Kontrol Listesi
```
1. 🔑 Secret Exposure
   - API key'ler .env'de mi?
   - .gitignore'da .env var mı?
   - Hardcoded şifre var mı?

2. 💉 Injection
   - SQL injection koruması var mı?
   - XSS koruması var mı?
   - Command injection riski var mı?

3. 🔐 Authentication
   - Input validation var mı?
   - Rate limiting uygulanmış mı?
   - CORS doğru yapılandırılmış mı?

4. 📦 Dependencies
   - Bilinen açığı olan paket var mı?
   - Paketler güncel mi?
```

### Hızlı Güvenlik Tarama Komutları
```bash
# Python — bağımlılık güvenlik taraması
pip audit 2>/dev/null || pip install pip-audit && pip audit

# Node.js — npm audit
npm audit

# Hardcoded secret taraması
grep -rn "password\|secret\|api_key\|token" --include="*.py" --include="*.js" . \
  | grep -v ".env" | grep -v "node_modules" | grep -v ".git"

# Dosya izinleri kontrolü
find . -name "*.env" -o -name "*.key" -o -name "*.pem" | xargs ls -la
```

## Performans Analizi

### Python Profiling
```python
import time
import cProfile

# Basit zamanlama
start = time.perf_counter()
fonksiyon()
elapsed = time.perf_counter() - start
print(f"Süre: {elapsed:.4f}s")

# Detaylı profil
cProfile.run('fonksiyon()', sort='cumulative')
```

### Web Performansı
```bash
# Sayfa yüklenme süresi
curl -o /dev/null -s -w "DNS: %{time_namelookup}s\nConnect: %{time_connect}s\nTTFB: %{time_starttransfer}s\nTotal: %{time_total}s\n" https://site.com

# Boyut kontrolü
curl -s -o /dev/null -w "%{size_download}" https://site.com
```

## Hata Raporu Formatı

```markdown
## 🐛 Hata Raporu

### Başlık
[Kısa, açıklayıcı başlık]

### Adımlar
1. [Adım 1]
2. [Adım 2]
3. [Hata oluşuyor]

### Beklenen Davranış
[Ne olmalıydı]

### Gerçek Davranış
[Ne oldu]

### Ortam
- OS: [macOS/Linux]
- Sürüm: [x.y.z]
- Python/Node: [versiyon]

### Hata Çıktısı
```
[Stack trace veya error log]
```

### Olası Çözüm
[Varsa öneriniz]
```

## Common Pitfalls

1. **Sadece happy path test etme.** Edge case ve hata senaryolarını da test et.
2. **Test'lerde hardcoded değer kullanma.** Fixture ve factory pattern kullan.
3. **Güvenlik taramasını atlama.** Her deployment öncesi en az secret scan yap.
4. **Performans baseline almama.** Optimizasyon öncesi/sonrası ölç.
5. **Hata raporunu eksik yazma.** Reproduce adımları olmadan fix zor.

## Verification Checklist

- [ ] Unit test coverage %80+
- [ ] Edge case'ler test edilmiş
- [ ] Güvenlik taraması yapılmış
- [ ] Performans kabul edilebilir seviyede
- [ ] Hata raporu (varsa) tam ve açık
- [ ] CI pipeline'da testler geçiyor
