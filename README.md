# Oranın Ötesi — GTS 1.0

Bu, API-Football canlı maç verisine bağlanabilen yerel prototiptir.

## Gerekenler
- Python 3.10+
- API-Football hesabı ve API anahtarı: https://www.api-football.com/
- Ücretsiz planın günlük istek sınırı 100'dür. İstatistikler dokümantasyona göre dakikada bir güncellenir.

## Kurulum
1. ZIP'i bilgisayara çıkarın.
2. Terminalde proje klasörüne girin.
3. `pip install -r requirements.txt`
4. API anahtarını ortam değişkeni olarak tanımlayın:
   - Windows PowerShell: `$env:APIFOOTBALL_KEY="API_ANAHTARINIZ"`
   - macOS/Linux: `export APIFOOTBALL_KEY="API_ANAHTARINIZ"`
5. `python server.py`
6. Tarayıcıda `http://127.0.0.1:5050` adresini açın.

## Önemli sınırlar
- API anahtarı tarayıcıya gönderilmez; Python sunucusunda tutulur.
- Bu prototip canlı maç listesini ve maçın o ana kadarki toplam şut/isabetli şut/korner/ceza sahası şutu istatistiklerini çeker.
- Puanlama deneysel bir gösterge; kalibre edilmiş gol olasılığı değildir.
- Veriler sağlayıcının lig kapsamına ve plan limitlerine bağlıdır.
- Son 10 dakika istatistiği, tehlikeli atak ve xG bu ilk sürümde kullanılmıyor.
- İnternete açık yayın için sunucuya dağıtım, HTTPS, erişim kontrolü ve kota koruması eklenmelidir.
