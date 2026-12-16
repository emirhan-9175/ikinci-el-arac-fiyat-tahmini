# İkinci El Araç İlanları – Veri Sözlüğü

Amacımız, araç özellikleri ve satıcının Türkçe açıklamasından yararlanarak
ilan fiyatını tahmin etmektir. Bir satır, bir ilanın belirli bir tarihteki
gözlemini temsil eder. Aşağıdaki değerler örnektir.

| Sütun | Ne anlama geliyor? | Örnek |
|---|---|---|
| ilan_id | Aynı ilanı tekrar gördüğümüzde tanımamızı sağlayan kimlik | ORNEK-001 |
| gozlem_tarihi | İlan bilgilerinin kaydedildiği tarih | 2026-10-01 |
| marka | Aracın markası | Volkswagen |
| model | Aracın modeli | Passat |
| model_yili | Aracın model yılı | 2014 |
| km | Aracın kilometresi | 180000 |
| yakit | Yakıt türü | Dizel |
| vites | Şanzıman türü | Otomatik |
| aciklama | Satıcının kendi yazdığı Türkçe ilan metni | Şanzıman bakımı geçen ay yapıldı. |
| fiyat | Satıcının aracın tamamı için istediği ilan bedeli | 850000 |
| para_birimi | İlan fiyatının para birimi | TL |

## Tahminde nasıl kullanılacak?

- Tahmin etmek istediğimiz değer, ilanın ilk geçerli gözlemindeki TL fiyatıdır.
- İlk model marka, model, yıl ve kilometre gibi araç özelliklerini kullanır.
- İkinci model aynı özelliklere ek olarak satıcının açıklamasını kullanır.
- İki modelin hatasını aynı ilanlarda karşılaştırarak açıklamanın katkısını ölçeriz.
