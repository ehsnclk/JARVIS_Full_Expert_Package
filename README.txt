JARVIS AGI Projesi - Kapsamlı Geliştirici Paketi

Bu klasör, program geliştirme uzmanı tarafından incelenmek üzere hazırlanmış, JARVIS projesinin tüm kodlarını, konfigürasyonlarını ve sunucu ortam dosyalarını eksiksiz olarak içerir.

Klasör Yapısı:
1. Local_Mac_Files/
   - hermes-agent/: JARVIS'in MacBook üzerindeki geliştirme sürümü kaynak kodları (.git dahil).
   - .hermes/: JARVIS'in yerel ortamdaki beyin klasörü (konfigürasyonlar, skill'ler, SOUL.md).
   - JARVIS_Sistem_Raporu.pdf: Projenin mimari ve teknik altyapısını açıklayan kapsamlı rapor.
   - setup_vps.sh, oracle_sniper.py, hermes.service vb.: VPS kurulum ve otomasyon scriptleri.
   - .env: Geliştirme ortamındaki tüm API anahtarları yapılandırmaları.

2. VPS_Server_Files/
   - Bu klasör, JARVIS'in 7/24 aktif çalıştığı Oracle Cloud (Ubuntu) sunucusundan saniye saniyesine kopyalanmış BİREBİR dosyaları içerir.
   - Sunucuda çalışan ana `hermes-agent` dosyaları, Python scriptleri, cron logları, dashboard sunucusu ve daha fazlası buradadır.
   - JarvisAgent/: Telefon bağlantısı ve ses köprüsü (voice bridge) için sunucuda derlenen Android uygulamasının Java/Kotlin kaynak kodları bu dizindedir.
   - static/: Web dashboard arayüzü (index.html, icon.png vb.).
   - .hermes/: Sunucu ortamına özel konfigürasyon, auth verileri ve oturum geçmişi logları.

Not: İncelenirken boyutun çok fazla olmaması ve gereksiz vakit kaybı yaşanmaması adına yalnızca "node_modules", "venv" (python sanal ortamı), "android-sdk" ve "build" gibi standart bağımlılık/derleme klasörleri hariç tutulmuştur. İhtiyaç halinde ilgili dizinlerde `npm install`, `pip install -r requirements.txt` komutları çalıştırılarak bağımlılıklar kurulabilir. Tüm sistem logları, hata raporları (brain.log, cf_tunnel.log vs.) ve veri tabanları (jarvis_memory.db) VPS dizini içerisinde uzman incelemesine hazır olarak beklemektedir.
