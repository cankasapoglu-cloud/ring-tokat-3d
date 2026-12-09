# Çalışma notları

## Tercihler
- Kullanıcıyla Türkçe konuş; kısa ve net cevap ver.
- Kullanıcı birden çok projeyi Claude oturumlarıyla yürütüyor (öğretmen platformu, redaksiyon, DuDeK Stüdyo videoları, bu oyun). Çoğu bilgisayar oturumu Windows'ta (CANHOCA, `D:\`).
- Satış/müşteri mesajı otomasyonu istenmiyor.

## Kurulu eklentiler
Bulut ortamı `cocuk-kanali-video` her yeni oturumda kurulum betiğiyle şunları kurar:
- `claude-code-setup@claude-plugins-official`: projeye uygun otomasyon önerileri
- `claude-mem@thedotmack`: oturumlar arası hafıza (`cmem-pro` bilinçli olarak kurulmadı: verileri cmem.ai'ye gönderiyor)
- `planning-with-files@planning-with-files`: uzun işlerde plan dosyaları (`/plan`)
- `unslop@heydamir`: arayüzün "yapay zeka yaptı" gibi durmamasını sağlar

## Modlar (`.claude/skills/`)
Bu depoyla açılan oturumlarda kendiliğinden yüklenir:
- `akilli-model`: her istek için en hesaplı modeli (Haiku/Sonnet/Opus) seçer, limit yüzdesini gösterir. `/akilli-model ac|kapat|durum`, istem başına `!haiku`, `!sonnet`, `!opus`.
- `panelim`: sohbetin yanında yapılacaklar ve cevaplanacak mesajlar paneli. `/panel`, `/yap <iş>`.
