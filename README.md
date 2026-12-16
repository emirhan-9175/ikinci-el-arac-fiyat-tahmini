# İkinci El Araç İlanlarında Açıklama Destekli Fiyat Tahmini
İkinci el araç ilanlarındaki serbest metin açıklamalarını (boya, tramer, ekstra donanım, gizli hasar, bakım geçmişi) LLM ile çekip "gizli değer / yıpranma katsayısı" çıkarmak.

## Eğitim veri seti

Passat fiyat modeli, Turkey Used Cars Marketplace Dataset (December 2025)
veri setinden filtrelenen Volkswagen Passat ilanlarıyla eğitilmiştir.

Kaynak: https://github.com/crumses/turkey-used-cars-marketplace-december-2025

Eğitimi tekrar çalıştırmak için kaynaktan `turkey_used_cars.csv` dosyasını
indirip `data/` klasörüne koyun. Ardından `01_veri_inceleme.ipynb`
defterindeki fiyat modeli hücrelerini çalıştırın.

`data/ornek_ilanlar.csv`, uygulamada ilan numarasıyla araç getirme ve
kaporta şemasını deneme için kullanılan örnek kayıtları içerir.
