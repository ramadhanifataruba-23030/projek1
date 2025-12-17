import pygame
import sys

pygame.init()

# Ukuran layar
LEBAR = 1000
TINGGI = 600
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Kucing Penjaga Ikan dari Ayam Pencuri")

# Warna (cadangan kalau gambar gagal dimuat)
PUTIH = (255, 255, 255)
HIJAU = (0, 200, 0)
MERAH = (220, 20, 60)

# ================================
# MEMUAT ASET GAMBAR
# ================================
def muat_gambar(nama_file, ukuran):
    try:
        img = pygame.image.load(nama_file).convert_alpha()
        return pygame.transform.scale(img, ukuran)
    except pygame.error:
        print(f"Gambar {nama_file} tidak ditemukan! Menggunakan placeholder.")
        surf = pygame.Surface(ukuran, pygame.SRCALPHA)
        pygame.draw.rect(surf, (200, 200, 200), (0, 0, *ukuran), border_radius=15)
        font = pygame.font.SysFont("Arial", 20, bold=True)
        teks = font.render(nama_file.split('.')[0].upper(), True, MERAH)
        surf.blit(teks, (10, ukuran[1]//3))
        return surf

# Background (misalnya rumput / halaman)
background = muat_gambar('dapur.jpg', (LEBAR, TINGGI))   # ganti dengan gambar rumput/latar yang kamu punya

# Karakter
kucing   = muat_gambar('WhatsApp Image 2025-12-04 at 21.12.54.png', (180, 180))      # gambar kucing
ayam     = muat_gambar('ayam.png', (160, 160))        # gambar ayam jahat
ikan     = muat_gambar('ikan goreng.png', (150, 100))        # gambar ikan di mangkok

# Posisi awal
pos_kucing = [150, TINGGI - 250]      # kucing mulai di kiri bawah
pos_ayam   = [LEBAR - 200, TINGGI - 230]   # ayam mulai di kanan
pos_ikan   = [LEBAR // 2 - 80, TINGGI - 380]  # ikan di tengah (di mangkok)

kecepatan_kucing = 5
kecepatan_ayam   = 2.5

# Status permainan
ikan_aman = True          # apakah ikan masih ada?
pesan = ""

clock = pygame.time.Clock()
font_besar = pygame.font.SysFont("Consolas", 60, bold=True)
font_kecil = pygame.font.SysFont("Arial", 30)

# ================================
# GAME LOOP
# ================================
while True:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Kontrol kucing (pemain)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        pos_kucing[0] -= kecepatan_kucing
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        pos_kucing[0] += kecepatan_kucing
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        pos_kucing[1] -= kecepatan_kucing
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        pos_kucing[1] += kecepatan_kucing

    # Batas layar untuk kucing
    pos_kucing[0] = max(0, min(pos_kucing[0], LEBAR - 180))
    pos_kucing[1] = max(0, min(pos_kucing[1], TINGGI - 180))

    # Gerakan ayam otomatis (mengincar ikan)
    if ikan_aman:
        # Ayam bergerak mendekati ikan
        if pos_ayam[0] > pos_ikan[0] + 50:
            pos_ayam[0] -= kecepatan_ayam
        elif pos_ayam[0] < pos_ikan[0] - 50:
            pos_ayam[0] += kecepatan_ayam

        if pos_ayam[1] > pos_ikan[1] + 30:
            pos_ayam[1] -= kecepatan_ayam
        elif pos_ayam[1] < pos_ikan[1] - 30:
            pos_ayam[1] += kecepatan_ayam

    # Collision detection
    rect_kucing = kucing.get_rect(topleft=pos_kucing)
    rect_ayam   = ayam.get_rect(topleft=pos_ayam)
    rect_ikan   = ikan.get_rect(topleft=pos_ikan)

    # Kucing berhasil menghalangi ayam
    if rect_kucing.colliderect(rect_ayam):
        pos_ayam[0] += 20 if pos_ayam[0] > pos_kucing[0] else -20   # dorong ayam mundur
        pos_ayam[1] += 20 if pos_ayam[1] > pos_kucing[1] else -20

    # Ayam berhasil mencuri ikan!
    if ikan_aman and rect_ayam.colliderect(rect_ikan):
        ikan_aman = False
        pesan = "Ikan Dicuri Ayam!!"

    # Ayam kabur setelah berhasil mencuri
    if not ikan_aman:
        pos_ayam[0] += 5   # lari ke kanan layar

    # ================================
    # GAMBAR SEMUANYA
    # ================================
    layar.blit(background, (0, 0))

    # Gambar ikan (kalau masih ada)
    if ikan_aman:
        layar.blit(ikan, pos_ikan)

    # Gambar kucing & ayam
    layar.blit(kucing, pos_kucing)
    layar.blit(ayam, pos_ayam)

    # Teks petunjuk
    teks_petunjuk = font_kecil.render("Gunakan WASD / Panah untuk menggerakkan KUCING penjaga!", True, PUTIH)
    layar.blit(teks_petunjuk, (10, 10))

    # Jika kalah
    if not ikan_aman:
        overlay = pygame.Surface((LEBAR, TINGGI))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        layar.blit(overlay, (0, 0))

        teks_gameover = font_besar.render(pesan, True, MERAH)
        layar.blit(teks_gameover, (LEBAR//2 - teks_gameover.get_width()//2, TINGGI//2 - 50))

        teks_ulang = font_kecil.render("Tekan R untuk mengulang", True, PUTIH)
        layar.blit(teks_ulang, (LEBAR//2 - teks_ulang.get_width()//2, TINGGI//2 + 20))

        if keys[pygame.K_r]:
            # Reset permainan
            pos_kucing = [150, TINGGI - 250]
            pos_ayam   = [LEBAR - 200, TINGGI - 230]
            ikan_aman = True
            pesan = "jangan makan ikan majikanku"

    pygame.display.flip()