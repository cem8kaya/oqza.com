"""All site text. Every translatable string is an (English, Turkish) pair.

Product statements must be traceable to the product's own documentation or tests.
"""

SITE = "https://oqza.com"
CONTACT = "info@oqza.com"

NWDAF = "https://github.com/cem8kaya/open5gs-nwdaf"
PFCP = "https://github.com/cem8kaya/pfcp_packet_generator"
N2 = "https://github.com/cem8kaya/ngap-proxy"
VOICE = "https://github.com/cem8kaya/AI_voice_pipeline"

UI = dict(
    skip=("Skip to content", "İçeriğe geç"),
    products=("Products", "Ürünler"),
    labs=("Labs", "Labs"),
    standards=("Standards", "Standartlar"),
    services=("Services", "Hizmetler"),
    contact=("Contact", "İletişim"),
    home=("Home", "Ana sayfa"),
    other_name=("Türkçe", "English"),
    menu=("Main", "Ana menü"),
    crumbs=("Breadcrumb", "Sayfa yolu"),
    learn=("Learn more", "Ayrıntılar"),
    source=("View the source", "Kaynak kodu görün"),
    demo=("Request a demo", "Demo isteyin"),
    mail_subject=("Demo request", "Demo talebi"),
    recording=("Recording", "Ekran kaydı"),
    shows=("What the recording shows", "Kayıtta görünenler"),
    video_fallback=("Your browser cannot play this video.", "Tarayıcınız bu videoyu oynatamıyor."),
    specs=("Specifications it works from", "Esas aldığı spesifikasyonlar"),
    spec=("Specification", "Spesifikasyon"),
    subject=("Subject", "Konu"),
    all_specs=("See the full standards matrix", "Tüm standart matrisini görün"),
    not_found=("Page not found", "Sayfa bulunamadı"),
    footer=("Product and specification names belong to their respective owners.", "Ürün ve spesifikasyon adları sahiplerine aittir."),
)

HOME = dict(
    title=("OQZA: AI-assisted engineering for IMS and 5G Core", "OQZA: IMS ve 5G Core için yapay zeka destekli mühendislik"),
    desc=("Observability, test and engineering for IMS, 5G Core, VoLTE and VoNR. Software and hardware development with AI.",
          "IMS, 5G Core, VoLTE ve VoNR için gözlemlenebilirlik, test ve mühendislik. Yapay zeka ile yazılım ve donanım geliştirme."),
    h1=("See every message between the radio and the voice core.", "Radyo ile ses çekirdeği arasındaki her mesajı görün."),
    lead=("AI-assisted observability, test and engineering for IMS, 5G Core, VoLTE and VoNR.",
          "IMS, 5G Core, VoLTE ve VoNR için yapay zeka destekli gözlemlenebilirlik, test ve mühendislik."),
    cta1=("Explore OQZA Trace", "OQZA Trace'i inceleyin"),
    cta2=("Talk to an engineer", "Bir mühendisle görüşün"),
    flow=("Simplified 5G registration and voice call flow between the UE, gNB, AMF and IMS",
          "UE, gNB, AMF ve IMS arasında sadeleştirilmiş 5G kayıt ve sesli arama akışı"),
    caption=("Simplified VoNR flow, for illustration.", "Sadeleştirilmiş VoNR akışı, temsilidir."),
    products_lead=("Three products and one open-source test tool, built around the same job: find out what the network actually did.",
                   "Üç ürün ve bir açık kaynak test aracı. Hepsinin işi aynı: ağın gerçekte ne yaptığını ortaya çıkarmak."),
    labs_lead=("Open-source tools, hardware prototypes and research that may grow into products.",
               "Ürüne dönüşebilecek açık kaynak araçlar, donanım prototipleri ve araştırmalar."),
    labs_cta=("Visit Labs", "Labs'e gidin"),
    services_lead=("Engineering work, from a protocol parser to a sensor board.", "Protokol ayrıştırıcısından sensör kartına kadar mühendislik."),
    contact_lead=("Tell us which interface or call flow is giving you trouble.", "Hangi arayüzde veya çağrı akışında sorun yaşadığınızı anlatın."),
)

SERVICES = [
    (("AI software", "Yapay zeka yazılımı"),
     ("Analytics, anomaly detection, root cause analysis and retrieval assistants over technical specifications.",
      "Analitik, anomali tespiti, kök neden analizi ve teknik spesifikasyonlarda kaynak bulan asistanlar.")),
    (("Telecom protocol development", "Telekom protokol geliştirme"),
     ("C++ and Python for IMS and 5G Core: parsers, simulators, test tools and integrations.",
      "IMS ve 5G Core için C++ ve Python: ayrıştırıcılar, simülatörler, test araçları ve entegrasyonlar.")),
    (("Embedded and RF", "Gömülü sistemler ve RF"),
     ("Firmware and prototypes on STM32 and ESP32: sensors, Wi-Fi and sub-GHz radio.",
      "STM32 ve ESP32 üzerinde yazılım ve prototip: sensörler, Wi-Fi ve GHz altı radyo.")),
    (("Consulting and training", "Danışmanlık ve eğitim"),
     ("VoLTE and VoNR troubleshooting, 5G Core operations and hands-on lab training.",
      "VoLTE ve VoNR sorun giderme, 5G Core operasyonu ve uygulamalı laboratuvar eğitimi.")),
]

IN_DEV = ("In development", "Geliştiriliyor")
BETA_OSS = ("Beta, open source", "Beta, açık kaynak")

PRODUCTS = [
    dict(
        slug="trace", name="OQZA Trace", status=IN_DEV, source=None,
        line=("From packet capture to call flow.", "Paket yakalamasından çağrı akışına."),
        desc=("OQZA Trace turns PCAP files from IMS, LTE and 5G networks into correlated sessions and ladder diagrams.",
              "OQZA Trace; IMS, LTE ve 5G ağlarından alınan PCAP dosyalarını ilişkilendirilmiş oturumlara ve akış diyagramlarına dönüştürür."),
        problem=("A single VoNR call crosses the radio, the 5G Core and the IMS. Finding where it failed usually means following identifiers by hand across several captures. Trace does the correlation and shows the call as one picture.",
                 "Tek bir VoNR araması radyodan, 5G Core'dan ve IMS'ten geçer. Nerede bozulduğunu bulmak çoğu zaman birkaç yakalama dosyasında kimlikleri elle takip etmek demektir. Trace bu ilişkilendirmeyi yapar ve aramayı tek bir resimde gösterir."),
        bullets=[
            ("Reads PCAP and PCAPNG files from IMS, LTE and 5G networks", "IMS, LTE ve 5G ağlarından PCAP ve PCAPNG dosyalarını okur"),
            ("Correlates sessions across interfaces using IMSI, TEID, SEID, Call-ID and similar identifiers", "IMSI, TEID, SEID, Call-ID gibi kimliklerle arayüzler arasında oturumları ilişkilendirir"),
            ("Draws ladder diagrams with message details", "Mesaj ayrıntılarıyla birlikte akış diyagramı çizer"),
            ("Works through a web interface, a REST API and WebSocket events", "Web arayüzü, REST API ve WebSocket olaylarıyla çalışır"),
        ],
        video=dict(file="trace", w=1280, h=640, secs=15,
            note=("Recorded with a synthetic VoNR capture that contains no subscriber data. The interface still carries its working name, FlowVisualizer.",
                  "Abone verisi içermeyen sentetik bir VoNR yakalamasıyla kaydedildi. Arayüz hâlâ çalışma adı olan FlowVisualizer'ı taşıyor."),
            steps=[
                ("A capture is uploaded and analysed", "Bir yakalama dosyası yüklenir ve analiz edilir"),
                ("The SIP ladder of the call opens, from REGISTER to BYE", "Aramanın REGISTER'dan BYE'a kadar SIP akışı açılır"),
                ("Selecting INVITE shows its headers and the messages paired with it", "INVITE seçilince başlıkları ve eşleştiği mesajlar görünür"),
            ]),
        table=dict(
            title=("Protocols", "Protokoller"),
            head=(("Area", "Alan"), ("What Trace parses", "Trace'in ayrıştırdıkları")),
            rows=[
                (("Voice and IMS", "Ses ve IMS"), ("SIP with IMS headers, SDP, RTP, RTCP", "IMS başlıklarıyla SIP, SDP, RTP, RTCP")),
                (("Subscriber and policy", "Abone ve politika"), ("Diameter: Cx, Sh, Rx, Gx, Gy, S6a", "Diameter: Cx, Sh, Rx, Gx, Gy, S6a")),
                (("5G Core", "5G Core"), ("NGAP, NAS, PFCP, HTTP/2 service-based interfaces", "NGAP, NAS, PFCP, HTTP/2 servis tabanlı arayüzler")),
                (("LTE", "LTE"), ("S1AP, X2AP, NAS, GTPv1 and GTPv2-C", "S1AP, X2AP, NAS, GTPv1 ve GTPv2-C")),
            ]),
        extra=dict(
            title=("Working with sensitive captures", "Hassas yakalamalarla çalışma"),
            text=("A companion command-line tool checks capture quality, reports whether signalling is encrypted and exports a dataset. By default it pseudonymises IMSI, MSISDN, SIP users and IP addresses with a key that stays with you, and never exports voice content.",
                  "Yardımcı komut satırı aracı yakalamanın kalitesini denetler, sinyalleşmenin şifreli olup olmadığını raporlar ve veri seti üretir. Varsayılan olarak IMSI, MSISDN, SIP kullanıcıları ve IP adreslerini sizde kalan bir anahtarla takma adlara çevirir, ses içeriğini hiçbir zaman dışa aktarmaz.")),
    ),
    dict(
        slug="insight", name="OQZA Insight", status=BETA_OSS, source=NWDAF,
        line=("A network data analytics function (NWDAF) for Open5GS.", "Open5GS için ağ veri analitiği işlevi (NWDAF)."),
        desc=("OQZA Insight is an open-source NWDAF in C++ that adds analytics and anomaly detection to an Open5GS core.",
              "OQZA Insight, Open5GS çekirdeğine analitik ve anomali tespiti ekleyen, C++ ile yazılmış açık kaynak bir NWDAF'tır."),
        problem=("3GPP defines the NWDAF as the analytics function of the 5G Core, but Open5GS does not include one. Insight runs next to Open5GS, registers with the NRF and serves analytics over the standard interface, without patches to the core.",
                 "3GPP, NWDAF'ı 5G Core'un analitik işlevi olarak tanımlar, ancak Open5GS bunu içermez. Insight, Open5GS'in yanında çalışır, NRF'e kaydolur ve çekirdekte yama gerektirmeden standart arayüzden analitik sunar."),
        bullets=[
            ("Ten analytics IDs, served on request or by subscription", "İstek üzerine veya abonelikle sunulan on analitik kimliği"),
            ("Isolation Forest anomaly detection and load prediction in C++, with no Python runtime", "Python gerektirmeden C++ içinde Isolation Forest anomali tespiti ve yük tahmini"),
            ("MOS estimation based on the ITU-T G.107 E-model", "ITU-T G.107 E-model tabanlı MOS tahmini"),
            ("TLS, OAuth 2.0 tokens, Prometheus metrics and a Grafana dashboard", "TLS, OAuth 2.0 belirteçleri, Prometheus metrikleri ve Grafana panosu"),
        ],
        video=dict(file="insight", w=1280, h=640, secs=21,
            note=("Recorded in a lab with Open5GS and edited for length.", "Open5GS laboratuvarında kaydedildi, süre için kısaltıldı."),
            steps=[
                ("The network performance score and its components", "Ağ performans skoru ve bileşenleri"),
                ("A traffic simulation started from the dashboard", "Panodan başlatılan bir trafik simülasyonu"),
                ("The machine learning models being retrained", "Makine öğrenmesi modellerinin yeniden eğitilmesi"),
                ("Prometheus metrics", "Prometheus metrikleri"),
            ]),
        table=dict(
            title=("Analytics", "Analitikler"),
            head=(("Analytics ID", "Analitik kimliği"), ("Method", "Yöntem")),
            mono=True,
            rows=[
                ("NF_LOAD", ("Load prediction with a moving average", "Hareketli ortalama ile yük tahmini")),
                ("ABNORMAL_BEHAVIOUR", ("Isolation Forest", "Isolation Forest")),
                ("SERVICE_EXPERIENCE", ("MOS estimation", "MOS tahmini")),
                ("NETWORK_PERFORMANCE", ("Weighted composite score", "Ağırlıklı bileşik skor")),
                ("QoS_SUSTAINABILITY", ("Threshold trend analysis", "Eşik eğilim analizi")),
                ("SM_CONGESTION", ("Failure ratio and NF load bands", "Hata oranı ve NF yük bantları")),
                ("REDUNDANT_TRANSMISSION", ("Rate stability estimate", "Hız kararlılığı tahmini")),
                ("DISPERSION", ("Concentration indices", "Yoğunlaşma endeksleri")),
                ("UE_MOBILITY", ("Reported from collected data", "Toplanan veriden raporlanır")),
                ("UE_COMMUNICATION", ("Reported from collected data", "Toplanan veriden raporlanır")),
            ]),
        extra=dict(
            title=("What is not there yet", "Henüz olmayanlar"),
            text=("DN performance, slice load level, user data congestion and WLAN performance analytics are planned. The project is a beta intended for labs and evaluation.",
                  "DN performansı, dilim yük seviyesi, kullanıcı verisi tıkanıklığı ve WLAN performansı analitikleri planlanıyor. Proje, laboratuvar ve değerlendirme amaçlı bir beta sürümüdür.")),
    ),
    dict(
        slug="synth", name="OQZA Synth", status=IN_DEV, source=None,
        line=("Labelled synthetic telecom data for model training and testing.", "Model eğitimi ve testi için etiketli sentetik telekom verisi."),
        desc=("OQZA Synth generates synthetic KPIs, charging records, alarms and configuration data with incidents you choose.",
              "OQZA Synth; seçtiğiniz olaylarla sentetik KPI, ücretlendirme kaydı, alarm ve konfigürasyon verisi üretir."),
        problem=("Real network data is hard to share and rarely comes with labels. Synth produces data with a known cause, so you can train a model or test a detector and check its answer.",
                 "Gerçek ağ verisini paylaşmak zordur ve veri nadiren etiketli gelir. Synth, nedeni bilinen veri üretir. Böylece bir modeli eğitebilir veya bir algılayıcıyı test edip yanıtını doğrulayabilirsiniz."),
        bullets=[
            ("Four data types from one interface: KPIs, charging records, alarms and configuration", "Tek arayüzden dört veri türü: KPI, ücretlendirme kaydı, alarm ve konfigürasyon"),
            ("Daily patterns, change points and anomalies such as outage, congestion or handover storm", "Günlük örüntüler, değişim noktaları ve kesinti, tıkanıklık, handover fırtınası gibi anomaliler"),
            ("Presets for VoLTE, 5G Core and telco cloud", "VoLTE, 5G Core ve telko bulutu için hazır ayarlar"),
            ("CSV, JSON and Parquet export", "CSV, JSON ve Parquet çıktısı"),
        ],
        video=dict(file="synth", w=1280, h=640, secs=13,
            note=("All data on screen is synthetic. The interface still carries its working name.",
                  "Ekrandaki tüm veriler sentetiktir. Arayüz hâlâ çalışma adını taşıyor."),
            steps=[
                ("The Alarm Storm preset is selected", "Alarm Storm hazır ayarı seçilir"),
                ("A week of alarms is generated, with one 90 minute storm", "İçinde 90 dakikalık bir fırtına bulunan bir haftalık alarm verisi üretilir"),
                ("The chart shows the storm and the table shows the records", "Grafikte fırtına, tabloda kayıtlar görünür"),
            ]),
        table=dict(
            title=("Data types", "Veri türleri"),
            head=(("Type", "Tür"), ("Content", "İçerik"), ("Incident scenario", "Olay senaryosu")),
            rows=[
                (("Performance (PM)", "Performans (PM)"), ("KPI time series per network function", "Ağ işlevi başına KPI zaman serileri"), ("Outage, congestion, drift, handover storm and more", "Kesinti, tıkanıklık, sapma, handover fırtınası ve diğerleri")),
                (("Charging (CDR)", "Ücretlendirme (CDR)"), ("Voice, SMS and data records with release causes", "Sonlanma nedenleriyle ses, SMS ve veri kayıtları"), ("Mass event, drop degradation", "Kitlesel etkinlik, kopma artışı")),
                (("Faults (FM)", "Arıza (FM)"), ("Alarm raise and clear events with severity and probable cause", "Önem derecesi ve olası nedenle alarm oluşma ve temizlenme olayları"), ("Alarm storm", "Alarm fırtınası")),
                (("Configuration (CM)", "Konfigürasyon (CM)"), ("Parameter snapshots and a change history", "Parametre görüntüleri ve değişiklik geçmişi"), ("Bulk change in a maintenance window", "Bakım penceresinde toplu değişiklik")),
            ]),
        extra=dict(
            title=("What it is not", "Ne değildir"),
            text=("The output is modelled on published specifications and statistical distributions. It is not a measurement of any real network, and results on synthetic data should be confirmed on real data.",
                  "Çıktı, yayımlanmış spesifikasyonlara ve istatistiksel dağılımlara göre modellenir. Herhangi bir gerçek ağın ölçümü değildir ve sentetik veriyle alınan sonuçlar gerçek veriyle doğrulanmalıdır.")),
    ),
    dict(
        slug="pfcp-probe", name="OQZA PFCP Probe", status=BETA_OSS, source=PFCP,
        line=("Scenario-driven N4 traffic generator for 5G core testing.", "5G çekirdek testi için senaryo tabanlı N4 trafik üreteci."),
        desc=("OQZA PFCP Probe generates N4 traffic, injects realistic faults and checks PFCP captures against TS 29.244 rules.",
              "OQZA PFCP Probe, N4 trafiği üretir, gerçekçi hatalar ekler ve PFCP yakalamalarını TS 29.244 kurallarına göre denetler."),
        problem=("Most N4 problems appear only when a peer misbehaves: a missing IE, a lost response, a silent UPF restart. PFCP Probe creates these cases on demand and records exactly what it injected.",
                 "N4 sorunlarının çoğu yalnızca karşı taraf hatalı davrandığında ortaya çıkar: eksik bir IE, kaybolan bir yanıt, sessizce yeniden başlayan bir UPF. PFCP Probe bu durumları istendiğinde oluşturur ve tam olarak ne eklediğini kaydeder."),
        bullets=[
            ("Twelve scenarios, from a normal session lifecycle to a signalling storm", "Normal oturum döngüsünden sinyalleşme fırtınasına kadar on iki senaryo"),
            ("Nine fault presets and 22 protocol anomalies, with a ground-truth log", "Dokuz hazır hata planı ve 22 protokol anomalisi, referans kaydıyla birlikte"),
            ("Rule checks on generated or captured PCAP files", "Üretilen veya yakalanan PCAP dosyalarında kural denetimi"),
            ("Slicing, QoS, usage reporting, IPv6 and ESP-protected N4", "Dilimleme, QoS, kullanım raporlama, IPv6 ve ESP korumalı N4"),
        ],
        terminal=dict(
            title=("Example run", "Örnek çalıştırma"),
            note=("Unedited output. The seed makes the run repeatable.", "Çıktı değiştirilmemiştir. Seed değeri çalıştırmayı tekrarlanabilir kılar."),
            text="""$ python -m pfcp_gen generate lifecycle -n 5 -o out.pcap --seed 42 --check
84 packets written to out.pcap
compliance: 0 error(s), 0 warning(s)

$ python -m pfcp_gen generate mixed -n 10 --faults buggy_peer \\
    --fault-log gt.json -o faulty.pcap --seed 42 --check
202 -> 202 packets written to faulty.pcap (plan: buggy_peer)
  protocol  bad_ie_length              x6
  protocol  invalid_qfi                x1
  protocol  missing_mandatory_ie       x6
  protocol  missing_nested_ie          x1
  protocol  rsp_reserved_cause         x13
  protocol  unknown_seid               x1
ground truth: gt.json
compliance after injection: 25 error(s), 5 warning(s)"""),
        table=dict(
            title=("What it can inject", "Ekleyebildiği hatalar"),
            head=(("Fault", "Hata"), ("Expected peer behaviour", "Beklenen karşı taraf davranışı")),
            rows=[
                (("Missing mandatory IE", "Eksik zorunlu IE"), ("Rejection with cause 66 and the offending IE", "66 nedeni ve hatalı IE ile ret")),
                (("Invalid QFI", "Geçersiz QFI"), ("Rejection with cause 69", "69 nedeni ile ret")),
                (("Unknown session", "Bilinmeyen oturum"), ("Rejection with cause 65", "65 nedeni ile ret")),
                (("Wrong protocol version", "Yanlış protokol sürümü"), ("Version Not Supported response", "Version Not Supported yanıtı")),
                (("Truncated message", "Kesilmiş mesaj"), ("Silent discard, then retransmission", "Sessizce atma, ardından yeniden gönderim")),
                (("Packet loss and outages", "Paket kaybı ve kesinti"), ("Retransmission every 3 seconds, up to three times", "3 saniyede bir, en fazla üç kez yeniden gönderim")),
            ]),
        extra=dict(
            title=("Use it on networks you are allowed to test", "Yalnızca test izniniz olan ağlarda kullanın"),
            text=("PFCP Probe writes PCAP files. It is meant for labs, dissector tests and scoring monitoring probes. The rule checks help you find mistakes and do not replace a conformance test.",
                  "PFCP Probe, PCAP dosyası yazar. Laboratuvarlar, ayrıştırıcı testleri ve izleme problarını puanlamak için tasarlandı. Kural denetimleri hataları bulmaya yardım eder, uyumluluk testinin yerini tutmaz.")),
    ),
]

OSS = ("Open source", "Açık kaynak")
PROTO = ("Prototype", "Prototip")
RESEARCH = ("Research", "Araştırma")

LABS = dict(
    title=("Labs", "Labs"),
    desc=("Open-source tools, hardware prototypes and research from OQZA.", "OQZA'dan açık kaynak araçlar, donanım prototipleri ve araştırmalar."),
    lead=("Work in progress. These projects are for learning and evaluation and are not supported products.",
          "Devam eden çalışmalar. Bu projeler öğrenme ve değerlendirme içindir, desteklenen ürünler değildir."),
    feature=dict(
        slug="n2-pool", name="N2 Pool", status=OSS, source=N2,
        text=("A transparent NGAP proxy that puts several AMFs behind one address. The gNB sees a single AMF while the proxy spreads new devices by AMF capacity, sends returning devices back to their AMF and handles AMF failures. Built and tested with Open5GS and UERANSIM as a lab tool, not a production load balancer.",
              "Birden fazla AMF'i tek adresin arkasına alan şeffaf bir NGAP proxy. gNB tek bir AMF görür. Proxy yeni cihazları AMF kapasitesine göre dağıtır, geri dönen cihazları kendi AMF'ine yollar ve AMF arızalarını yönetir. Open5GS ve UERANSIM ile laboratuvar aracı olarak geliştirilip denendi, üretim ortamı için bir yük dengeleyici değildir."),
        video=dict(file="n2-pool", w=1280, h=720, secs=58,
            note=("Animated walkthrough based on lab logs.", "Laboratuvar kayıtlarına dayanan animasyonlu anlatım."),
            steps=[
                ("Why several gNBs and AMFs are hard to manage without a pool", "Havuz olmadan birden çok gNB ve AMF'i yönetmenin neden zor olduğu"),
                ("One association per gNB, with new devices shared 40/40/20", "gNB başına tek bağlantı ve 40/40/20 paylaşılan yeni cihazlar"),
                ("An AMF failure detected and cleaned up", "Algılanan ve temizlenen bir AMF arızası"),
                ("Message accounting under load", "Yük altında mesaj sayımı"),
            ])),
    groups=[
        (("Hardware prototypes", "Donanım prototipleri"), [
            ("OQZA Field", PROTO, None,
             ("Android drive-test tool that reads radio measurements from the Qualcomm diagnostic port: signal quality, carrier aggregation, resource blocks, modulation and error rates. Needs a rooted phone with a Qualcomm modem. Not yet validated on a physical device.",
              "Qualcomm tanılama portundan radyo ölçümlerini okuyan Android sürüş testi aracı: sinyal kalitesi, taşıyıcı birleştirme, kaynak blokları, modülasyon ve hata oranları. Qualcomm modemli, root'lu bir telefon gerektirir. Henüz fiziksel cihazda doğrulanmadı.")),
            ("OQZA Guard", PROTO, None,
             ("Pocket travel router on an ESP32-S3. It filters DNS over encrypted upstreams and watches for deauthentication floods and rogue access points. Validation on hardware is still in progress.",
              "ESP32-S3 üzerinde cep tipi seyahat yönlendiricisi. Şifreli sunucular üzerinden DNS filtreler, deauthentication saldırılarını ve sahte erişim noktalarını izler. Donanım üzerindeki doğrulama sürüyor.")),
            ("OQZA Sense", PROTO, None,
             ("Offline vibration sensor on an ESP32 that detects shaking on the device and keeps a report of each event. It is for awareness only and is not a safety or official warning system.",
              "Sarsıntıyı cihaz üzerinde algılayan ve her olayın raporunu tutan, çevrimdışı çalışan ESP32 tabanlı titreşim sensörü. Yalnızca farkındalık içindir, can güvenliği ekipmanı veya resmî uyarı sistemi değildir.")),
        ]),
        (("AI research", "Yapay zeka araştırmaları"), [
            ("Edge language models", RESEARCH, None,
             ("Training pipeline for small Turkish and English language models, with quantised export and a C++ inference engine that has no external dependencies.",
              "Küçük Türkçe ve İngilizce dil modelleri için eğitim hattı, nicemlenmiş çıktı ve dış bağımlılığı olmayan C++ çıkarım motoru.")),
            ("Voice AI workbench", OSS, VOICE,
             ("Notebook for building and timing a voice assistant: speech recognition, document search, a language model and speech synthesis.",
              "Sesli asistan kurmak ve gecikmesini ölçmek için defter: konuşma tanıma, doküman arama, dil modeli ve konuşma sentezi.")),
        ]),
        (("Systems research", "Sistem araştırmaları"), [
            ("TGBR compression", RESEARCH, None,
             ("Lossless compression format that also reuses blocks which are almost, but not exactly, the same. Python reference and C11 core with matching output.",
              "Birebir aynı olmayan ama çok benzeyen blokları da yeniden kullanan kayıpsız sıkıştırma biçimi. Aynı çıktıyı üreten Python referansı ve C11 çekirdeği.")),
            ("O-RAN dApps", RESEARCH, None,
             ("Workspace for trying real-time dApps over the E3 interface, such as spectrum control. It builds on libe3 and the dApp library, open-source projects from WiNES Lab.",
              "E3 arayüzü üzerinden spektrum kontrolü gibi gerçek zamanlı dApp'leri denemek için çalışma alanı. WiNES Lab'in açık kaynak projeleri libe3 ve dApp library üzerine kuruludur.")),
        ]),
    ],
)

STANDARDS = dict(
    title=("Standards", "Standartlar"),
    desc=("Which 3GPP, IETF and ITU-T documents each OQZA product works from.", "Her OQZA ürününün esas aldığı 3GPP, IETF ve ITU-T dokümanları."),
    lead=("Our tools are designed against 3GPP, IETF and ITU-T specifications. The matrix shows which documents each one works from. It is not a certification or a conformance statement, and a mark does not mean every part of a document is covered.",
          "Araçlarımız 3GPP, IETF ve ITU-T spesifikasyonlarına göre tasarlanır. Matris, her birinin hangi dokümanları esas aldığını gösterir. Sertifika veya uyumluluk beyanı değildir ve işaret, dokümanın tamamının kapsandığı anlamına gelmez."),
)

MATRIX_COLUMNS = [("trace", "Trace"), ("insight", "Insight"), ("synth", "Synth"), ("pfcp-probe", "PFCP Probe"), ("n2-pool", "N2 Pool")]

# (body, [(document, subject, products)])
MATRIX = [
    ("3GPP", [
        ("TS 23.288", ("Network data analytics", "Ağ veri analitiği"), ["insight"]),
        ("TS 23.502", ("5G system procedures", "5G sistem prosedürleri"), ["n2-pool"]),
        ("TS 24.229", ("SIP and SDP in the IMS", "IMS'te SIP ve SDP"), ["trace"]),
        ("TS 24.301", ("NAS for LTE", "LTE için NAS"), ["trace"]),
        ("TS 24.501", ("NAS for 5G", "5G için NAS"), ["trace"]),
        ("TS 28.532", ("Management services", "Yönetim servisleri"), ["synth"]),
        ("TS 28.541", ("5G network resource model", "5G ağ kaynak modeli"), ["synth"]),
        ("TS 28.552", ("5G performance measurements", "5G performans ölçümleri"), ["synth"]),
        ("TS 28.622", ("Generic network resource model", "Genel ağ kaynak modeli"), ["synth"]),
        ("TS 29.060", ("GTPv1", "GTPv1"), ["trace"]),
        ("TS 29.244", ("PFCP, the N4 interface", "PFCP, N4 arayüzü"), ["trace", "pfcp-probe"]),
        ("TS 29.274", ("GTPv2-C", "GTPv2-C"), ["trace"]),
        ("TS 29.510", ("NRF services", "NRF servisleri"), ["insight"]),
        ("TS 29.520", ("NWDAF services", "NWDAF servisleri"), ["insight"]),
        ("TS 32.298", ("Charging record parameters", "Ücretlendirme kaydı parametreleri"), ["synth"]),
        ("TS 32.425", ("LTE performance measurements", "LTE performans ölçümleri"), ["synth"]),
        ("TS 33.501", ("5G security architecture", "5G güvenlik mimarisi"), ["insight"]),
        ("TS 36.413", ("S1AP", "S1AP"), ["trace"]),
        ("TS 36.423", ("X2AP", "X2AP"), ["trace"]),
        ("TS 38.413", ("NGAP, the N2 interface", "NGAP, N2 arayüzü"), ["trace", "n2-pool"]),
    ]),
    ("IETF", [
        ("RFC 3261", ("SIP", "SIP"), ["trace"]),
        ("RFC 3550", ("RTP and RTCP", "RTP ve RTCP"), ["trace"]),
        ("RFC 4960", ("SCTP", "SCTP"), ["trace"]),
        ("RFC 6733", ("Diameter", "Diameter"), ["trace"]),
        ("RFC 7540", ("HTTP/2", "HTTP/2"), ["trace"]),
    ]),
    ("ITU-T", [
        ("G.107", ("E-model for voice quality", "Ses kalitesi için E-model"), ["insight"]),
        ("Q.850", ("Release cause values", "Sonlanma nedeni değerleri"), ["synth"]),
        ("X.733", ("Alarm reporting", "Alarm raporlama"), ["synth"]),
    ]),
]
