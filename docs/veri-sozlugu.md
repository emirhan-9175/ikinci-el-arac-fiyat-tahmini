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

- ## Kaporta ve bakım bilgileri

Parça durumları şu değerlerden birini alır:
orijinal, lokal_boyali, boyali, degismis, bilinmiyor.

Bilgisi bulunmayan parçalar bilinmiyor olarak kaydedilir.
Boş şema, tek başına tüm parçaların orijinal olduğunu göstermez.
Sağ ve sol, aracın sürüş yönüne göre tanımlanır.

| Sütun | Anlamı |
|---|---|
| kaput | Motor kaputunun durumu |
| tavan | Tavanın durumu |
| bagaj_kapagi | Bagaj kapağının durumu |
| sol_on_kapi | Sol ön kapının durumu |
| sag_on_kapi | Sağ ön kapının durumu |
| sol_arka_kapi | Sol arka kapının durumu |
| sag_arka_kapi | Sağ arka kapının durumu |
| sol_on_camurluk | Sol ön çamurluğun durumu |
| sag_on_camurluk | Sağ ön çamurluğun durumu |
| sol_arka_camurluk | Sol arka çamurluğun durumu |
| sag_arka_camurluk | Sağ arka çamurluğun durumu |
| tramer_tutari_tl | İlanda belirtilen hasar kaydı tutarı. Bilinmiyorsa boş bırakılır. |
| agir_hasar_kaydi | var, yok veya bilinmiyor |
| muayene_bitis_tarihi | Belirtilmişse YYYY-AA-GG biçimindeki tarih |
| muayene_beyani | Satıcının muayene hakkındaki ifadesi |
| bakim_beyani | Satıcının yapılan bakımlar hakkındaki ifadesi |
| mekanik_sorun_beyani | Satıcının belirttiği mekanik sorunlar |

## Otomatik okuma ve manuel düzeltme

- Kullanıcı ilan bağlantısından bilgi almayı veya manuel giriş yapmayı seçebilir.
- Otomatik alınan bilgiler düzenlenebilir formda gösterilir.
- Okunamayan veya belirsiz alanlar kullanıcıya gösterilir.
- Kullanıcı eksik bilgileri tamamlayabilir ve yanlış bilgileri düzeltebilir.
- Her alan için ilk okunan değer, bilgi kaynağı ve varsa kullanıcı düzeltmesi saklanır.
- Şema ile açıklama arasındaki çelişkiler kullanıcıya gösterilir.
- Fiyat tahmini, kullanıcının kontrol ettiği son değerlerle yapılır.
- Satıcının istediği fiyat karşılaştırma amacıyla tutulur, tahmin girdisi olarak kullanılmaz.
