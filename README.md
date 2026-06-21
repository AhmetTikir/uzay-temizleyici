# 🎮 Neon Eco-Cleaner

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Pygame Zero](https://img.shields.io/badge/Library-Pygame%20Zero-green?style=for-the-badge)

**Neon Eco-Cleaner**, uzaydaki atıkları toplayarak galaksiyi temizlemeye çalıştığınız, Pygame Zero (pgzrun) kütüphanesi ile geliştirilmiş neon temalı bir retro arcade oyunudur. 

Uzay çöplüğüne dönen yörüngede tek umut sensin! Geminle düşen uzay atıklarını topla, galaksiyi temizle ve en yüksek skoru kır!

---

## 🚀 Özellikler

* **Dinamik Atık Mekaniği:** Her döngüde rastgele konumlardan farklı hızlarda düşen uzay çöpleri (`space_trash`).
* **Hassas Hitbox Sistemi:** Gelişmiş çarpışma tespiti (`colliderect`) için özel ayarlanmış kutu boyutları.
* **Ses ve Müzik Desteği:** Atmosferik arka plan müziği ve çarpma/oyun bitti efektleri.
* **Geliştirici (Debug) Modu:** Oyun esnasında `D` tuşuna basarak geminin ve atıkların gerçek hitbox sınırlarını yeşil/kırmızı kutularla görebilme özelliği.

---

## 🎮 Nasıl Oynanır?

Oyun başladığında karşınıza gelen giriş ekranını geçmek için **SPACE (Boşluk)** tuşuna basarak oyunu başlatabilirsiniz.

### Kontroller

| Tuş | Aksiyon |
| :--- | :--- |
| **Yön Tuşları (▲ ▼ ◄ ►)** | Gemiyi hareket ettirir. |
| **D** | Debug (Geliştirici) modunu açar/kapatır. |
| **R** | Oyun bittiğinde oyunu yeniden başlatır. |

### Kurallar

* **[+]** Düşen bir uzay atığına çarparsanız **+10 Puan** kazanırsınız.
* **[x]** Bir atık ekranın altına ulaşır ve kaçarsa **1 Can** kaybedersiniz.
* Toplam **3 canınız** vardır. Canınız bittiğinde oyun sona erer.

---

## 🛠️ Kurulum ve Çalıştırma

Gereksinimleri yüklemek ve oyunu yerelde çalıştırmak için aşağıdaki adımları takip edebilirsiniz:

### 1. Gereksinimler
Sisteminizde Python'ın kurulu olduğundan emin olun. Ardından gerekli kütüphaneleri yükleyin:

```bash
pip install pgzero pygame