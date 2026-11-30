# Influvia web sitesi — DESIGN.md

Tek sayfalık tanıtım sitesi. Kurgu halo-lab.com'dan (yıldızlı lacivert giriş, ortada parlayan 3B nesne, renk geçişli bantlar, yatay kayan vaka kartları, ince çizgili listeler, koyu alt bilgide büyük logo yazısı), renk, yazı ve görseller Influvia uygulamasından (`moonnect-app/src/constants/theme.ts`, `assets/images`). Referans karşılaştırması UXKIN olmadan, yalnızca Halo Lab ve uygulamanın kendisi üzerinden yapıldı.

His: genç, enerjik, uzay temalı ama okunaklı. Koyu zemin ağırlıklı; açık bantlar okuma molası verir.

## Renk

| Token | Değer | Rol |
|---|---|---|
| `--bg` | `#0A0A1A` | Sayfa zemini, koyu bölümler |
| `--bg-2` | `#0E1338` | Girişten sonraki koyu bant, geçiş rengi |
| `--card-dark` | `#161A38` | Koyu zeminde kart, telefon çerçevesi `#1C2148` |
| `--line-dark` | `rgba(150,160,255,.14)` | Koyu zeminde ayraç ve kenar |
| `--text` | `#F4F6FF` | Koyu zeminde ana metin |
| `--text-dim` | `#9AA3D6` | Koyu zeminde ikincil metin (8:1) |
| `--text-faint` | `#7C86B8` | Koyu zeminde küçük etiket (5,5:1). `#59628F` yalnızca 24 px üstü dekor yazıda |
| `--light` | `#F4F5FB` | Açık bölümler |
| `--ink` | `#181A2E` | Açık zeminde ana metin |
| `--ink-dim` | `#5B5F7A` | Açık zeminde ikincil metin (5,7:1) |
| `--line-light` | `#DADCEA` | Açık zeminde ayraç, form kenarı |
| `--grad` | `#2BE07A → #20C9A0 → #12A8C8` | **Birincil:** ana düğme, ekran vitrini paneli. Üstündeki metin her zaman `--on-grad` |
| `--on-grad` | `#062018` | Gradyan üstünde metin (6:1 ve üstü) |
| `--teal` | `#2DE2E6` | Koyu zeminde link oku, ikon çizgisi, odak halkası |
| `--violet` | `#8B6CFF` / `#6A4DE8` | **Tek vurgu:** rozet, el yazısı not, markalar bölümü işareti |
| `--violet-tint` | `rgba(139,108,255,.2)` + metin `#C4B3FF` | Koyu zeminde etiket |
| `--green-ink` | `#387318` | Açık zeminde yeşil not (5,3:1) |
| `--teal-ink` | `#0B7A86` | Açık zeminde link (4,7:1) |

Gradyan yalnızca düğmede, vitrin panelinde ve bölüm geçişlerinde kullanılır; başlık yazısına gradyan uygulanmaz.

## Tipografi

- **Nunito** (500, 700, 800, 900): tüm başlıklar ve gövde. Uygulamanın yazı tipi.
- **Caveat** (700): el yazısı notlar, bölüm üst etiketleri, numaralar. Cümle değil kısa not; gövde metni olarak kullanılmaz.
- Dosyalar sitede barındırılır (`assets/fonts`, latin + latin-ext, `font-display: swap`).

| Ad | Boyut / satır | Ağırlık | Kullanım |
|---|---|---|---|
| display | 88 / 0.98, harf aralığı -3px (mobil 46) | 900 | Yalnızca h1 |
| h2 | 56 / 1.05, -1.5px (mobil 36) | 900 | Bölüm başlığı |
| h3 | 24 / 1.25 | 800 | Kart ve adım başlığı |
| lead | 19 / 1.6 | 600 | Giriş paragrafı, en fazla 62 karakter genişlik |
| body | 17 / 1.65 | 500–600 | Gövde |
| small | 14 / 1.5 | 700 | Etiket, form etiketi, alt bilgi |
| note | 30 / 1.1 Caveat | 700 | El yazısı not |
| stat | 64 / 1, -2px | 900 | Rakam kartları |

## Boşluk ve ölçü

- 8 tabanlı ölçek: 4, 8, 12, 16, 24, 32, 48, 64, 96, 120.
- Bölüm dikey boşluğu: masaüstü 112, mobil 72.
- İçerik genişliği: 1180 px, yan boşluk masaüstü 32, mobil 20.
- Kırılımlar: 900 px altı tek sütun; 600 px altı mobil yazı ölçeği.

## Biçim ve derinlik

- Köşe: 14 (form alanı), 22 (kart), 36 (büyük panel), 999 (düğme, rozet), telefon çerçevesi 40.
- Gölge iki tane: telefonlarda renkli uzun gölge `0 40px 90px rgba(32,201,160,.25)`, gezegende parıltı `drop-shadow(0 30px 80px rgba(45,226,230,.45))`. Kartlarda gölge yok.

## Bileşenler

- **Birincil düğme:** `--grad` zemin, `--on-grad` metin, 56 px yükseklik, 999 köşe, 900 ağırlık. Hover: 2 px yukarı + daha güçlü gölge. Odak: 3 px `--teal` halka, 3 px boşluk.
- **İkincil düğme:** saydam zemin, 1.5 px kenar (koyuda `rgba(255,255,255,.28)`, açıkta `--ink`), 800 ağırlık.
- **Menü düğmesi:** koyu hap içinde metin + gradyan dairede ok ikonu (Halo'nun "Contact us" düğmesinin karşılığı).
- **Link:** koyuda `--text` + `--teal` ok, açıkta `--teal-ink`.
- **Rozet:** `--violet-tint` zemin, `#C4B3FF` metin, 13 px 800.
- **Rakam kartı:** beyaz zemin, solda küçük açıklama, sağda büyük rakam.
- **Liste satırı:** 1 px ayraçlı satırlar (kart değil).
- **Adım kartı:** telefon ekranı + Caveat numara + h3 + metin; yatay kaydırma, kaydırma noktalı hizalama.
- **Form alanı:** `--light` zemin, `--line-light` kenar, 14 köşe, 52 px yükseklik; etiket alanın üstünde.
- **SSS:** `details` + `summary`, sağda dönen artı.

## Görseller ve ikonlar

- Uygulamanın 3B görselleri: Influvia gezegeni (giriş), cam gezegenler (yeşil, turkuaz, mor), roket, gezegen-ok, teleskop, klaket, saat, konuşma balonu. Emoji yok.
- Çizgi ikonlar: 1.6 çizgi kalınlığında, yuvarlak uçlu, `--teal`.
- Ürün görseli her zaman gerçek uygulama ekranıdır; telefon çerçevesi CSS ile (`#1C2148`, 8–9 px kenar, 40 köşe).
- Zeminler: yıldız deseni (CSS), nebula ve galaksi görselleri koyu örtüyle.
- Hareket: gezegen yavaş süzülür, marka şeridi kayar; `prefers-reduced-motion` açıkken hepsi durur.
