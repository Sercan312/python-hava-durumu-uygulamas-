# 🌤️ Python Hava Durumu Uygulaması

Bu proje, Python ve Tkinter kütüphanesi kullanılarak geliştirilmiş basit bir masaüstü hava durumu uygulamasıdır. OpenWeatherMap API'si üzerinden anlık hava durumu verilerini çekerek kullanıcıya sunar.

## 🚀 Özellikler
* Kullanıcı dostu, modern görünümlü arayüz.
* Girilen şehrin anlık sıcaklık ve hava durumunu (Açık, bulutlu, yağmurlu vb.) Türkçe olarak gösterme.
* Hata yakalama (Yanlış şehir girilmesi, internet olmaması veya API hataları).

## 🛠️ Kullanılan Teknolojiler
* **Python 3**
* **Tkinter:** Grafik arayüz (GUI) tasarımı için.
* **Requests:** API üzerinden veri çekmek için.

## ⚙️ Kurulum ve Kullanım

1. Bu projeyi bilgisayarınıza indirin (Clone).
2. Gerekli kütüphaneyi kurmak için terminale şu komutu yazın:
   ```bash
   pip install requests

   OpenWeatherMap sitesinden ücretsiz bir API anahtarı alın.
   hava_durumu.py dosyası içindeki api_key = "SENIN_API_ANAHTARIN_BURAYA" kısmına kendi anahtarınızı yapıştırın.

   python hava_durumu.py