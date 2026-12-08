# Kakadle 💩

Günlük Türkçe kelime merdiveni oyunu. Her gün herkes aynı dört harfli kelimeyle başlar; her adımda **tek harf** değiştirerek **KAKA**'ya ulaşmaya çalışır. Her adım gerçek bir Türkçe kelime olmalı.

**Oyna:** https://kodmir.github.io/kakadle/

- Yeni bulmaca her gece 00:00'da (Türkiye saati)
- En kısa yol tarayıcıda BFS ile hesaplanır
- Maskotumuz Kaki, her hamleye esprili bir tepki verir
- Serbest mod, istatistikler, seri ve paylaşılabilir sonuç

## Yapı

Site tek bir statik `index.html` dosyası; backend yok.

`tools/` klasörü kelime listesini üretmek için:
- `words.py` açık kaynak Türkçe kelime listelerinden 4 harfli kelimeleri çıkarır ve KAKA'ya uzaklıkları hesaplar
- `pick.py` günlük başlangıç kelimelerini seçer
- `template.html` içindeki `__W__`, `__S__`, `__C__` yer tutucuları kelime verileriyle doldurularak `index.html` üretilir

Kelime kaynakları: [mertemin/turkish-word-list](https://github.com/mertemin/turkish-word-list), [CanNuhlar/Turkce-Kelime-Listesi](https://github.com/CanNuhlar/Turkce-Kelime-Listesi), sıklık için [hermitdave/FrequencyWords](https://github.com/hermitdave/FrequencyWords).
