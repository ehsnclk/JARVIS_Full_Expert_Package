# Tasarım İlham Panosu - Emre'nin Çanta Markası

## Renk Paleti Önerileri

### Ana Palette - Lüks Minimalist
```
Siyah (#000000) - Çerçeve ve metinler için
Beyaz (#FFFFFF) - Arka plan ve temizlik için  
Altın (#D4AF37) - Aksan ve premium detaylar için
Açık Gri (#F8F8F8) - Subtle arka planlar için
```

### Türk Dokunuşu Palette
```
Terracotta (#E07A5F) - Anadolu toprağı referansı
Olive Green (#6A994E) - Ege zeytini referansı
Warm Beige (#F2E9E4) - Doğal deri tonu
Deep Brown (#3C251E) - Premium deri tonu
```

---

## Tipografi Hiyerarşisi

### Başlık Fontları
**Ana Başlık (H1)**: Playfair Display / Cormorant Garamond
- Serif karakter, lüks hissiyat
- 48-56px masaüstü, 32-36px mobil
- Letter-spacing: -0.02em

### Alt Başlıklar (H2-H4)  
**İkincil Başlık**: Montserrat / Open Sans
- Modern sans-serif, okunabilirlik
- 24-32px masaüstü, 20-24px mobil
- Font-weight: 600

### Gövde Metni
**Paragraf**: Inter / Lato
- Clean sans-serif, web optimized
- 16px masaüstü, 14px mobil
- Line-height: 1.6

---

## Layout Prensipleri

### Grid Sistemi
- **Masaüstü**: 12 column grid, 1200px container
- **Tablet**: 8 column grid, fluid width
- **Mobil**: 4 column grid, full width
- **Gutter**: 24px masaüstü, 16px mobil

### Whitespace Kullanımı
- **Section arası**: 80-120px
- **Element arası**: 40-60px  
- **Micro spacing**: 8px, 16px, 24px sistem

### Breakpoint'ler
```css
Mobile: 320px - 768px
Tablet: 769px - 1024px
Desktop: 1025px+
Large Desktop: 1440px+
```

---

## Ürün Gösterim Trendleri

### Fotoğraf Stilleri
1. **Minimal Product Shot**: Beyaz/açık gri arka plan
2. **Lifestyle Context**: Doğal kullanım ortamları
3. **Detail Focus**: Malzeme ve işçilik close-up'ları
4. **Flat Lay**: Accessories ile kombine sunumlar

### Görsel Oranları
- **Ana Ürün**: 1:1 (Instagram square)
- **Lifestyle**: 3:2 veya 16:9
- **Detail shots**: 4:3
- **Banner/Hero**: 21:9 ultrawide

---

## Navigasyon Yapısı

### Ana Menü
```
ANASAYFA
├── ÇANTALAR
│   ├── El Çantaları
│   ├── Omuz Çantaları  
│   ├── Sırt Çantaları
│   └── Clutch
├── KOLEKSIYONLAR
│   ├── Yeni Sezon
│   ├── İmza Serisi
│   └── Limited Edition
├── HIKAYEMIZ
└── İLETİŞİM
```

### Footer Yapısı
```
MÜŞTERİ HİZMETLERİ     HAKKIMIZDA        SOSYAL MEDYA
├── İletişim            ├── Markamız       ├── Instagram
├── Kargo Bilgisi       ├── Sürdürülebilirlik  ├── Facebook  
├── İade/Değişim        └── Basın Kiti     └── Pinterest
└── SSS
```

---

## Anasayfa Bileşenleri

### 1. Hero Section
- **Tam ekran görsel** (viewport height)
- **Ana slogan**: "İzmir'den Dünyaya Zarafet"
- **CTA button**: "Koleksiyonu Keşfet"
- **Subtle animasyon**: Parallax veya fade-in

### 2. Featured Products
- **3-4 ürün showcase**
- **"Hover effects"** ile etkileşim
- **Quick view** modal özelliği
- **Sepete ekle** direkt buton

### 3. Brand Story Section
- **Split layout**: Görsel + metin
- **Founder hikayesi** özeti
- **İzmir/Türkiye** vurgusu
- **"Daha fazla"** link

### 4. Instagram Feed
- **Son paylaşımlar** grid
- **Hashtag**: #EmreBags veya marka hashtag
- **User generated content** teşviki

---

## E-ticaret Özellikleri

### Ürün Sayfası Elementleri
1. **Ürün galerisi** (sol taraf)
   - Ana görsel + thumbnail'lar
   - Zoom özelliği
   - 360° döndürme (opsiyonel)

2. **Ürün bilgileri** (sağ taraf)
   - Ürün adı ve fiyat
   - Renk/boyut seçimi
   - Stok durumu
   - Sepete ekle butonu
   - Favorilere ekle
   - Sosyal paylaşım

3. **Detay sekmeler** (alt kısım)
   - Ürün açıklaması
   - Malzeme bilgisi
   - Bakım talimatları
   - Kargo bilgisi

### Sepet ve Checkout
- **Mini cart** dropdown
- **Progress indicator** checkout süreci
- **Guest checkout** seçeneği
- **Güvenlik badges** görsel güven

---

## Mobil Optimizasyonlar

### Mobil-First Yaklaşım
- **Touch-friendly** buton boyutları (44px min)
- **Thumb navigation** erişim kolaylığı
- **Swipe gestures** galeri navigasyonu
- **Sticky header** hızlı navigasyon için

### Mobil UX Özelleştirmeleri
- **Hamburger menü** slide-out panel
- **Bottom navigation** önemli linkler için
- **Infinite scroll** ürün listelerinde
- **Pull-to-refresh** yenileme

---

## Performance Optimizasyonları

### Görsel Optimizasyonları
- **WebP format** modern browser'lar için
- **Lazy loading** viewport dışı görseller
- **Progressive JPEG** hızlı loading
- **Responsive images** device-specific sizes

### Kod Optimizasyonları
- **Minified CSS/JS** file boyutları
- **CDN kullanımı** static asset'ler için
- **Browser caching** repeat visitor'lar için
- **Critical CSS** above-fold içerik için

---

## Mikro-Etkileşimler

### Hover Efektleri
- **Ürün kartları**: Scale ve shadow artışı
- **Butonlar**: Renk geçişi ve shadow
- **Linkler**: Underline animasyonu

### Loading Animasyonları
- **Sayfa geçişleri**: Fade transition
- **Ürün yükleme**: Skeleton screens
- **Form submit**: Loading spinner

### Feedback Elementleri
- **Sepete ekleme**: Success toast message
- **Form validation**: Real-time feedback
- **Search**: Auto-complete suggestions

Bu tasarım rehberi, modern web tasarım trendlerini lüks çanta sektörünün gereksinimler ile birleştirerek, Emre'nin markası için çağdaş ve işlevsel bir e-ticaret deneyimi oluşturmayı hedefler.