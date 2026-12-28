# Eğitimde Yapay Zeka Ajanları ve Otomasyon

**1711301 · Final projesi** &nbsp; | &nbsp; Yaren Güley ve Ali Anıl Öney &nbsp; | &nbsp; 2026

**[Demoyu aç](https://hi-fi-prototip-production.up.railway.app/demo)** &nbsp; · &nbsp; **[Sunumu aç](https://hi-fi-prototip-production.up.railway.app/sunum)** &nbsp; · &nbsp; **[Tüm dosyaları indir (ZIP)](https://github.com/alianilo/egitimde-yapay-zeka-ajanlari-ve-otomasyon/archive/refs/heads/main.zip)** &nbsp; · &nbsp; [Sunum PDF](Sunum.pdf) &nbsp; · &nbsp; [Proje raporu](Rapor.pdf) &nbsp; · &nbsp; [Python iş akışı](python/akis.py)

[![Sunumun açılış sayfası. Öğrencinin yardım isteği karşısında bir sonraki adımı kim seçer?](gorseller/acilis.jpg)](Sunum.pdf)

Bir öğrenci sınav sorusuna “Tekrar anlatır mısın?” diye karşılık veriyor. Sistem bu cümleyi yanlış yanıt sayarsa öğrenci sırf yardım istediği için bir deneme hakkını kaybedebilir. Peki sistem, ne zaman açıklama yapacağını ve ne zaman yeni bir ölçme görevine geçeceğini nasıl belirler?

Bu proje, **bir eğitim kararının nasıl oluştuğunu ve hangi koşullarda durdurulduğunu** gösterir. Öğrenci yanıtı üç ayrı rolde incelenir. Yazılım her önerinin yetki sınırını denetler. Sesli etkileşimde sözün ne zaman verileceğini, sınavda ise hangi puanların geçerli olduğunu ayrı kurallar belirler.

## Demo ve sunum

İki dosya birbirinden bağımsız çalışır. Yukarıdaki bağlantılardan doğrudan açabilir veya [GitHub arşivini indirip](https://github.com/alianilo/egitimde-yapay-zeka-ajanlari-ve-otomasyon/archive/refs/heads/main.zip) dosyaları çıkarabilirsiniz. İndirdiğiniz HTML dosyasını güncel Chrome veya Edge ile açın. GitHub’ın dosya önizlemesi uygulamayı çalıştırmaz.

| Dosya | Kullanım |
| --- | --- |
| [Demo.html dosyasını indir](https://hi-fi-prototip-production.up.railway.app/Demo.html) | **Hi-Fi Prototip.** İlk derste 28 adımı deneyin. “Ajanları izle” ile kararların nasıl oluştuğunu görün. |
| [Sunum.html dosyasını indir](https://hi-fi-prototip-production.up.railway.app/Sunum.html) | **16 bölümlük Three.js sunumu.** Ok tuşlarıyla ilerleyin. **L** Luna’yı, **R** Ada’yı, **S** Selin’i açar. |

**Anahtarsız prova.** Demoda “Anahtarsız prova yap” seçeneğini kullanın. Sunum doğrudan ilk slaytta açılır. İndirilen dosyalarda hazır sesler, örnek yanıtlar ve animasyonlar internet olmadan da çalışır.

**Canlı kullanım.** Demoda açılışta kendi OpenAI API anahtarınızı girin ve “Canlı derse geç” seçeneğini kullanın. Sunumda 8, 9 veya 10. bölümde canlı deneme başlattığınızda anahtar istenir. Her dosya kendi oturumunu açar. Railway hesabı veya yerel sunucu kurulumu gerekmez.

Anahtar HTTPS üzerinden bağımsız Hi-Fi Prototip Railway servisine iletilir ve yalnızca oturum belleğinde tutulur. Çıkmak için sayfayı yenileyin veya kapatın. Canlı kullanım internet ve ilgili modellere erişim gerektirir. API ücretleri kendi OpenAI hesabınıza yansır. Anahtarınızı dosyaya, GitHub’a veya yanıt alanına yazmayın. Sesli denemede tarayıcı mikrofon izni ister.

## Dosya rehberi

| Dosya | Kullanım |
| --- | --- |
| [Sunum.html](Sunum.html) | 16 bölümden oluşan Three.js sunumu. Etkileşimli sahneler, model örnekleri, ses provaları ve Python izleri. |
| [Demo.html](Demo.html) | Hi-Fi Prototip ile ilk ders, sınıf içi uygulama ve ajan kararları. |
| [Karar-Deneyleri.html](Karar-Deneyleri.html) | Ajan yetkisi, söz sırası ve puan eşiği için kısa deneyler. |
| [Sunum.pdf](Sunum.pdf) | 16 slaydın metinleri aranabilir ve proje bağlantıları tıklanabilir kopyası. |
| [Rapor.pdf](Rapor.pdf) | *Mesleki İngilizce Öğretiminde Yapay Zekâ Ajanlarının ve Otomasyonun Kullanımı*. Araştırma problemi, tasarım, yöntem ve değerlendirme çerçevesi. |
| [Python dosyaları](python/) | İş akışı, karar kuralları, söz sırası, testler ve slaytlardaki beş kısa program. |
| [Kart.pdf](Kart.pdf) | Sunum sırasında kullanılabilecek tek sayfalık zaman ve geçiş kartı. |
| [Ölçüm verisi](veri/deneyler.json) | Önceki teknik denemelerden karar kodları ve milisaniye değerleri. |
| [BASLARKEN.txt](BASLARKEN.txt) | Hızlı başlatma ve aksaklık durumunda izlenecek yol. |

## Bir yanıt üç ajandan nasıl geçer?

Rapordaki mesleki İngilizce etkinliği, farklı eğitim kararlarını aynı bağlamda gözlemlemek için seçilmiş bir örnek olaydır. Sunumun araştırdığı sorun, öğrenci desteğinin ne zaman değişeceği ve bu değişimin nasıl denetlenebileceğidir.

```mermaid
flowchart TD
    A["Öğrencinin yanıtı"] --> B["1 · Değerlendirme"]
    B -->|"Gözlem kodu"| C["2 · Öğretim"]
    C -->|"Gözlem ve yöntem"| D["3 · Uygulama"]
    D --> E{"Öneri yetki sınırında mı?"}
    E -->|"Evet"| F["Görevi göster"]
    E -->|"Hayır"| G["Akışı durdur"]
    F --> H["Öğrencinin yeni yanıtı"]
    H --> B
    I["Zorunlu sınav sonuçları"] --> J{"Eksiksiz ve geçerli mi?"}
    J -->|"Hayır"| K["Bekle veya düzeltme iste"]
    J -->|"Evet"| L{"Her puan 60'ın üzerinde mi?"}
    L -->|"Evet"| M["İlerle"]
    L -->|"Hayır"| N["Tekrar"]
```

| Ajan | Aldığı bilgi | Ürettiği öneri | Örnek |
| --- | --- | --- | --- |
| Değerlendirme | Görev ve öğrenci cevabı | Gözlem kodu | `assisted` — Yanıt hâlâ ipucuna bağlı. |
| Öğretim | Görev ve gözlem kodu | Açıklama yöntemi | `contrast` — İki ölçme yöntemini karşılaştır. |
| Uygulama | Görev, gözlem ve yöntem | Sonraki etkinlik | `removeHelp` — Aynı beceriyi ipucusuz bir örnekte sına. |

Üç rol, aynı dil modeline farklı görevler vererek çalışabilir. İlk rolün okuduğu öğrenci cümlesi sonraki iki role tekrar gönderilmez. Her adımın kabul edebileceği kodlar sınırlıdır. Örneğin uygulama ajanı `pass` önerirse yazılım bu öneriyi reddeder. Ajanlara sınav puanı yazma yetkisi verilmez.

### Dil modeli, ses ve avatar

| Katman | Sunumdaki işlevi | İzleyicinin gözlemlediği |
| --- | --- | --- |
| **LLM · Luna** | Açık uçlu yanıtı üç ayrı görevde ele alır. Bağımsız soru modunda tek yanıt üretir. | 8. sayfada aynı sorunun iki farklı yanıtı karşılaştırılır. |
| **Realtime · Ada** | Konuşmanın başlaması, sessizlik, metin, izin ve sesli yanıtı ayrı olaylar olarak işler. | 9. sayfada bir tur elle izinle, bir tur otomatik ilerler. |
| **Live · Selin** | Serbest konuşmada sesi ve olayları tarayıcıya taşır. Tarayıcı ses örnekleriyle avatarın ağız hareketlerini eşler. | 10. sayfada ses, altyazı ve yüz hareketleri dokuz düğümde izlenir. |

Üç ajan ile üç teknoloji farklı kavramlardır. Örneğin bağımsız bir sesli soru için üç ayrı değerlendirme isteği açılmaz. Canlı denemede metin isteklerini Hi-Fi Prototip sunucusu yürütür. Sesli oturumda WebRTC ses aktarımını, olay kanalı ise konuşma sırasına ilişkin bildirimleri taşır. Düğüm görünümü uygulamanın gözlediği olayları gösterir. Modelin iç muhakemesine erişim sağlamaz.

## Python ile iş akışını çalıştırın

Final yönergesinde n8n için tarif edilen iş akışı bu projede **Python dosyalarıyla** sunulmuştur. Depodaki JSON yalnızca ölçüm verisidir. n8n'e aktarılabilir bir iş akışı içermez.

Python 3.10 veya daha yeni bir sürümle, çıkardığınız klasörde aşağıdaki komutları çalıştırın. Yalnızca standart kütüphane kullanılır. Sisteminizde komut adı `python3` veya `py` olabilir.

```bash
python python/akis.py --ornek ipucu --puanlar 80 60
python python/akis.py --ornek bagimsiz --otomatik --puanlar 80 60.01
python python/akis.py --ornek yardim --puanlar 80 "?"
python python/akis.py --ornek gecersiz --json
python -m unittest discover -s python -v
```

| İşlem | Uygulama | Denetlenen durum |
| --- | --- | --- |
| Örnek seçimi ve dallanma | [akis.py](python/akis.py) | Dört hazır senaryo, üç rol ve izinli karar kodları. |
| Olay sırası | [ses_sirasi.py](python/ses_sirasi.py) | Metinden önce izin yok. Yanlış soruya gelen olay dikkate alınmaz. Bir tur aynı yanıtı iki kez başlatmaz. |
| Puan ve kayıt | [kurallar.py](python/kurallar.py) | Sayı aralığı, eksik sonuç, eşik ve yinelenen işlem denetimi. |
| Otomatik doğrulama | [test_akis.py](python/test_akis.py) | 17 test ile izin, sınır değerleri, tekrar ve kapanma koşulları. |
| Kod okuma | [temeller](python/temeller/) | 11 ve 12. sayfalardaki değişken, sözlük, fonksiyon, koşul, döngü ve `break` örnekleri. |

Python örneğindeki üç bölüm bağımsız deneylerdir. Bir görev önerisi bir sınav puanına dönüşmez. `Denemeler` sınıfı, tekrar eden sonuçları yalnızca o program çalışırken bellekte tutar. Tarayıcıdaki kısa demo, Python'un ürettiği örnekleri kullanır ve puan kuralını JavaScript ile yerel olarak uygular.

## Teknik gözlem ve sınırlılıklar

15. slayttaki ölçümler iki kurgusal yanıta aittir. [Ölçüm dosyasında](veri/deneyler.json) `paired.cases` alanı bu karşılaştırmayı, `ada` önceki kontrollü ses denemesini, `qa` ise tek bir açıklama isteğinin süresini içerir.

| Örnek | Değerlendirme | Öğretim | Uygulama | Toplam | Ekrana yansıyan değişiklik |
| --- | ---: | ---: | ---: | ---: | --- |
| A · İki durumu karıştırdı | 2.863 ms | 683 ms | 1.577 ms | **5.123 ms** | Öğrenci seçenekler arasından karar verir. |
| B · Gerekçesini açıkladı | 1.025 ms | 922 ms | 723 ms | **2.670 ms** | Öğrenci kendi örneğini üretir. |

Süreler üç model çağrısının toplamıdır. Ses bağlantısını kurma veya öğrencinin düşünme süresi hesaba katılmadı. İki örnekte de aynı görev türü seçildi. Yazılım gözleme göre desteği değiştirdi. Bu sonuç, farklı girdilerle farklı öğretim adımları üretilebildiğini gösterir. Öğrenme artışı, genel doğruluk veya zaman tasarrufu hakkında istatistiksel bir sonuç çıkarılamaz.

**Sonraki araştırma sorusu**  
İpucunu geri çekme kararının öğrenciye yararı, daha önce görmediği bir görevi yardımsız çözebilmesiyle sınanabilir. Bunun için başlangıç ölçümü, karşılaştırılabilir görevler, gecikmeli ölçüm ve hata ile itiraz kayıtlarının incelenmesi gerekir.

## Sunum akışı

| Zaman | Slayt | Bölüm |
| --- | ---: | --- |
| 00:00–01:05 | 1 | Öğrencinin yardım talebi ve eğitimsel problem |
| 01:05–04:45 | 2–7 | Veri akışı, üç rol, örnek kararlar ve söz sırası |
| 04:45–09:15 | 8–10 | Luna, Ada ve Selin ile üç etkileşimli gösterim |
| 09:15–11:30 | 11–14 | Python kuralları, eksik veri, hata ve itiraz |
| 11:30–12:30 | 15 | İki teknik denemenin sonuçları ve sınırları |
| 12:30–13:30 | 16 | Gelecek çalışma ve tartışma |
| 13:30–18:30 | 16 | Soru-cevap |

**Kısayollar** &nbsp; ← → sayfa · Boşluk oynat/duraklat · B bölümler · N konuşmacı notları · F tam ekran · Esc etkin deneyi durdur.

**Yedek plan** &nbsp; Bağlantı olmasa da ZIP içindeki HTML dosyaları açılır. Üç boyutlu görüntü veya ses kullanılamıyorsa [slayt PDF’sini](Sunum.pdf) açın. 8–10. sayfalardaki örnekleri `Karar-Deneyleri.html` üzerinden ses gerektirmeyen karar deneyleriyle birlikte gösterin.

## Kapsam ve kaynaklar

Proje raporunda öğretim tasarımı ve akademik kaynakça, sunumun **N** ile açılan notlarında ise ilgili teknik referanslar bulunur. Paylaşılan sürüm yalnızca bu final projesi için gereken örnekleri içerir. Depoda gerçek öğrenci kayıtları, kişisel iletişim bilgileri, erişim anahtarları ve eğitim platformunun kaynak kodu yer almaz.

Kullanılan üçüncü taraf bileşenlerin lisans metinleri [Three.js](lisanslar/THREE-LICENSE.txt), [fflate](lisanslar/fflate-MIT.txt) ve [Manrope](lisanslar/Manrope-SIL.txt) için ayrı dosyalarda yer alır.
