# HYDROCHIP — Türkçe araştırma özeti

Hydrochip, YTÜ CORE bünyesinde amaç güdümlü, deneyimlerinden öğrenen ve donanımsal hesaplama organizasyonunu yeniden yapılandırabilen bir işlemci mimarisi araştırmasıdır. Üretim günü mimarinin sonu değil, gelişim başlangıcı olmalıdır.

- Çok katmanlı fiziksel doku: ince mantık, durum ve yönlendirme, bileşik işlevler ve dinamik hesaplama bölgeleri.
- Hedef ve kısıt verilir; yöntem keşfedilir.
- RISC-V başlangıç/uyumluluk altyapısı olarak değerlendirilir, iç öğrenilmiş işlem dili standarda bağımlı olmak zorunda değildir.
- Mimari genomlar: keşfedilen yöntem, devre, bağlam ve doğrulama kanıtı.
- Deneyim zinciri: gözlem, hipotez, güvenli deneme, karşılaştırma, doğrulama ve kalıcı öğrenme.
- Doğruluk, fiziksel güvenlik ve kurtarma değişmez asgari sınırlar.
- Hydronom veya HydroCard entegrasyonu uzun vadeli araştırma hedefidir; mevcut ürün entegrasyonu değildir.

**İlk çalışma:** Python ile yalnızca doğruluk tablosundan NAND ağı arayan, tüm girişlerde doğrulayan ve keşfedilen XOR'u sonraki XNOR görevinde kullanan P0 modeli. Bu, donanımsal prototip, tam işlemci veya silikon verimlilik kanıtı değildir.

İlerleme: [yol haritası](ROADMAP.md), [matematiksel model](FORMAL_MODEL.md), [mimari](ARCHITECTURE.md), [deney](../experiments/P0.md).
