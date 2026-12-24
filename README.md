<!-- ========================================================================================= -->
<!--  AGRIVISION PADI — ENTERPRISE & ACADEMIC GITHUB DOCUMENTATION (README.MD)                 -->
<!--  Developed by Melda Eliyana | S1 Ilmu Komputer — Universitas Bina Bangsa Getsempena        -->
<!-- ========================================================================================= -->

<div align="center">

<!-- Animated Wave Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f766e,50:15803d,100:166534&height=250&section=header&text=AgriVision%20Padi%20AI&fontSize=56&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Hybrid%20Deep%20Learning%20(ResNet50%20vs%20EfficientNetB0)%20%26%20Explainable%20AI%20(Pre-Softmax%20Grad-CAM)&descSize=16&descAlignY=62" width="100%" alt="AgriVision Padi Header" />

<!-- Animated Typing SVG Banner -->
<a href="https://github.com/Meldaeliyana">
  <img src="https://readme-typing-svg.demolab.com?font=Plus+Jakarta+Sans&weight=700&size=21&duration=3200&pause=900&color=15803D&center=true&vCenter=true&multiline=false&width=900&height=46&lines=Sistem+Deteksi+Dini+Penyakit+Daun+Padi+Berbasis+Computer+Vision;Dual-Model+Arena%3A+ResNet50+%2B+Custom+ANN+vs+EfficientNetB0+%2B+ANN;Visualisasi+AI+X-Ray+(Pre-Softmax+Grad-CAM)+%26+Indeks+Keparahan+Bercak;Dikembangkan+oleh+Melda+Eliyana+%E2%80%94+S1+Ilmu+Komputer+UBBG" alt="Typing Animation" />
</a>

<br/>

<!-- Primary Technology Stack Badges -->
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.18.0-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-Hybrid%20CNN--ANN-D00000?style=for-the-badge&logo=keras&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.6-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI%20Server-499848?style=for-the-badge&logo=gunicorn&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.10.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-SQLAlchemy%20ORM-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Semantic%20UI-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Modular%20Design-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+%20Modular-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-4.4.7-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)
![NVIDIA CUDA](https://img.shields.io/badge/NVIDIA%20CUDA-GPU%20Accelerated-76B900?style=for-the-badge&logo=nvidia&logoColor=white)

<br/>

<!-- Project Metadata & Academic Badges -->
![Status](https://img.shields.io/badge/Project%20Status-Production%20Ready-16a34a?style=flat-square)
![Architecture](https://img.shields.io/badge/Architecture-Layered%20Modular%20API-0f766e?style=flat-square)
![Explainable AI](https://img.shields.io/badge/XAI%20Engine-Pre--Softmax%20Grad--CAM-0284c7?style=flat-square)
![Dataset](https://img.shields.io/badge/Kaggle%20Dataset-Rice%20Leaf%20Disease%20(~5900+%20Images)-20BEFF?style=flat-square&logo=kaggle&logoColor=white)
![Developer](https://img.shields.io/badge/Lead%20Developer-Melda%20Eliyana-15803d?style=flat-square)
![Institution](https://img.shields.io/badge/Institution-Universitas%20Bina%20Bangsa%20Getsempena-1e293b?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

<br/>

<!-- Animated Tech Icons Strip -->
<a href="https://skillicons.dev">
  <img src="https://skillicons.dev/icons?i=python,tensorflow,fastapi,opencv,sqlite,html,css,js,vscode,git,github,powershell" alt="Tech Stack Icons" />
</a>

<br/><br/>

<!-- Quick Navigation Anchor Bar -->
<p align="center">
  <a href="#1-ringkasan-eksekutif-proyek">Ringkasan Proyek</a> •
  <a href="#2-latar-belakang-landasan-teori--alasan-perancangan">Landasan & Teori</a> •
  <a href="#3-arsitektur-sistem--diagram-alur-kerja">Arsitektur Sistem</a> •
  <a href="#4-tech-stack-lengkap-bahasa-framework--library">Tech Stack</a> •
  <a href="#5-daftar-tools-perangkat-lunak--kredensial-wajib">Tools Wajib</a> •
  <a href="#6-struktur-lengkap-direktori--spesifikasi-setiap-file">Struktur File</a> •
  <a href="#7-basis-pengetahuan-agronomi--klasifikasi-keparahan">Basis Agronomi</a> •
  <a href="#8-analisis-komprehensif-kelebihan--kekurangan">Kelebihan & Kekurangan</a> •
  <a href="#9-panduan-instalasi-konfigurasi--eksekusi-lokal">Panduan Instalasi</a> •
  <a href="#10-spesifikasi-rest-api-v1--contoh-payload-json">Dokumentasi API</a> •
  <a href="#11-skema-database-sqlite--pengujian-otomatis-pytest">Database & Testing</a> •
  <a href="#12-panduan-troubleshooting-error-umum">Troubleshooting</a> •
  <a href="#13-profil-pengembang">Pengembang</a>
</p>

</div>

---

## 1. Ringkasan Eksekutif Proyek

**AgriVision Padi** adalah sistem cerdas berbasis *Computer Vision* dan *Explainable Artificial Intelligence (XAI)* yang dirancang untuk mendeteksi, membandingkan, mengukur tingkat keparahan, serta memberikan rekomendasi penanganan agronomis terhadap penyakit utama pada daun tanaman padi secara otomatis melalui analisis citra digital.

Sebagian besar sistem klasifikasi penyakit tanaman konvensional bekerja sebagai model kotak hitam (*black-box model*) yang hanya menghasilkan label prediksi tunggal tanpa transparansi alasan di balik keputusan tersebut. **AgriVision Padi** mengatasi keterbatasan tersebut dengan menggabungkan empat pilar rekayasa sistem kecerdasan buatan:

1. **Dual-Model Arena (Komparasi Arsitektur Secara Real-Time):** Mempertemukan dua keluarga arsitektur jaringan saraf tiruan mendalam—**ResNet50** (*Deep Residual Network*) dan **EfficientNetB0** (*Compound-Scaled Mobile/Edge Network*)—yang masing-masing dipasangkan dengan **Custom ANN Classifier Head**. Pengguna dapat mengamati perbandingan skor probabilitas, status konsensus antar-model, dan waktu komputasi dalam satuan milidetik (`ms`) pada satu citra yang sama.
2. **AI X-Ray (Pre-Softmax Logits Grad-CAM):** Menghasilkan peta panas (*heatmap*) visual berbasis *Gradient-weighted Class Activation Mapping* yang dihitung dari skor mentah sebelum lapisan *Softmax* (*pre-softmax logits*). Pendekatan ini mencegah hilangnya gradien akibat *Softmax Saturation* (`100%` confidence) sekaligus membuktikan bahwa model benar-benar memfokuskan perhatian pada area lesi bercak daun.
3. **Kalkulator Indeks Keparahan (*Severity Index Estimator*):** Mengukur rasio luas piksel dengan intensitas aktivasi tinggi pada peta panas Grad-CAM untuk mengategorikan tingkat serangan menjadi **Ringan (`< 15%`)**, **Sedang (`15% – 35%`)**, atau **Kritis (`> 35%`)**.
4. **Sistem Pendukung Keputusan Agronomis (*Actionable Treatment Engine*):** Mengintegrasikan hasil klasifikasi visual dengan basis pengetahuan fitopatologi terstruktur yang menyajikan identitas patogen ilmiah, ringkasan gejala klinis, estimasi dampak kerugian panen, tindakan kultur teknis/organik, rekomendasi bahan aktif terukur, dan strategi pencegahan lapangan.

### 🎯 Ruang Lingkup Empat Kelas Penyakit Daun Padi

| No | Label Dataset Kaggle | Nama Penyakit (Indonesia) | Agen Patogen Penyebab | Karakteristik Morfologi Gejala pada Daun Padi |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Bacterial Blight** | Hawar Daun Bakteri (*Kresek*) | Bakteri *Xanthomonas oryzae* pv. *oryzae* | Garis basah berwarna kekuningan hingga abu-abu di sepanjang tepi daun yang meluas ke arah pangkal daun dan mengering menyerupai daun terbakar. |
| **2** | **Blast** | Penyakit Blas Daun (*Leaf Blast*) | Jamur *Pyricularia oryzae* (*Magnaporthe oryzae*) | Bercak berbentuk belah ketupat (wajik) dengan kedua ujung meruncing, bagian tengah berwarna abu-abu keputihan, dan tepian cokelat kemerahan. |
| **3** | **Brown Spot** | Bercak Cokelat | Jamur *Bipolaris oryzae* (*Cochliobolus miyabeanus*) | Bercak berbentuk oval atau bulat menyerupai biji wijen berwarna cokelat tua yang umumnya dikelilingi lingkaran kuning (*chlorotic halo*). |
| **4** | **Tungro** | Penyakit Virus Tungro | *Rice Tungro Bacilliform Virus* (RTBV) & *RTSV* (Vektor: Wereng Hijau) | Perubahan warna daun muda menjadi kuning hingga jingga-oranye dimulai dari ujung daun, disertai pertumbuhan tanaman kerdil dan berkurangnya jumlah anakan. |

---

## 2. Latar Belakang, Landasan Teori & Alasan Perancangan

Perancangan setiap komponen pada **AgriVision Padi** didasarkan pada pertimbangan akademis, matematis, dan kebutuhan praktis di lapangan:

### 2.1 Urgensi Ketahanan Pangan & Deteksi Dini di Wilayah Agraris
Tanaman padi (*Oryza sativa* L.) merupakan komoditas pangan pokok utama di Aceh, Sumatra, dan seluruh Indonesia. Di tingkat budidaya lapangan, gejala awal infeksi penyakit daun sering kali sulit dibedakan secara kasat mata dari gangguan fisiologis biasa seperti kekurangan unsur hara Nitrogen, Kalium, atau stres air. Keterlambatan diagnosis pada fase vegetatif maupun generatif awal dapat mengakibatkan penurunan produktivitas gabah sekitar **30% hingga 50%**. Kehadiran alat bantu skrining cepat berbasis citra memungkinkan petani dan penyuluh pertanian mengambil langkah mitigasi sejak dini sebelum patogen menyebar luas melalui angin, air irigasi, maupun serangga vektor.

### 2.2 Landasan Matematis Pemilihan Arsitektur Hybrid CNN + Custom ANN
Dalam domain pengolahan citra digital (*Computer Vision*), pemilihan arsitektur jaringan saraf tiruan harus disesuaikan dengan struktur spasial data masukan:

* **Keterbatasan ANN (*Multilayer Perceptron*) Murni pada Data Citra:**
  Pada arsitektur ANN konvensional, citra berdimensi `(224, 224, 3)` harus diratakan (*flatten*) menjadi vektor satu dimensi berukuran `150.528` elemen sebelum masuk ke lapisan *Dense* pertama. Operasi perataan ini menghancurkan topologi spasial dua dimensi, sehingga jaringan kehilangan informasi hubungan geometris antar-piksel berdekatan (seperti sudut runcing bercak *Blast* atau pola garis tepi *Bacterial Blight*), serta memicu ledakan jumlah parameter yang rentan mengalami *overfitting*.
* **Ketidakefisienan GNN (*Graph Neural Network*) pada Citra Daun Tunggal:**
  GNN dirancang untuk data non-Euclidean yang memiliki struktur graf eksplisit (seperti jejaring sosial, ikatan molekul kimia, atau rute transportasi). Untuk menerapkan GNN pada foto daun, gambar harus terlebih dahulu dipecah menjadi ratusan *superpixel* (node) menggunakan algoritma segmentasi seperti SLIC dan dihubungkan berdasarkan kemiripan warna (edge). Proses prapemrosesan graf ini menambah latensi komputasi secara drastis tanpa memberikan peningkatan akurasi yang sebanding pada tugas klasifikasi citra tunggal.
* **Keunggulan Pendekatan Hybrid Transfer Learning (CNN Backbone + Custom ANN Head):**
  Sistem ini memisahkan tugas ekstraksi fitur spasial dan klasifikasi non-linear secara optimal:
  1. **Convolutional Backbone (`ResNet50` & `EfficientNetB0`):** Mengekstraksi peta fitur hierarkis—mulai dari deteksi tepi (*edge*), tekstur spora, hingga degradasi pigmen klorofil—menggunakan bobot pra-latih skala besar (*ImageNet*).
  2. **Global Average Pooling (GAP):** Mereduksi setiap peta fitur spasial $H \times W \times C$ menjadi vektor ringkas berdimensi $1 \times 1 \times C$ tanpa parameter tambahan yang rentan *overfitting*.
  3. **Custom ANN Classifier Head:** Memproses vektor fitur hasil GAP melalui lapisan saraf tiruan terstruktur:
     $$\mathbf{z}_1 = \text{ReLU}\left(\text{BatchNorm}(\mathbf{W}_1 \mathbf{x} + \mathbf{b}_1)\right), \quad \mathbf{h}_1 = \text{Dropout}_{0.4}(\mathbf{z}_1)$$
     $$\mathbf{z}_2 = \text{ReLU}(\mathbf{W}_2 \mathbf{h}_1 + \mathbf{b}_2), \quad \mathbf{h}_2 = \text{Dropout}_{0.3}(\mathbf{z}_2)$$
     $$\hat{\mathbf{y}} = \text{Softmax}(\mathbf{W}_3 \mathbf{h}_2 + \mathbf{b}_3)$$

### 2.3 Landasan Komparasi ResNet50 vs EfficientNetB0
Mengadu dua arsitektur berbeda pada dataset dan split validasi yang identik (`SEED = 42`) memberikan wawasan empiris mengenai pertukaran (*trade-off*) antara **kapasitas representasi fitur** dan **efisiensi latensi**:

| Aspek Perbandingan | ResNet50 + Custom ANN | EfficientNetB0 + Custom ANN |
| :--- | :--- | :--- |
| **Paradigma Desain** | *Deep Residual Learning* dengan koneksi pintas (*identity skip connections*) untuk mencegah *vanishing gradient*. | *Compound Model Scaling* yang menyeimbangkan kedalaman (*depth*), lebar (*width*), dan resolusi secara seragam. |
| **Karakteristik Parameter** | Kapasitas parameter lebih besar (~24 juta parameter); sangat kuat menangkap variasi tekstur bercak kompleks. | Arsitektur jauh lebih ringkas (~4,4 juta parameter) berbasis *Mobile Inverted Bottleneck (MBConv)*. |
| **Peran dalam Sistem** | **Model Diagnosis Utama & Sumber Grad-CAM** karena stabilitas representasi fitur spasialnya pada lapisan konvolusi akhir (`conv5_block3_out`). | **Model Pembanding Cepat (*Lightweight Challenger*)** untuk mengukur konsensus prediksi dan kecepatan inferensi (`ms`). |

### 2.4 Formulasi Pre-Softmax Logits Grad-CAM (Anti-Saturasi)
Untuk menghasilkan visualisasi **AI X-Ray** yang tetap akurat meskipun tingkat kepercayaan model mencapai `100%`, modul `gradcam_service.py` menghitung gradien skor kelas $y^c$ **sebelum fungsi aktivasi Softmax** (*raw logits*) terhadap aktivasi peta fitur konvolusi terakhir $A^k$:

$$\alpha_k^c = \frac{1}{Z} \sum_{i} \sum_{j} \frac{\partial y^c_{\text{logit}}}{\partial A_{ij}^k}$$

$$L_{\text{Grad-CAM}}^c = \text{ReLU}\left( \sum_{k} \alpha_k^c A^k \right)$$

Dengan menggunakan $y^c_{\text{logit}} = \mathbf{w}_c^\top \mathbf{h}_2 + b_c$ alih-alih probabilitas pasca-Softmax $P(c)$, turunan gradien $\frac{\partial y^c_{\text{logit}}}{\partial A_{ij}^k}$ tidak pernah mengalami penyusutan nol akibat saturasi eksponensial, sehingga lokasi bercak daun selalu terpetakan dengan tajam.

---

## 3. Arsitektur Sistem & Diagram Alur Kerja

### 3.1 Diagram Arsitektur End-to-End (Offline Training & Online Inference)

```mermaid
flowchart TD
    subgraph OFFLINE["1. PIPELINE AKUISISI DATA, TRAINING & EVALUASI MODEL (LOKAL GPU)"]
        A[("Kaggle API\nRice Leaf Disease Dataset")] --> B["scripts/download_dataset.py\nAudit Integritas Citra & Hapus File Korup"]
        B --> C["Data Augmentation Pipeline\nRandomFlip, Rotation, Zoom, Contrast"]
        C --> D1["Backbone 1: ResNet50\n+ Custom ANN Classifier Head"]
        C --> D2["Backbone 2: EfficientNetB0\n+ Custom ANN Classifier Head"]
        D1 --> E["Two-Stage Training Strategy\nTahap 1: ANN Head (lr=1e-3)\nTahap 2: Fine-Tuning 30 Layer (lr=1e-5)"]
        D2 --> E
        E --> F[("Artefak Terlatih (backend/models/)\nresnet50_padi.keras\nefficientnetb0_padi.keras\nclass_indices.json\nevaluation_metrics.json")]
    end

    subgraph ONLINE["2. SERVER REST API & DASHBOARD INFERENSI REAL-TIME"]
        U["Pengguna Unggah Foto Daun\n(Drag & Drop / Uji Sampel Cepat)"] --> API["POST /api/v1/predict\nFastAPI Endpoint"]
        API --> IMG["Image Processor (OpenCV)\nValidasi Format, BGR->RGB & Resize 224x224"]
        IMG --> INF1["Inferensi ResNet50\nProbabilitas + Latensi (ms)"]
        IMG --> INF2["Inferensi EfficientNetB0\nProbabilitas + Latensi (ms)"]
        INF1 --> GC["Pre-Softmax Grad-CAM\nHeatmap AI X-Ray + Luas Aktivasi Bercak (%)"]
        GC --> SEV["Severity Service\nRingan (<15%) | Sedang (15-35%) | Kritis (>35%)"]
        INF1 & INF2 --> CONS["Consensus Checker\nStatus Sepakat vs Berbeda"]
        SEV & CONS --> DB[("SQLite Database\nagrivision_history.db")]
        SEV & CONS --> TRT["Treatment Service\ntreatment_db.json"]
        TRT & DB --> UI["Web Dashboard Interaktif\nAI X-Ray Slider, Chart.js & Panduan Agronomi"]
    end

    F -.->|Dimuat Sekali ke RAM saat Startup| INF1
    F -.->|Dimuat Sekali ke RAM saat Startup| INF2
```

### 3.2 Diagram Urutan Interaksi (*Sequence Diagram*)

```mermaid
sequenceDiagram
    autonumber
    actor User as Pengguna (Browser)
    participant FE as Frontend Dashboard (ES6 JS)
    participant API as FastAPI Router (/api/v1)
    participant ENG as Inference Engine (TF/Keras)
    participant XAI as Grad-CAM & Severity Service
    participant DB as SQLite & Treatment DB

    User->>FE: Pilih/Seret Foto Daun Padi atau Klik Sampel
    FE->>API: Kirim Multipart Form-Data (POST /api/v1/predict)
    API->>ENG: Validasi MIME & Ukuran File (< 10 MB)
    ENG->>ENG: Konversi BGR ke RGB & Resize ke (1, 224, 224, 3)
    ENG->>ENG: Eksekusi ResNet50 & EfficientNetB0 + Catat Waktu (ms)
    ENG->>XAI: Hitung Gradien Pre-Softmax Logits pada Layer Konvolusi Akhir
    XAI-->>ENG: Kembalikan Overlay Heatmap (Base64) & Rasio Bercak (%)
    ENG->>DB: Simpan Riwayat ke SQLite & Ambil Panduan Penanganan JSON
    DB-->>API: Objek ScanHistory + TreatmentGuide
    API-->>FE: Respons JSON Lengkap (PredictionResponse)
    FE-->>User: Render Kartu Diagnosis, Slider X-Ray, Grafik Arena & Solusi
```

### 3.3 Arsitektur Lapisan Backend (*Layered Modular Architecture*)

```mermaid
graph LR
    Client["Browser Frontend\n(HTML/CSS/JS)"] <-->|HTTP / JSON| Main["app/main.py\n(FastAPI + CORS + Static)"]
    Main --> Router["app/api/v1/router.py"]
    Router --> EP1["endpoints_predict.py"]
    Router --> EP2["endpoints_history.py"]
    Router --> EP3["endpoints_system.py"]
    EP1 --> Engine["services/inference_engine.py"]
    Engine --> Loader["services/model_loader.py"]
    Engine --> ImgProc["services/image_processor.py"]
    Engine --> GradCAM["services/gradcam_service.py"]
    Engine --> Severity["services/severity_service.py"]
    Engine --> Treatment["services/treatment_service.py"]
    EP1 & EP2 --> ORM["db/models_orm.py\n(SQLAlchemy + SQLite)"]
    Treatment --> JSONDB["data/treatment_db.json"]
```

---

## 4. Tech Stack Lengkap: Bahasa, Framework & Library

Seluruh komponen teknologi yang digunakan dalam pembangunan **AgriVision Padi** dirinci pada tabel berikut:

| Lapisan Teknologi | Nama Teknologi / Library | Versi | Bahasa | Peran & Tanggung Jawab Spesifik |
| :--- | :--- | :---: | :---: | :--- |
| **Bahasa Pemrograman Utama** | **Python** | `3.11+` | Python | Bahasa inti untuk pemrosesan citra, *deep learning*, skrip otomasi, *unit testing*, dan REST API. |
| **Deep Learning Engine** | **TensorFlow** | `2.18.0` | Python / C++ | Eksekusi graf komputasi tensor, akselerasi GPU CUDA, dan diferensiasi otomatis `tf.GradientTape`. |
| **High-Level Neural API** | **Keras** | `3.x (TF)` | Python | Konstruksi arsitektur *Functional API* (`ResNet50`, `EfficientNetB0`), *Data Augmentation*, dan *Callbacks*. |
| **Backend Web Framework** | **FastAPI** | `0.115.6` | Python | Penyedia *endpoint* REST API asinkron berkecepatan tinggi dengan validasi tipe otomatis dan Swagger UI. |
| **ASGI Web Server** | **Uvicorn** | `0.34.0` | Python | Server HTTP berkinerja tinggi berbasis `uvloop`/`watchfiles` untuk menjalankan aplikasi FastAPI. |
| **Multipart File Handler** | **python-multipart** | `0.0.20` | Python | Memproses unggahan berkas biner (`UploadFile`) melalui protokol `multipart/form-data`. |
| **Schema & Settings Validation** | **Pydantic & Pydantic-Settings** | `2.10.4` | Python | Validasi struktur *payload* JSON API dan pemuatan konfigurasi terpusat dari berkas `.env`. |
| **Environment Loader** | **python-dotenv** | `1.0.1` | Python | Memuat variabel lingkungan (`KAGGLE_API_TOKEN`, `KAGGLEHUB_CACHE`) pada skrip lokal. |
| **Database ORM** | **SQLAlchemy** | `2.0.36` | Python | Pemetaan objek-relasional (*ORM*) untuk menyimpan dan mengambil riwayat diagnosis dari SQLite. |
| **Relational Database** | **SQLite** | `3.x` | SQL | Penyimpanan data riwayat pemindaian lokal berbasis berkas tunggal (`agrivision_history.db`). |
| **Computer Vision Library** | **OpenCV (`opencv-python-headless`)** | `4.10.0.84` | Python / C++ | Dekode gambar dari memori, konversi ruang warna BGR-RGB, interpolasi *resizing*, dan pemetaan warna `COLORMAP_JET`. |
| **Image Manipulation** | **Pillow (PIL)** | `11.0.0` | Python | Verifikasi integritas berkas citra (`img.verify()`) saat proses audit dataset Kaggle. |
| **Dataset Acquisition** | **kagglehub** | `0.3.6` | Python | Mengunduh dan menyinkronkan dataset publik Kaggle langsung ke direktori cache Drive D:. |
| **Numerical Computing** | **NumPy** | `2.0.2` | Python / C | Operasi matriks multidimensi, normalisasi array piksel `float32`, dan kalkulasi rasio piksel bercak. |
| **Evaluation & Metrics** | **Scikit-Learn** | `1.6.0` | Python | Perhitungan *Classification Report* (*Precision, Recall, F1-Score*) dan *Confusion Matrix*. |
| **Static Plotting (Docs)** | **Matplotlib & Seaborn** | `3.10 / 0.13` | Python | Pembuatan grafik distribusi dataset, kurva akurasi/loss per epoch, dan *heatmap* Confusion Matrix 300 DPI. |
| **Frontend Structure** | **HTML5** | Standar W3C | HTML | Struktur semantik antarmuka dashboard web yang aksesibel dan terorganisir. |
| **Frontend Styling** | **Modular CSS3** | Standar W3C | CSS | Desain responsif berbasis CSS Custom Properties (`variables.css`) dan tata letak cetak (`print.css`). |
| **Frontend Logic** | **Vanilla JavaScript (ES6+)** | ES2022 | JavaScript | Arsitektur JS modular (*UploadHandler*, *XraySlider*, *ChartsManager*, *HistoryManager*, *ReportExporter*). |
| **Interactive Web Charts** | **Chart.js** | `4.4.7` | JavaScript | Rendering grafik batang interaktif perbandingan probabilitas empat kelas antara dua model AI. |
| **Automated Testing** | **Pytest & HTTPX** | `8.3.4 / 0.28` | Python | Kerangka kerja pengujian otomatis untuk memvalidasi *endpoint* API dan modul pemrosesan citra. |

---

## 5. Daftar Tools, Perangkat Lunak & Kredensial Wajib

Sebelum melakukan instalasi dan menjalankan proyek **AgriVision Padi** di komputer Windows, pastikan seluruh perangkat lunak, ekstensi, dan akun kredensial berikut sudah terpasang dan siap digunakan:

### 5.1 Perangkat Lunak & Lingkungan Pengembangan

| No | Nama Tool / Software | Kategori | Spesifikasi / Versi Disarankan | Fungsi & Alasan Kebutuhan | Tautan Unduhan Resmi |
| :-: | :--- | :---: | :---: | :--- | :--- |
| **1** | **Visual Studio Code (VS Code)** | IDE Utama | Versi Terbaru (Windows x64) | Editor kode utama untuk mengelola struktur file modular, menjalankan skrip Python, dan mengakses terminal PowerShell terintegrasi. | [code.visualstudio.com](https://code.visualstudio.com/) |
| **2** | **Miniconda / Anaconda** | Environment Manager | Python `3.11` (`cuda2050`) | Mengisolasi seluruh paket proyek dalam environment terpisah (`cuda2050`) agar tidak merusak konfigurasi Python sistem Windows. | [docs.conda.io](https://docs.conda.io/en/latest/miniconda.html) |
| **3** | **NVIDIA CUDA Toolkit & cuDNN** *(Direkomendasikan)* | GPU Runtime | CUDA `11.8` / `12.x` | Mengakselerasi operasi konvolusi dan *backpropagation* pada GPU NVIDIA (misalnya RTX 2050) saat menjalankan `train_models.py`. | [developer.nvidia.com/cuda-toolkit](https://developer.nvidia.com/cuda-toolkit) |
| **4** | **Git for Windows** | Version Control | `2.40+` | Mengelola kontrol versi kode sumber dan melakukan *push* proyek ke repositori GitHub. | [git-scm.com/download/win](https://git-scm.com/download/win) |
| **5** | **Browser Modern** | Web Client | Chrome / Edge / Firefox | Menampilkan antarmuka dashboard web (`http://127.0.0.1:8000`), menjalankan *slider* AI X-Ray, dan mencetak laporan PDF. | — |

### 5.2 Ekstensi VS Code yang Direkomendasikan

| No | Nama Ekstensi VS Code | Publisher | Kegunaan dalam Proyek |
| :-: | :--- | :--- | :--- |
| **1** | **Python** | Microsoft | Menyediakan *IntelliSense*, *auto-complete*, pemilihan interpreter `cuda2050`, dan *debugging*. |
| **2** | **Jupyter** | Microsoft | Memungkinkan pembukaan dan eksekusi seluruh file `.ipynb` di dalam folder `notebooks/` langsung di VS Code. |
| **3** | **PowerShell** | Microsoft | Mendukung eksekusi skrip otomasi `start_app.ps1` dengan penyorotan sintaks yang akurat. |
| **4** | **SQLite Viewer** | Florian Klampfer | Memudahkan inspeksi isi tabel `scan_history` pada file `backend/storage/agrivision_history.db` secara visual. |

### 5.3 Akun & Kredensial Eksternal yang Harus Didapatkan

1. **Akun Kaggle & API Token (`KGAT_...` atau `kaggle.json`):**
   * **Cara Mendapatkan:** Masuk ke akun [Kaggle](https://www.kaggle.com/) $\rightarrow$ buka menu **Settings** $\rightarrow$ bagian **API** $\rightarrow$ klik **Create New Token**.
   * **Kegunaan:** Diperlukan oleh skrip `scripts/download_dataset.py` dan `scripts/train_models.py` untuk mengunduh dataset *Rice Leaf Disease Image* (`nirmalsankalana/rice-leaf-disease-image`) secara terprogram.
2. **Akun GitHub:**
   * **Kegunaan:** Digunakan untuk menyimpan kode sumber, dokumentasi, dan grafik evaluasi portofolio proyek.

---

## 6. Struktur Lengkap Direktori & Spesifikasi Setiap File

Proyek **AgriVision Padi** diorganisasikan ke dalam **5 modul utama** dengan total lebih dari **50 berkas terstruktur**:

```text
agrivision-padi/
│
├── .env                                            # Konfigurasi environment lokal aktif (Token Kaggle, Cache Dir, Port)
├── .env.example                                    # Template konfigurasi environment aman untuk kolaborator/GitHub
├── .gitignore                                      # Aturan pengecualian file berat (.keras, dataset_cache, .db, .env)
├── LICENSE                                         # Dokumen lisensi perangkat lunak terbuka (MIT License)
├── README.md                                       # Dokumentasi lengkap proyek (file ini)
├── start_app.ps1                                   # Skrip otomasi PowerShell untuk menyalakan server FastAPI
│
├── dataset_cache/                                  # [Otomatis dibuat] Direktori penyimpanan cache dataset Kaggle (Drive D:)
│
├── notebooks/                                      # [MODUL 1: EKSPERIMEN INTERAKTIF JUPYTER]
│   ├── 01_eda_dan_analisis_dataset.ipynb           # Eksplorasi distribusi kelas & audit kualitas citra
│   ├── 02_eksperimen_augmentasi_citra.ipynb        # Uji visual transformasi Data Augmentation
│   ├── 03_training_resnet50_ann.ipynb              # Eksperimen pelatihan arsitektur ResNet50 + Custom ANN
│   ├── 04_training_efficientnetb0_ann.ipynb        # Eksperimen pelatihan arsitektur EfficientNetB0 + Custom ANN
│   ├── 05_evaluasi_komparatif_dan_gradcam.ipynb    # Komparasi metrik evaluasi & pengujian heatmap Grad-CAM
│   └── 06_ekspor_artefak_dan_sampel.ipynb          # Pengemasan bobot model & sampel uji
│
├── scripts/                                        # [MODUL 2: SKRIP OTOMASI PIPELINE LOKAL]
│   ├── download_dataset.py                         # Pengunduh dataset Kaggle, pembersih gambar rusak, & generator plot EDA
│   ├── train_models.py                             # Pipeline training 2 tahap (Transfer Learning + Fine-Tuning) kedua model
│   ├── evaluate_and_export.py                      # Generator grafik evaluasi, metrik JSON, & 4 foto sampel uji frontend
│   ├── check_environment.py                        # Utilitas diagnostik versi pustaka & kelengkapan artefak .keras
│   ├── clean_storage.py                            # Utilitas pembersih file sementara pada direktori storage/
│   └── test_api_batch.py                           # Skrip pengujian otomatis endpoint prediksi secara batch
│
├── backend/                                        # [MODUL 3: SERVER REST API FASTAPI]
│   ├── requirements.txt                            # Daftar seluruh pustaka Python beserta versi spesifiknya
│   ├── pytest.ini                                  # Konfigurasi pengujian otomatis backend
│   │
│   ├── app/                                        # Paket kode sumber utama aplikasi server
│   │   ├── __init__.py                             # Penanda paket modul Python
│   │   ├── main.py                                 # Entry point FastAPI, konfigurasi CORS, lifespan startup, & static server
│   │   │
│   │   ├── core/                                   # Lapisan konfigurasi & penanganan kesalahan terpusat
│   │   │   ├── __init__.py
│   │   │   ├── config.py                           # Pembaca parameter .env, path direktori, & ambang batas keparahan
│   │   │   ├── logging_config.py                   # Standarisasi format log aktivitas server
│   │   │   └── exceptions.py                       # Definisi custom exception (ModelNotReadyError, InvalidImageError)
│   │   │
│   │   ├── api/                                    # Lapisan routing HTTP REST API
│   │   │   ├── __init__.py
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── router.py                       # Penggabung seluruh rute API versi 1 (/api/v1)
│   │   │       ├── endpoints_predict.py            # POST /predict — unggah citra & jalankan diagnosis lengkap
│   │   │       ├── endpoints_history.py            # GET & DELETE /history — kelola riwayat pemindaian SQLite
│   │   │       └── endpoints_system.py             # GET /health & /model-metrics — status model & skor evaluasi
│   │   │
│   │   ├── schemas/                                # Kontrak skema validasi data (Pydantic)
│   │   │   ├── __init__.py
│   │   │   ├── prediction_schema.py                # Struktur JSON hasil dua model, Grad-CAM, keparahan, & solusi
│   │   │   └── history_schema.py                   # Struktur JSON item riwayat pemindaian
│   │   │
│   │   ├── db/                                     # Lapisan persistensi database SQLite
│   │   │   ├── __init__.py
│   │   │   ├── database.py                         # Konfigurasi engine SQLAlchemy & session manager
│   │   │   └── models_orm.py                       # Definisi tabel ORM ScanHistory
│   │   │
│   │   ├── services/                               # Lapisan layanan logika bisnis & komputasi AI
│   │   │   ├── __init__.py
│   │   │   ├── model_loader.py                     # Singleton pemuat model .keras & class_indices.json ke RAM
│   │   │   ├── image_processor.py                  # Validasi citra, konversi BGR-RGB, & resizing 224x224
│   │   │   ├── inference_engine.py                 # Eksekutor inferensi paralel, pengukur latensi (ms), & cek konsensus
│   │   │   ├── gradcam_service.py                  # Generator peta panas Pre-Softmax Grad-CAM (AI X-Ray)
│   │   │   ├── severity_service.py                 # Kalkulator persentase luas bercak & kategori keparahan
│   │   │   └── treatment_service.py                # Pencocokan diagnosis dengan database penanganan agronomi
│   │   │
│   │   └── data/                                   # Basis pengetahuan statis agronomi
│   │       ├── treatment_db.json                   # Kamus gejala, patogen ilmiah, dampak, tindakan organik, & bahan aktif
│   │       └── disease_glossary.json               # Glosarium istilah fitopatologi & metrik evaluasi AI
│   │
│   ├── models/                                     # Penyimpanan bobot model terlatih & metadata kelas
│   │   ├── .gitkeep
│   │   ├── resnet50_padi.keras                     # [Hasil Training] Bobot model utama ResNet50 + Custom ANN
│   │   ├── efficientnetb0_padi.keras               # [Hasil Training] Bobot model pembanding EfficientNetB0 + Custom ANN
│   │   ├── class_indices.json                      # [Hasil Training] Peta indeks numerik ke nama penyakit
│   │   ├── evaluation_metrics.json                 # [Hasil Evaluasi] Ringkasan akurasi, Macro F1-Score, & waktu training
│   │   └── training_histories.pkl                  # [Hasil Training] Riwayat akurasi & loss per epoch
│   │
│   ├── storage/                                    # Penyimpanan data runtime lokal
│   │   ├── uploads/                                # Direktori singgah unggahan sementara
│   │   ├── gradcam_outputs/                        # Direktori arsip gambar overlay Grad-CAM
│   │   └── agrivision_history.db                   # [Otomatis dibuat] Database SQLite riwayat diagnosis
│   │
│   └── tests/                                      # Pengujian otomatis kualitas perangkat lunak (Pytest)
│       ├── __init__.py
│       ├── conftest.py                             # Konfigurasi fixture FastAPI TestClient
│       ├── test_health_endpoint.py                 # Pengujian kesehatan server & status model
│       ├── test_image_processor.py                 # Pengujian validasi gambar valid vs file korup
│       └── test_predict_endpoint.py                # Pengujian integrasi endpoint prediksi
│
├── frontend/                                       # [MODUL 4: ANTARMUKA WEB DASHBOARD INTERAKTIF]
│   ├── index.html                                  # Kerangka utama halaman web dashboard
│   │
│   └── assets/
│       ├── css/                                    # Stylesheet modular berbasis CSS Variables
│       │   ├── variables.css                       # Token warna agritech, tipografi, radius, & bayangan
│       │   ├── base.css                            # Reset layout, grid responsif, & utilitas tampilan
│       │   ├── components.css                      # Styling kartu, dropzone, slider AI X-Ray, & daftar riwayat
│       │   └── print.css                           # Aturan tata letak bersih saat mencetak laporan diagnosis ke PDF
│       │
│       ├── js/                                     # Modul logika frontend (Vanilla ES6+ JavaScript)
│       │   ├── config.js                           # Konfigurasi base URL endpoint REST API
│       │   ├── api_client.js                       # Pembungkus komunikasi HTTP (fetch) & penanganan error
│       │   ├── upload_handler.js                   # Pengelola drag-and-drop file, validasi, & pratinjau citra
│       │   ├── xray_slider.js                      # Pengendali slider interaktif perbandingan foto asli vs Grad-CAM
│       │   ├── charts_manager.js                   # Penggambar grafik batang perbandingan probabilitas (Chart.js)
│       │   ├── history_manager.js                  # Pengelola tampilan & penghapusan riwayat pemindaian SQLite
│       │   ├── report_exporter.js                  # Fitur cetak laporan diagnosis lapangan
│       │   └── app.js                              # Koordinator utama siklus hidup antarmuka web
│       │
│       └── images/
│           ├── logo_agrivision.svg                 # Aset logo vektor aplikasi
│           └── sample_leaves/                      # 4 foto sampel bawaan untuk fitur "Uji Sampel Cepat"
│               ├── bacterial_blight.jpg
│               ├── blast.jpg
│               ├── brown_spot.jpg
│               └── tungro.jpg
│
└── docs/                                           # [MODUL 5: DOKUMENTASI TEKNIS & GRAFIK EVALUASI]
    ├── arsitektur_sistem.md                        # Penjelasan mendalam rancangan arsitektur sistem
    ├── panduan_instalasi_dan_penggunaan.md         # Manual operasional lengkap
    └── hasil_evaluasi/                             # Grafik resolusi tinggi (300 DPI) untuk laporan & presentasi
        ├── distribusi_dataset_padi.png
        ├── kurva_training_resnet_vs_effnet.png
        └── confusion_matrix_resnet50.png
```

### 6.1 Matriks Spesifikasi Detail Seluruh File

| Path File | Peran & Tanggung Jawab Teknis | Input Utama | Output / Efek Sistem |
| :--- | :--- | :--- | :--- |
| **`.env` & `.env.example`** | Menyimpan parameter sensitif dan konfigurasi runtime (`KAGGLE_API_TOKEN`, `KAGGLEHUB_CACHE`, `IMAGE_SIZE`, `MAX_UPLOAD_MB`). | Konfigurasi pengguna | Variabel lingkungan yang dibaca oleh `config.py` dan `scripts/`. |
| **`.gitignore`** | Mencegah berkas biner besar (`.keras`, `dataset_cache/`), database lokal (`.db`), dan kredensial `.env` terunggah ke GitHub. | Pola path file | Repositori Git tetap ringan, cepat, dan aman dari kebocoran token. |
| **`start_app.ps1`** | Skrip otomasi PowerShell untuk berpindah ke `backend/` dan menjalankan `uvicorn` menggunakan interpreter environment `cuda2050`. | Eksekusi terminal | Server aktif pada `http://127.0.0.1:8000` dengan fitur *auto-reload*. |
| **`scripts/download_dataset.py`** | Mengunduh dataset Kaggle ke `D:/agrivision-padi/dataset_cache`, memverifikasi setiap citra dengan `Image.verify()`, menghapus file korup, dan membuat grafik batang distribusi kelas. | Token API Kaggle | Dataset terverifikasi di Drive D: & `docs/hasil_evaluasi/distribusi_dataset_padi.png`. |
| **`scripts/train_models.py`** | Membangun dan melatih **ResNet50 + Custom ANN** serta **EfficientNetB0 + Custom ANN** dalam 2 tahap (*Transfer Learning* 8 epoch + *Fine-Tuning* 4 epoch pada 30 lapisan teratas). | Citra latih & validasi (80:20) | `resnet50_padi.keras`, `efficientnetb0_padi.keras`, `class_indices.json`, `training_histories.pkl`. |
| **`scripts/evaluate_and_export.py`** | Mengevaluasi kedua model pada set validasi, menghitung *Classification Report* & *Confusion Matrix*, mengekspor grafik 300 DPI, serta menyalin 4 foto sampel uji ke `frontend/`. | Model `.keras` & `val_ds` | Grafik evaluasi di `docs/hasil_evaluasi/`, `evaluation_metrics.json`, & 4 foto sampel `.jpg`. |
| **`scripts/check_environment.py`** | Memeriksa ketersediaan versi Python, pustaka (`fastapi`, `tensorflow`, `cv2`, `kagglehub`, `sklearn`), serta keberadaan 4 artefak model di `backend/models/`. | Lingkungan Python | Laporan diagnostik kesiapan sistem di terminal. |
| **`scripts/clean_storage.py`** | Menghapus berkas unggahan sementara dan gambar overlay lama di `backend/storage/` tanpa menghapus `.gitkeep`. | Direktori `storage/` | Ruang penyimpanan lokal bersih kembali. |
| **`backend/app/main.py`** | Titik masuk utama aplikasi FastAPI; mengatur `lifespan` pemuatan model saat startup, *middleware* CORS, *routing* `/api/v1`, serta penyajian berkas statis `frontend/`. | Permintaan HTTP masuk | Layanan web terpadu (API + Dashboard) pada satu port (`8000`). |
| **`backend/app/core/config.py`** | Kelas `Settings` berbasis `BaseSettings` yang memusatkan seluruh konstanta path direktori, resolusi input (`224`), dan ambang batas keparahan (`15.0%` & `35.0%`). | File `.env` | Objek konfigurasi `settings` bertipe aman (*type-safe*). |
| **`backend/app/core/exceptions.py`** | Mendefinisikan kelas pengecualian khusus `ModelNotReadyError` (HTTP 503) dan `InvalidImageError` (HTTP 400). | Kondisi error runtime | Penanganan kesalahan terstruktur dengan pesan informatif ke klien. |
| **`backend/app/schemas/prediction_schema.py`** | Mendefinisikan kontrak skema Pydantic: `ModelPredictionDetail`, `SeverityAnalysis`, `TreatmentGuide`, dan `PredictionResponse`. | Dictionary hasil inferensi | Respons JSON tervalidasi ketat dan terdokumentasi di Swagger UI. |
| **`backend/app/db/database.py` & `models_orm.py`** | Mengonfigurasi koneksi SQLite via SQLAlchemy dan mendefinisikan tabel `scan_history` untuk mencatat setiap riwayat diagnosis. | Sesi transaksi DB | Berkas `backend/storage/agrivision_history.db`. |
| **`backend/app/services/model_loader.py`** | Pola *Singleton* (`ModelRegistry`) yang memuat kedua model `.keras` ke memori RAM satu kali saat server menyala agar prediksi berikutnya berjalan cepat. | File `.keras` & `.json` | Objek `registry.resnet_model` dan `registry.effnet_model` siap pakai. |
| **`backend/app/services/image_processor.py`** | Mendekode byte gambar unggahan via OpenCV, mengubah ruang warna BGR ke RGB, me-resize ke `224x224`, dan menyandikan gambar asli ke Base64. | Bytes gambar mentah | Tensor `(1, 224, 224, 3)` + array BGR asli + string Data URL Base64. |
| **`backend/app/services/inference_engine.py`** | Mengoordinasikan prediksi pada ResNet50 dan EfficientNetB0, menghitung waktu inferensi (`ms`), mengecek konsensus, memanggil Grad-CAM, dan menyimpan ke SQLite. | Bytes gambar & sesi DB | Objek lengkap `PredictionResponse`. |
| **`backend/app/services/gradcam_service.py`** | Menghitung gradien *Pre-Softmax Logits* pada lapisan konvolusi terakhir (`conv5_block3_out`), membentuk *heatmap* `COLORMAP_JET`, dan menghitung persentase area aktivasi (`> 0.45`). | Model, tensor input, BGR asli | Gambar overlay Grad-CAM Base64 & persentase luas area bercak. |
| **`backend/app/services/severity_service.py`** | Mengonversi persentase luas area aktivasi bercak menjadi kategori keparahan (`Ringan`, `Sedang`, `Kritis`) beserta kode warna indikator UI. | Nilai float persentase | Objek `SeverityAnalysis`. |
| **`backend/app/services/treatment_service.py`** | Menormalisasi label kelas prediksi dan mencocokkannya dengan basis data solusi agronomi di `backend/app/data/treatment_db.json`. | String label kelas | Objek `TreatmentGuide` lengkap. |
| **`frontend/index.html`** | Struktur antarmuka web yang memuat *topbar* status server, area unggah *drag-and-drop*, panel riwayat SQLite, kartu diagnosis, *slider* AI X-Ray, grafik arena, dan panduan agronomi. | Aset CSS & JS | Halaman dashboard interaktif pengguna. |
| **`frontend/assets/js/xray_slider.js`** | Mengatur mekanisme perbandingan *before-after slider* secara halus antara citra daun asli dan peta panas Grad-CAM. | Geseran input `range` | Perubahan lebar klip overlay dan posisi garis pemisah secara *real-time*. |
| **`frontend/assets/js/charts_manager.js`** | Menggunakan `Chart.js` untuk merender grafik batang berdampingan yang membandingkan distribusi probabilitas kedua model AI. | Objek probabilitas 2 model | Visualisasi grafik batang responsif pada kanvas dashboard. |
| **`frontend/assets/js/history_manager.js`** | Mengambil daftar riwayat pemindaian terakhir dari `/api/v1/history` dan menangani penghapusan riwayat via tombol hapus. | Respons JSON riwayat | Daftar kartu riwayat diagnosis pada bilah samping kiri. |

---

## 7. Basis Pengetahuan Agronomi & Klasifikasi Keparahan

### 7.1 Matriks Penanganan Lapangan (`treatment_db.json`)

Sistem memetakan setiap hasil diagnosis ke rekomendasi tindakan terukur yang terbagi menjadi langkah kultur teknis/organik dan pengendalian bahan aktif:

| Penyakit Terdeteksi | Tindakan Kultur Teknis & Organik | Rekomendasi Bahan Aktif Terukur | Strategi Pencegahan Jangka Panjang |
| :--- | :--- | :--- | :--- |
| **Bacterial Blight** (*Kresek*) | • Kurangi pupuk Nitrogen (Urea) berlebih dan imbangi dengan Kalium (KCl).<br>• Terapkan pengairan berselang (*intermittent irrigation*).<br>• Aplikasikan agen hayati *Corynebacterium* atau *Paenibacillus polymyxa*. | • Bakterisida berbahan aktif **Tembaga Hidroksida** (*Copper Hydroxide*).<br>• **Asam Oksolinat** (*Oxolinic Acid*) sesuai dosis anjuran.<br>• **Streptomisin Sulfat** (khusus serangan berat dengan pengawasan penyuluh). | • Gunakan varietas tahan HDB seperti **Inpari 32** atau **Ciherang**.<br>• Hindari pemotongan ujung bibit saat pindah tanam agar tidak membuka luka masuk bakteri. |
| **Blast** (*Blas Daun*) | • Benamkan atau bakar jerami sisa panen yang terinfeksi spora.<br>• Terapkan sistem tanam **Jajar Legowo** untuk memperbaiki sirkulasi udara.<br>• Gunakan agen hayati *Trichoderma harzianum* atau *Pseudomonas fluorescens*. | • Fungisida berbahan aktif **Trisiklazol** (*Tricyclazole*).<br>• **Isoprotiolan** (*Isoprothiolane*) atau **Azoksistrobin**.<br>• Kombinasi **Difenokonazol + Propikonazol**. | • Lakukan perlakuan benih (*seed treatment*) sebelum persemaian.<br>• Hindari jarak tanam terlalu rapat di lahan dengan kelembapan tinggi. |
| **Brown Spot** (*Bercak Cokelat*) | • Tambahkan bahan organik, pupuk Kalium (K), dan unsur Silika (Si) pada tanah.<br>• Perbaiki drainase sawah untuk mencegah stres air.<br>• Semprotkan mikroorganisme pengurai spora secara berkala. | • Fungisida berbahan aktif **Mankozeb 80%**.<br>• **Propineb** atau **Karbendazim**.<br>• **Iprodion** pada fase bunting hingga keluar malai. | • Rendam benih dalam air hangat ($53^\circ\text{C} - 54^\circ\text{C}$ selama 15 menit) sebelum semai.<br>• Terapkan pemupukan berimbang berbasis uji kesuburan tanah sawah. |
| **Tungro** (*Virus Tungro*) | • Lakukan eradikasi selektif (cabut dan benamkan tanaman bergejala segera).<br>• Kendalikan vektor **Wereng Hijau** dengan perangkap lampu dan musuh alami.<br>• Semprotkan pestisida nabati ekstrak mimba (*azadirachtin*). | • Insektisida pengendali vektor Wereng Hijau berbahan aktif **Imidakloprid**.<br>• **Buprofezin** atau **Pimetrozin** untuk memutus siklus nimfa wereng.<br>• *Catatan:* Virus tidak mempan fungisida/bakterisida; fokus pada pembasmian vektor. | • Terapkan **tanam serempak** dalam satu hamparan luas.<br>• Tanam varietas tahan tungro seperti **Inpari 7**, **Inpari 8**, atau **Tukad Unda**. |

### 7.2 Ambang Batas Indeks Keparahan (*Severity Index*)

Perhitungan luas area aktivasi bercak dihitung dari proporsi piksel pada peta panas Grad-CAM ternormalisasi $H_{\text{norm}} \in [0, 1]$ yang melampaui ambang batas intensitas $\tau = 0.45$:

$$\text{Infected Area (\%)} = \left( \frac{\sum_{y=1}^{H} \sum_{x=1}^{W} \mathbb{I}(H_{\text{norm}}(y, x) > 0.45)}{H \times W} \right) \times 100\%$$

| Kategori Keparahan | Rentang Persentase Aktivasi | Kode Warna Indikator | Rekomendasi Prioritas Tindakan |
| :--- | :---: | :---: | :--- |
| **Ringan** | `< 15.0%` | `#10b981` (Hijau) | Pemantauan rutin petak sawah, perbaikan sanitasi gulma, dan penguatan nutrisi Kalium/Silika. |
| **Sedang** | `15.0% – 35.0%` | `#f59e0b` (Kuning/Oranye) | Segera terapkan tindakan kultur teknis, pengaturan tata air, dan aplikasi agen hayati atau pestisida terukur. |
| **Kritis** | `> 35.0%` | `#ef4444` (Merah) | Intervensi intensif segera, isolasi/eradikasi titik sumber infeksi berat, dan konsultasi dengan petugas POPT setempat. |

---

## 8. Analisis Komprehensif: Kelebihan & Kekurangan

Sebagai bagian dari evaluasi rekayasa perangkat lunak dan sistem kecerdasan buatan yang objektif, berikut adalah rincian keunggulan serta keterbatasan **AgriVision Padi**:

### 8.1 Kelebihan Sistem (*Strengths*)

1. **Transparansi Keputusan Berbasis Explainable AI (XAI):**
   Integrasi **Pre-Softmax Grad-CAM** menghilangkan sifat kotak hitam (*black-box*) pada jaringan saraf tiruan dalam. Pengguna dapat memverifikasi secara visual melalui *before-after slider* apakah keputusan model didasarkan pada lesi penyakit pada helai daun atau terpengaruh gangguan latar belakang.
2. **Komparasi Empiris Dua Arsitektur Secara Real-Time (*Dual-Model Arena*):**
   Sistem menjalankan **ResNet50** dan **EfficientNetB0** secara berdampingan pada citra masukan yang sama, menampilkan perbandingan distribusi probabilitas empat kelas pada grafik **Chart.js**, mengecek status konsensus (*Sepakat* vs *Berbeda*), serta mengukur latensi eksekusi dalam milidetik (`ms`).
3. **Arsitektur Backend Modular & Terstandarisasi:**
   Pemisahan kode berdasarkan tanggung jawab (*Separation of Concerns*) ke dalam paket `core`, `api/v1`, `schemas`, `db`, `services`, dan `data` membuat kode sangat mudah dipelihara, diperluas, maupun diuji secara otomatis menggunakan `pytest`.
4. **Kemandirian Eksekusi Lokal Tanpa Ketergantungan Cloud Berbayar:**
   Seluruh *pipeline*—mulai dari pengunduhan dataset ke Drive D:, pelatihan model berbantuan GPU NVIDIA CUDA, penyimpanan riwayat SQLite, hingga penyajian antarmuka web—dapat berjalan penuh di komputer lokal Windows.
5. **Output Agronomis Praktis & Fitur Cetak Laporan:**
   Hasil analisis langsung diterjemahkan ke panduan lapangan yang mudah dipahami petani maupun penyuluh, lengkap dengan dukungan stylesheet cetak (`print.css`) untuk menghasilkan dokumen laporan pemeriksaan daun secara instan.

### 8.2 Kekurangan & Batasan Sistem (*Limitations*)

1. **Keterbatasan Terhadap Citra di Luar Distribusi (*Out-of-Distribution / OOD*):**
   Model dilatih secara spesifik menggunakan 4 kelas penyakit daun padi. Apabila pengguna mengunggah foto objek di luar domain pelatihan (misalnya foto hama serangga seperti wereng cokelat, batang tanaman, gulma, atau daun tanaman non-padi), lapisan klasifikasi *Softmax* tetap akan memetakan citra tersebut ke salah satu dari 4 kelas penyakit yang tersedia.
2. **Estimasi Keparahan Berbasis Aktivasi Grad-CAM (Bukan Segmentasi Semantik Piksel):**
   Persentase luas area bercak (`infected_area_percent`) dihitung dari area fokus aktivasi gradien pada peta panas Grad-CAM. Metode ini berfungsi sebagai indikator estimasi visual cepat dan memiliki tingkat presisi batas tepi yang lebih kasar dibandingkan arsitektur segmentasi khusus tingkat piksel seperti **U-Net** atau **Mask R-CNN**.
3. **Sensitivitas Terhadap Kondisi Pencahayaan Ekstrem di Lapangan:**
   Meskipun proses pelatihan telah menerapkan *Data Augmentation* (rotasi acak, *zoom*, pembalikan horizontal/vertikal, dan variasi kontras), pengambilan foto di bawah sinar matahari yang terlalu silau (*overexposure*) atau bayangan gelap dapat memengaruhi akurasi ekstraksi warna gejala klorosis.
4. **Kapasitas Konkurensi Database SQLite:**
   Database lokal SQLite sangat efisien untuk penggunaan tunggal di laptop maupun demonstrasi akademis, namun perlu dimigrasikan ke sistem manajemen basis data relasional klien-server seperti **PostgreSQL** apabila aplikasi di-deploy ke server *cloud* untuk melayani ribuan pengguna secara bersamaan.

### 8.3 Peta Jalan Pengembangan Lanjutan (*Future Roadmap*)

* **Penambahan Kelas `Healthy` & Deteksi Out-of-Distribution (OOD):** Melatih ulang model dengan menyertakan kelas daun padi sehat serta menerapkan filter *entropy* atau *energy-based OOD threshold* untuk menolak gambar non-daun padi secara otomatis.
* **Kuantisasi & Ekspor ke ONNX / TensorFlow Lite:** Mengonversi bobot model `.keras` ke format **ONNX Runtime** atau **TFLite** untuk mempercepat waktu inferensi CPU di bawah `50 ms` dan mendukung integrasi aplikasi *mobile* Android bagi petani di sawah.
* **Integrasi Geotagging Peta Sebaran Penyakit:** Menambahkan pencatatan koordinat GPS pada setiap riwayat pemindaian untuk memetakan sebaran epidemi penyakit daun padi per kecamatan/desa.

---

## 9. Panduan Instalasi, Konfigurasi & Eksekusi Lokal

Ikuti langkah-langkah berikut secara berurutan untuk menyiapkan dan menjalankan **AgriVision Padi** di komputer Windows menggunakan **VS Code** dan environment Conda **`cuda2050`**:

### Langkah 1: Kloning Repositori & Konfigurasi Berkas `.env`

Buka terminal PowerShell di VS Code pada direktori kerja Anda (misalnya `D:\`), lalu jalankan:

```powershell
git clone [https://github.com/Meldaeliyana/agrivision-padi.git](https://github.com/Meldaeliyana/agrivision-padi.git)
cd agrivision-padi

# Salin template konfigurasi environment
Copy-Item .env.example .env
```

Buka berkas `.env` di editor VS Code dan sesuaikan kredensial API Kaggle serta lokasi cache dataset:

```env
APP_NAME="AgriVision Padi"
APP_ENV=development
HOST=127.0.0.1
PORT=8000

KAGGLE_API_TOKEN=MASUKKAN_TOKEN_KAGGLE_ANDA
KAGGLEHUB_CACHE=D:/agrivision-padi/dataset_cache

IMAGE_SIZE=224
MAX_UPLOAD_MB=10
SEVERITY_LOW_MAX=15.0
SEVERITY_MEDIUM_MAX=35.0
```

### Langkah 2: Deteksi Interpreter `cuda2050` & Instalasi Dependensi

Jalankan perintah berikut di terminal PowerShell untuk mendeteksi lokasi `python.exe` milik environment **`cuda2050`** dan menginstal seluruh pustaka dari `backend\requirements.txt`:

```powershell
# Cari path python.exe milik environment cuda2050
$cudaPython = Get-ChildItem -Path C:\, D:\ -Filter "python.exe" -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -like "*\cuda2050\python.exe" -or $_.FullName -like "*\cuda2050\Scripts\python.exe" } |
    Select-Object -First 1 -ExpandProperty FullName

Write-Host "Interpreter Python aktif: $cudaPython" -ForegroundColor Green

# Instal seluruh dependensi proyek
& $cudaPython -m pip install --upgrade pip
& $cudaPython -m pip install -r backend\requirements.txt
```

### Langkah 3: Verifikasi Kesiapan Lingkungan

Pastikan seluruh pustaka utama telah terpasang dengan benar:

```powershell
& $cudaPython scripts\check_environment.py
```

### Langkah 4: Eksekusi Pipeline Data, Training Model & Evaluasi

Jalankan tiga skrip berikut secara berurutan di terminal VS Code:

```powershell
# 1. Unduh dataset Rice Leaf Disease ke Drive D:, audit gambar korup, & buat grafik distribusi
& $cudaPython scripts\download_dataset.py

# 2. Latih ResNet50 + Custom ANN & EfficientNetB0 + Custom ANN (2 Tahap: Head + Fine-Tuning)
& $cudaPython scripts\train_models.py

# 3. Hasilkan grafik evaluasi 300 DPI, metrik JSON, & 4 foto sampel uji untuk dashboard
& $cudaPython scripts\evaluate_and_export.py
```

### Langkah 5: Menjalankan Server Web & Membuka Dashboard

Jalankan skrip PowerShell untuk menyalakan server FastAPI:

```powershell
.\start_app.ps1
```

Setelah terminal menampilkan pesan **`INFO: Application startup complete`**, buka peramban (*browser*) dan akses:
* **Dashboard Utama AgriVision Padi:** `http://127.0.0.1:8000`
* **Dokumentasi Interaktif REST API (Swagger UI):** `http://127.0.0.1:8000/docs`

---

## 10. Spesifikasi REST API (`v1`) & Contoh Payload JSON

Server menyediakan *endpoint* RESTful di bawah prefiks `/api/v1`:

### 10.1 Daftar Endpoint

| Metode | Endpoint | Deskripsi | Parameter / Request Body | Kode Status |
| :---: | :--- | :--- | :--- | :---: |
| `GET` | `/api/v1/health` | Memeriksa status server aktif, ketersediaan model `.keras` di memori RAM, dan daftar kelas. | Tidak ada | `200 OK` |
| `GET` | `/api/v1/model-metrics` | Mengambil ringkasan metrik evaluasi validasi (`accuracy`, `macro_f1`, `train_time_sec`) dari `evaluation_metrics.json`. | Tidak ada | `200 OK` |
| `POST` | `/api/v1/predict` | Menganalisis citra daun padi menggunakan ResNet50 & EfficientNetB0, membuat peta panas Grad-CAM, menghitung keparahan, dan menyimpan riwayat. | `multipart/form-data` (`file`: image) | `200 OK`, `400`, `503` |
| `GET` | `/api/v1/history` | Mengambil daftar riwayat pemindaian terakhir yang tersimpan di database SQLite. | Query `limit` (default: `10`) | `200 OK` |
| `DELETE` | `/api/v1/history` | Menghapus seluruh catatan riwayat pemindaian dari database SQLite lokal. | Tidak ada | `200 OK` |

### 10.2 Contoh Respons JSON (`POST /api/v1/predict`)

```json
{
  "status": "success",
  "record_id": 1,
  "filename": "blast.jpg",
  "primary_diagnosis": "Blast",
  "agreement_status": "Sepakat (Blast)",
  "resnet50": {
    "model_name": "ResNet50 + Custom ANN",
    "predicted_class": "Blast",
    "confidence": 99.42,
    "inference_time_ms": 148.35,
    "all_probabilities": {
      "Bacterial Blight": 0.18,
      "Blast": 99.42,
      "Brown Spot": 0.31,
      "Tungro": 0.09
    }
  },
  "efficientnetb0": {
    "model_name": "EfficientNetB0 + Custom ANN",
    "predicted_class": "Blast",
    "confidence": 97.86,
    "inference_time_ms": 64.12,
    "all_probabilities": {
      "Bacterial Blight": 0.54,
      "Blast": 97.86,
      "Brown Spot": 1.25,
      "Tungro": 0.35
    }
  },
  "severity": {
    "infected_area_percent": 22.64,
    "severity_level": "Sedang",
    "severity_badge_color": "#f59e0b"
  },
  "gradcam_overlay_base64": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD...",
  "original_image_base64": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD...",
  "treatment": {
    "disease_name_id": "Penyakit Blas Daun (Leaf Blast)",
    "scientific_pathogen": "Jamur Pyricularia oryzae",
    "symptoms_summary": "Bercak berbentuk belah ketupat (wajik) berujung runcing dengan pusat abu-abu keputihan dan tepi cokelat kemerahan.",
    "impact_if_untreated": "Daun mengering total pada fase vegetatif dan berlanjut menjadi patah leher malai saat berbunga.",
    "organic_cultural_actions": [
      "Benamkan atau bakar jerami sisa panen yang terinfeksi.",
      "Terapkan sistem tanam Jajar Legowo untuk memperlancar sirkulasi udara.",
      "Gunakan agen hayati Trichoderma harzianum atau Pseudomonas fluorescens."
    ],
    "chemical_active_ingredients": [
      "Fungisida berbahan aktif Trisiklazol (Tricyclazole)",
      "Isoprotiolan (Isoprothiolane) atau Azoksistrobin",
      "Difenokonazol + Propikonazol"
    ],
    "prevention_tips": [
      "Lakukan perlakuan benih (seed treatment) sebelum semai.",
      "Hindari jarak tanam terlalu rapat di lahan lembap."
    ]
  }
}
```

---

## 11. Skema Database SQLite & Pengujian Otomatis (`Pytest`)

### 11.1 Struktur Tabel Riwayat Diagnosis (`scan_history`)

Setiap permintaan prediksi yang berhasil akan dicatat secara otomatis ke berkas `backend/storage/agrivision_history.db`:

```sql
CREATE TABLE scan_history (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    filename VARCHAR NOT NULL,
    primary_diagnosis VARCHAR NOT NULL,
    resnet_confidence FLOAT NOT NULL,
    effnet_confidence FLOAT NOT NULL,
    severity_level VARCHAR NOT NULL,
    infected_area_percent FLOAT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### 11.2 Menjalankan Pengujian Otomatis Backend

Untuk memverifikasi bahwa seluruh *endpoint* API dan modul pemrosesan citra berfungsi tanpa kesalahan, jalankan rangkaian pengujian `pytest` dari direktori `backend/`:

```powershell
cd D:\agrivision-padi\backend
& $cudaPython -m pytest -v
```

---

## 12. Panduan Troubleshooting Error Umum

| Gejala / Pesan Error | Penyebab Utama | Solusi Penyelesaian |
| :--- | :--- | :--- |
| `conda : The term 'conda' is not recognized` di terminal VS Code | Direktori instalasi Miniconda/Anaconda belum terdaftar pada variabel lingkungan `PATH` Windows PowerShell. | Gunakan skrip `.\start_app.ps1` yang memanggil langsung path absolut menuju `python.exe` di dalam folder environment `cuda2050`. |
| `json.decoder.JSONDecodeError: Unexpected UTF-8 BOM` | Perintah `Set-Content -Encoding UTF8` pada Windows PowerShell 5.1 menyisipkan tanda *Byte Order Mark (BOM)* di awal berkas `.json`. | Simpan ulang file JSON menggunakan encoding UTF-8 tanpa BOM (`System.Text.UTF8Encoding($false)`). |
| Peta panas Grad-CAM berwarna biru polos & persentase keparahan `0%` saat skor prediksi `100%` | Fenomena *Softmax Saturation*: turunan fungsi Softmax menyusut menjadi nol ketika probabilitas mencapai `1.0`. | Pastikan `gradcam_service.py` menghitung gradien dari *raw logits* sebelum lapisan Softmax (`tf.matmul(pre_dense_features, kernel) + bias`). |
| Status di pojok kanan atas web tertulis `Model .keras Belum Dilatih` | Berkas `resnet50_padi.keras` atau `efficientnetb0_padi.keras` belum tersedia di direktori `backend/models/`. | Jalankan `& $cudaPython scripts\train_models.py` hingga kedua model selesai dilatih dan tersimpan. |
| Tombol sampel uji cepat menampilkan pesan foto sampel belum ada | Skrip ekspor evaluasi belum dijalankan setelah proses *training* selesai. | Jalankan `& $cudaPython scripts\evaluate_and_export.py` untuk menyalin 4 foto sampel ke `frontend/assets/images/sample_leaves/`. |

---

## 13. Profil Pengembang

<div align="center">

| Atribut | Detail Informasi Pengembang |
| :--- | :--- |
| **Nama Lengkap** | **Melda Eliyana** |
| **Nomor Induk Mahasiswa (NIM)** | `25210304` |
| **Program Studi** | S1 Ilmu Komputer |
| **Perguruan Tinggi** | **Universitas Bina Bangsa Getsempena (UBBG)** — Banda Aceh / Aceh Besar |
| **Fokus Keahlian** | *Full-Stack Web Engineering*, *Computer Vision*, & *Applied Artificial Intelligence* |
| **Repositori GitHub** | [github.com/Meldaeliyana](https://github.com/Meldaeliyana) |

<br/>

<!-- Animated Wave Footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:166534,50:15803d,100:0f766e&height=140&section=footer&text=AgriVision%20Padi%20AI%20%E2%80%A2%20Developed%20by%20Melda%20Eliyana%20(2026)&fontSize=18&fontColor=ffffff&fontAlignY=70" width="100%" alt="AgriVision Padi Footer" />

</div>
