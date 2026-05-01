import tkinter as tk
import requests

def hava_durumu_getir():
    # 1. Kullanıcının kutucuğa girdiği şehri alalım
    sehir = sehir_girisi.get().capitalize()
    
    # 2. Kendi API anahtarını buraya yapıştıracaksın (Onaylandığında)
    api_key = "SENIN_API_ANAHTARIN_BURAYA" # bu proje sadece başlangıç amaçlıdır o yüzden bu şekilde yapılmıştır.
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={sehir}&appid={api_key}&units=metric&lang=tr"

    try:
        # 3. İnternete bağlanıp veriyi çekmeyi deniyoruz
        cevap = requests.get(base_url)
        veri = cevap.json() # Gelen cevabı Python'un anlayacağı JSON formatına çeviriyoruz

        # 4. Gelen cevabı kontrol ediyoruz
        if str(veri.get("cod")) == "200":
            sicaklik = veri["main"]["temp"]
            aciklama = veri["weather"][0]["description"].capitalize()
            
            # Ekranda gösterilecek metni hazırlıyoruz
            sonuc_metni = f"🌍 Şehir: {sehir}\n🌡️ Sıcaklık: {sicaklik}°C\n☁️ Durum: {aciklama}"
            sonuc_etiketi.config(text=sonuc_metni, fg="#333333")
            
        elif str(veri.get("cod")) == "401":
            sonuc_etiketi.config(text="⏳ API Anahtarı henüz aktif değil veya hatalı.", fg="red")
            
        elif str(veri.get("cod")) == "404":
            sonuc_etiketi.config(text=f"❌ '{sehir}' diye bir şehir bulunamadı.", fg="red")
            
        else:
            sonuc_etiketi.config(text=f"❌ Beklenmeyen bir hata oluştu: {veri.get('message')}", fg="red")

    except requests.exceptions.RequestException:
        # İnternet bağlantısı yoksa veya sunucuya ulaşılamıyorsa
        sonuc_etiketi.config(text="🔌 İnternet bağlantınızı kontrol edin!", fg="red")


# --- ARAYÜZ (GUI) TASARIMI ---
pencere = tk.Tk()
pencere.title("Hava Durumu Uygulaması")
pencere.geometry("350x400")
pencere.config(bg="#f0f4f8")

baslik = tk.Label(pencere, text="Hava Durumu", font=("Helvetica", 20, "bold"), bg="#f0f4f8", fg="#333333")
baslik.pack(pady=20)

sehir_girisi = tk.Entry(pencere, font=("Helvetica", 14), justify="center")
sehir_girisi.pack(pady=10)
sehir_girisi.insert(0, "Mersin") 

# command parametresini yeni fonksiyonumuza bağladık
arama_butonu = tk.Button(pencere, text="Hava Durumunu Getir", font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", command=hava_durumu_getir)
arama_butonu.pack(pady=10)

sonuc_etiketi = tk.Label(pencere, text="Sonuçlar burada görünecek...", font=("Helvetica", 14), bg="#f0f4f8", fg="#333333", justify="center")
sonuc_etiketi.pack(pady=30)

pencere.mainloop()