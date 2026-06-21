# -*- coding: utf-8 -*-
import pgzrun
import random
import pygame

WIDTH = 800
HEIGHT = 600
TITLE = "Neon Eco-Cleaner"

ATIK_BOYUT = 50   # Coplerin gorsel ve hitbox boyutu (kare)
GEMI_W = 44
GEMI_H = 44

debug = False
ses_calindi = False  # Oyun bitti sesinin sadece 1 kere çalması için kontrol

gemi = Actor('playership3_red')
gemi.pos = (400, 500)

skor = 0
can = 3
giris_ekrani = True

# Cop gorseli bir kere yukle ve olcekle
_ham_cop = pygame.image.load('images/space_trash.png')
cop_surf = pygame.transform.scale(_ham_cop, (ATIK_BOYUT, ATIK_BOYUT))

class Atik:
    """Actor kullanmadan, elle cizdirilen cop nesnesi."""
    def __init__(self):
        self.x = random.randint(60, WIDTH - 60)
        self.y = random.randint(-300, -50)
        self.hiz = random.randint(3, 7)

    def rect(self):
        """Gorselin tam ustu-solu baz alinarak olusturulan hitbox."""
        return pygame.Rect(
            int(self.x - ATIK_BOYUT // 2),
            int(self.y - ATIK_BOYUT // 2),
            ATIK_BOYUT,
            ATIK_BOYUT
        )

    def sifirla(self):
        self.x = random.randint(60, WIDTH - 60)
        self.y = random.randint(-200, -50)
        self.hiz = random.randint(3, 7)

    def draw(self):
        screen.blit(cop_surf, (int(self.x - ATIK_BOYUT // 2), int(self.y - ATIK_BOYUT // 2)))


atiklar = [Atik() for _ in range(5)]


def gemi_rect():
    r = pygame.Rect(0, 0, GEMI_W, GEMI_H)
    r.center = (int(gemi.x), int(gemi.y))
    return r


# 🎵 ARKA PLAN MÜZİĞİNİ BAŞLATMA
# music.play_on_loop fonksiyonu müziği sonsuz döngüye alır.
# Uzantı yazmadan sadece 'music' klasöründeki dosya adını veriyoruz.
music.play('arka_plan')  # Pygame Zero bunu otomatik olarak döngüye (loop) alacaktır.
music.set_volume(0.4)    # Müziğin ses seviyesi (0.0 ile 1.0 arası)


def draw():
    screen.clear()
    screen.fill((10, 10, 30))

    if giris_ekrani:
        screen.draw.text("* NEON ECO-CLEANER *", center=(WIDTH//2, 75), color=(0,255,200), fontsize=50)
        screen.draw.line((80,125),(720,125),(0,180,150))
        screen.draw.text("Uzay coplugun donen yorungede tek umut sensin!", center=(WIDTH//2,162), color=(200,200,255), fontsize=23)
        screen.draw.text("Geminizle dusen uzay atiklarini toplayarak", center=(WIDTH//2,195), color=(200,200,255), fontsize=23)
        screen.draw.text("galaksiyi temizle ve en yuksek skoru kir!", center=(WIDTH//2,228), color=(200,200,255), fontsize=23)
        screen.draw.line((80,262),(720,262),(0,100,100))
        screen.draw.text("--- KONTROLLER ---", center=(WIDTH//2,292), color=(255,220,0), fontsize=28)
        screen.draw.text("Ok tuslari ( ^ v < > ) ile gemiyi hareket ettir", center=(WIDTH//2,330), color="white", fontsize=22)
        screen.draw.line((80,362),(720,362),(0,100,100))
        screen.draw.text("--- KURALLAR ---", center=(WIDTH//2,392), color=(255,220,0), fontsize=28)
        screen.draw.text("[+]  Atiga carparsan  ->  +10 puan kazanirsin", center=(WIDTH//2,430), color=(100,255,100), fontsize=22)
        screen.draw.text("[x]  Atik kacarsa    ->  1 can kaybedersin", center=(WIDTH//2,463), color=(255,100,100), fontsize=22)
        screen.draw.text("Toplam 3 canin var. Hepsi bitince oyun sona erer!", center=(WIDTH//2,496), color=(255,160,80), fontsize=21)
        renk = (0,255,150) if (pygame.time.get_ticks()//500)%2==0 else (255,255,0)
        screen.draw.text(">>  Baslamak icin SPACE tusuna bas  <<", center=(WIDTH//2,548), color=renk, fontsize=26)
        return

    gemi.draw()
    for atik in atiklar:
        atik.draw()

    if debug:
        gr = gemi_rect()
        screen.draw.rect(pygame.Rect(gr.x, gr.y, gr.width, gr.height), (0,255,0))
        for atik in atiklar:
            ar = atik.rect()
            screen.draw.rect(pygame.Rect(ar.x, ar.y, ar.width, ar.height), (255,0,0))

    screen.draw.text(f"Skor: {skor}", (10,10), color="white", fontsize=30)
    screen.draw.text(f"Can: {can}", (10,45), color="red", fontsize=28)
    if debug:
        screen.draw.text("DEBUG ACIK (D ile kapat)", (10,80), color="yellow", fontsize=18)

    if can <= 0:
        screen.draw.text("OYUN BITTI!", center=(WIDTH//2, HEIGHT//2), color="red", fontsize=60)
        screen.draw.text(f"Final Skor: {skor}", center=(WIDTH//2, HEIGHT//2+70), color="white", fontsize=36)
        screen.draw.text("Yeniden baslatmak icin R'ye bas", center=(WIDTH//2, HEIGHT//2+120), color="yellow", fontsize=26)


def update():
    global skor, can, giris_ekrani, debug, ses_calindi

    if giris_ekrani:
        if keyboard.space:
            giris_ekrani = False
        return

    if keyboard.d:
        debug = not debug

    if can <= 0:
        if not ses_calindi:
            sounds.oyun_bitti.play()
            music.set_volume(0.1) # Oyun bittiğinde arka plan müziğini kısıyoruz
            ses_calindi = True
            
        if keyboard.r:
            yeniden_baslat()
        return

    if keyboard.left  and gemi.x > 40:       gemi.x -= 6
    if keyboard.right and gemi.x < WIDTH-40:  gemi.x += 6
    if keyboard.up    and gemi.y > 40:        gemi.y -= 6
    if keyboard.down  and gemi.y < HEIGHT-40: gemi.y += 6

    gr = gemi_rect()

    for atik in atiklar:
        atik.y += atik.hiz

        if atik.y > HEIGHT + 40:
            can -= 1
            atik.sifirla()
            continue

        if gr.colliderect(atik.rect()):
            skor += 10
            sounds.carpma.play()
            atik.sifirla()


def yeniden_baslat():
    global skor, can, giris_ekrani, ses_calindi
    skor = 0
    can = 3
    giris_ekrani = False
    ses_calindi = False
    music.set_volume(0.4) # Yeni oyunda müzik sesini tekrar normal yapıyoruz
    gemi.pos = (400, 500)
    for atik in atiklar:
        atik.sifirla()


pgzrun.go()