#felice(03081250016)
#felicia evelyn wongso(03081250019)
#gaxel pumas yendi(03081250033)

import pygame
import sys
import math

# Inisialisasi Pygame
pygame.init()

# Konstanta game
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRAVITY = 0.8
JUMP_STRENGTH = -15
PLAYER_SPEED = 5
ENEMY_SPEED = 2
COYOTE_TIME = 5  # Frame toleransi setelah meninggalkan platform

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)
SKY_BLUE = (135, 206, 235)

class Player:
    """
    Kelas untuk karakter pemain (Mario-like)
    Mengatur posisi, gerakan, nyawa, dan skor pemain
    """
    def __init__(self, x, y):
        # Posisi awal pemain
        self.x = x
        self.y = y
        # Ukuran pemain
        self.width = 30
        self.height = 40
        # Kecepatan horizontal dan vertikal
        self.vel_x = 0
        self.vel_y = 0
        # Status apakah pemain berada di atas platform
        self.on_ground = False
        # Jumlah nyawa pemain (dimulai dengan 3)
        self.lives = 3
        # Skor pemain
        self.score = 0
        # Status invulnerability (kebal) setelah terkena damage
        self.invulnerable = False
        # Timer untuk durasi invulnerability
        self.invulnerable_timer = 0
        # Tambahkan coyote time untuk toleransi lompatan
        self.coyote_time = 0
        
    def update(self, platforms):
        """
        Memperbarui posisi dan status pemain
        Terapkan gravitasi dan deteksi tabrakan dengan platform
        """
        # Terapkan gravitasi jika tidak di tanah
        if not self.on_ground:
            self.vel_y += GRAVITY
            
        # Update posisi berdasarkan kecepatan
        self.x += self.vel_x
        self.y += self.vel_y
        
        # Reset status on_ground setiap frame
        self.on_ground = False
        
        # Buat persegi panjang untuk deteksi tabrakan
        player_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        for platform in platforms:
            # Cek jika pemain bertabrakan dengan platform
            if player_rect.colliderect(platform.rect):
                # Jika pemain sedang jatuh (vel_y > 0)
                if self.vel_y > 0:
                    # Tempatkan pemain di atas platform
                    self.y = platform.rect.top - self.height
                    # Hentikan kecepatan vertikal
                    self.vel_y = 0
                    # Set status on_ground menjadi True
                    self.on_ground = True
                    # Reset coyote time karena menyentuh tanah
                    self.coyote_time = COYOTE_TIME
                # Jika pemain sedang melompat (vel_y < 0)
                elif self.vel_y < 0:
                    # Tempatkan pemain di bawah platform
                    self.y = platform.rect.bottom
                    # Hentikan kecepatan vertikal
                    self.vel_y = 0
                    
        # Batasi pemain agar tidak keluar dari layar (horizontal)
        if self.x < 0:
            self.x = 0
        elif self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width
            
        # Cek jika pemain jatuh dari layar (bawah)
        if self.y > SCREEN_HEIGHT:
            # Panggil metode untuk mengurangi nyawa
            self.lose_life()
            
        # Update timer invulnerability
        if self.invulnerable:
            self.invulnerable_timer -= 1
            # Jika timer habis, nonaktifkan invulnerability
            if self.invulnerable_timer <= 0:
                self.invulnerable = False
        
        # Update coyote time
        if not self.on_ground:
            self.coyote_time -= 1
            if self.coyote_time < 0:
                self.coyote_time = 0
                
    def jump(self):
        """
        Membuat pemain melompat jika berada di atas platform atau dalam coyote time
        """
        # Bisa melompat jika di atas platform atau masih dalam coyote time
        if self.on_ground or self.coyote_time > 0:
            # Set kecepatan vertikal untuk melompat
            self.vel_y = JUMP_STRENGTH
            # Reset coyote time setelah melompat
            self.coyote_time = 0
            
    def move_left(self):
        """
        Menggerakkan pemain ke kiri
        """
        self.vel_x = -PLAYER_SPEED
        
    def move_right(self):
        """
        Menggerakkan pemain ke kanan
        """
        self.vel_x = PLAYER_SPEED
        
    def stop(self):
        """
        Menghentikan gerakan horizontal pemain
        """
        self.vel_x = 0
        
    def lose_life(self):
        """
        Mengurangi nyawa pemain dan mereset posisi
        """
        # Hanya berlaku jika tidak dalam status invulnerable
        if not self.invulnerable:
            # Kurangi nyawa
            self.lives -= 1
            # Aktifkan status invulnerability
            self.invulnerable = True
            # Set timer invulnerability (120 frame = 2 detik pada 60 FPS)
            self.invulnerable_timer = 120
            # Panggil metode respawn
            self.respawn()
            
    def respawn(self):
        """
        Mereset posisi pemain ke titik awal
        """
        # Reset posisi ke awal
        self.x = 50
        self.y = 400
        # Reset kecepatan
        self.vel_x = 0
        self.vel_y = 0
        # Reset coyote time
        self.coyote_time = 0
        
    def draw(self, screen):
        """
        Menggambar karakter pemain ke layar
        """
        # Efek kedip saat invulnerable (setiap 10 frame, tampil 5 frame)
        if self.invulnerable and self.invulnerable_timer % 10 < 5:
            return
            
        # Gambar badan pemain (merah)
        pygame.draw.rect(screen, RED, (self.x, self.y + 15, self.width, 25))
        # Gambar kepala (oranye)
        pygame.draw.circle(screen, ORANGE, (self.x + self.width // 2, self.y + 10), 12)
        # Gambar topi (merah)
        pygame.draw.rect(screen, RED, (self.x + 5, self.y, 20, 8))
        # Gambar mata (hitam)
        pygame.draw.circle(screen, BLACK, (self.x + 8, self.y + 8), 2)
        pygame.draw.circle(screen, BLACK, (self.x + 17, self.y + 8), 2)
        # Gambar kaki (biru)
        pygame.draw.rect(screen, BLUE, (self.x + 5, self.y + 35, 8, 5))
        pygame.draw.rect(screen, BLUE, (self.x + 17, self.y + 35, 8, 5))

class Platform:
    """
    Kelas untuk platform tempat pemain berdiri
    """
    def __init__(self, x, y, width, height):
        # Buat persegi panjang untuk platform
        self.rect = pygame.Rect(x, y, width, height)
        
    def draw(self, screen):
        """
        Menggambar platform ke layar
        """
        # Gambar platform (cokelat)
        pygame.draw.rect(screen, BROWN, self.rect)
        # Tambahkan tekstur garis vertikal setiap 20 pixel
        for i in range(0, self.rect.width, 20):
            pygame.draw.line(screen, BLACK, 
                           (self.rect.x + i, self.rect.y), 
                           (self.rect.x + i, self.rect.y + self.rect.height), 1)

class Enemy:
    """
    Kelas untuk musuh (Goomba-like)
    """
    def __init__(self, x, y):
        # Posisi musuh
        self.x = x
        self.y = y
        # Ukuran musuh
        self.width = 30
        self.height = 30
        # Kecepatan horizontal
        self.vel_x = ENEMY_SPEED
        # Status apakah musuh masih hidup
        self.alive = True
        
    def update(self, platforms):
        """
        Memperbarui posisi musuh
        Bergerak horizontal dan berbalik arah di tepi platform
        """
        # Bergerak horizontal
        self.x += self.vel_x
        
        # AI sederhana - ubah arah di tepi platform
        # Buat persegi panjang untuk deteksi tabrakan
        enemy_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        on_platform = False
        
        for platform in platforms:
            # Cek jika musuh berada di platform
            if enemy_rect.colliderect(platform.rect):
                on_platform = True
                # Cek jika di tepi kanan platform
                if self.vel_x > 0 and self.x + self.width >= platform.rect.right:
                    # Balik arah ke kiri
                    self.vel_x = -ENEMY_SPEED
                # Cek jika di tepi kiri platform
                elif self.vel_x < 0 and self.x <= platform.rect.left:
                    # Balik arah ke kanan
                    self.vel_x = ENEMY_SPEED
                break
                
        # Batasi musuh agar tidak keluar dari layar (horizontal)
        if self.x <= 0 or self.x >= SCREEN_WIDTH - self.width:
            # Balik arah jika mencapai batas layar
            self.vel_x = -self.vel_x
            
    def draw(self, screen):
        """
        Menggambar musuh ke layar
        """
        # Hanya gambar jika musuh masih hidup
        if self.alive:
            # Gambar badan (hitam)
            pygame.draw.ellipse(screen, BLACK, (self.x, self.y + 10, self.width, 20))
            # Gambar kepala (hitam)
            pygame.draw.circle(screen, BLACK, (self.x + self.width // 2, self.y + 10), 12)
            # Gambar mata putih
            pygame.draw.circle(screen, WHITE, (self.x + 8, self.y + 8), 3)
            pygame.draw.circle(screen, WHITE, (self.x + 22, self.y + 8), 3)
            # Gambar pupil mata (hitam)
            pygame.draw.circle(screen, BLACK, (self.x + 8, self.y + 8), 1)
            pygame.draw.circle(screen, BLACK, (self.x + 22, self.y + 8), 1)
            # Gambar kaki (hitam)
            pygame.draw.ellipse(screen, BLACK, (self.x + 2, self.y + 25, 10, 5))
            pygame.draw.ellipse(screen, BLACK, (self.x + 18, self.y + 25, 10, 5))

class Coin:
    """
    Kelas untuk koin yang bisa dikumpulkan pemain
    """
    def __init__(self, x, y):
        # Posisi koin
        self.x = x
        self.y = y
        # Radius koin
        self.radius = 10
        # Status apakah koin sudah dikumpulkan
        self.collected = False
        # Counter untuk animasi
        self.animation_counter = 0
        
    def update(self):
        """
        Memperbarui animasi koin
        """
        # Tambah counter animasi
        self.animation_counter += 0.1
        
    def draw(self, screen):
        """
        Menggambar koin ke layar dengan animasi
        """
        # Hanya gambar jika koin belum dikumpulkan
        if not self.collected:
            # Hitung offset animasi naik-turun
            offset = int(3 * abs(math.sin(self.animation_counter)))
            # Gambar koin (kuning)
            pygame.draw.circle(screen, YELLOW, (self.x, self.y + offset), self.radius)
            # Gambar lingkaran dalam (oranye)
            pygame.draw.circle(screen, ORANGE, (self.x, self.y + offset), self.radius - 2)

class Game:
    """
    Kelas utama untuk mengelola game
    """
    def __init__(self):
        # Buat layar game
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        # Set judul window
        pygame.display.set_caption("Petualangan Mario Mini")
        # Buat clock untuk mengontrol FPS
        self.clock = pygame.time.Clock()
        # Status game berjalan
        self.running = True
        # Status game over
        self.game_over = False
        # Buat font untuk teks
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # Buat objek pemain
        self.player = Player(50, 400)
        # Buat platform-platform
        self.platforms = [
            Platform(0, 500, 800, 100),  # Tanah
            Platform(200, 400, 150, 20),
            Platform(450, 350, 150, 20),
            Platform(100, 300, 100, 20),
            Platform(600, 250, 100, 20),
            Platform(350, 200, 100, 20),
        ]
        
        # Buat musuh-musuh
        self.enemies = [
            Enemy(250, 370),
            Enemy(500, 320),
            Enemy(150, 270),
            Enemy(650, 220),
        ]
        
        # Buat koin-koin
        self.coins = [
            Coin(275, 370),
            Coin(525, 320),
            Coin(175, 270),
            Coin(675, 220),
            Coin(400, 170),
            Coin(550, 450),
            Coin(100, 450),
        ]
        
    def handle_events(self):
        """
        Menangani input dari pemain
        """
        for event in pygame.event.get():
            # Cek jika window ditutup
            if event.type == pygame.QUIT:
                self.running = False
            # Cek jika tombol ditekan
            elif event.type == pygame.KEYDOWN:
                # Jika tombol panah atas ditekan dan game belum over
                if event.key == pygame.K_UP and not self.game_over:
                    # Panggil metode jump pemain
                    self.player.jump()
                # Jika tombol R ditekan dan game over
                elif event.key == pygame.K_r and self.game_over:
                    # Restart game dengan inisialisasi ulang
                    self.__init__()
                    
        # Handle tombol yang ditekan terus
        if not self.game_over:
            # Dapatkan status semua tombol
            keys = pygame.key.get_pressed()
            # Jika tombol panah kiri ditekan
            if keys[pygame.K_LEFT]:
                # Gerakkan pemain ke kiri
                self.player.move_left()
            # Jika tombol panah kanan ditekan
            elif keys[pygame.K_RIGHT]:
                # Gerakkan pemain ke kanan
                self.player.move_right()
            else:
                # Hentikan gerakan pemain
                self.player.stop()
                
    def check_collisions(self):
        """
        Memeriksa tabrakan antara pemain dengan objek lain
        """
        # Lewati jika game sudah over
        if self.game_over:
            return
            
        # Buat persegi panjang untuk deteksi tabrakan pemain
        player_rect = pygame.Rect(self.player.x, self.player.y, 
                                 self.player.width, self.player.height)
        
        # Cek tabrakan dengan musuh
        for enemy in self.enemies:
            # Hanya cek jika musuh masih hidup
            if enemy.alive:
                # Buat persegi panjang untuk musuh
                enemy_rect = pygame.Rect(enemy.x, enemy.y, enemy.width, enemy.height)
                # Cek jika pemain bertabrakan dengan musuh
                if player_rect.colliderect(enemy_rect):
                    # Cek jika pemain melompat di atas musuh
                    if self.player.vel_y > 0 and self.player.y < enemy.y:
                        # Matikan musuh
                        enemy.alive = False
                        # Berikan efek lompatan kecil
                        self.player.vel_y = JUMP_STRENGTH // 2
                        # Tambah skor
                        self.player.score += 100
                    else:
                        # Pemain ditabrak musuh dari samping/bawah
                        self.player.lose_life()
                        # Cek jika nyawa habis
                        if self.player.lives <= 0:
                            # Set game over
                            self.game_over = True
                            
        # Cek tabrakan dengan koin
        for coin in self.coins:
            # Hanya cek jika koin belum dikumpulkan
            if not coin.collected:
                # Buat persegi panjang untuk koin
                coin_rect = pygame.Rect(coin.x - coin.radius, coin.y - coin.radius,
                                      coin.radius * 2, coin.radius * 2)
                # Cek jika pemain bertabrakan dengan koin
                if player_rect.colliderect(coin_rect):
                    # Tandai koin sebagai terkumpul
                    coin.collected = True
                    # Tambah skor
                    self.player.score += 50
                    
    def update(self):
        """
        Memperbarui status semua objek game
        """
        # Lewati jika game sudah over
        if not self.game_over:
            # Update pemain
            self.player.update(self.platforms)
            
            # Update semua musuh yang masih hidup
            for enemy in self.enemies:
                if enemy.alive:
                    enemy.update(self.platforms)
                    
            # Update semua koin
            for coin in self.coins:
                coin.update()
                
            # Periksa tabrakan
            self.check_collisions()
            
            # Cek kondisi menang (semua koin terkumpul)
            if all(coin.collected for coin in self.coins):
                # Set game over dengan status menang
                self.game_over = True
                
    def draw(self):
        """
        Menggambar semua elemen game ke layar
        """
        # Gambar background langit biru
        self.screen.fill(SKY_BLUE)
        
        # Gambar awan
        for i in range(3):
            x = 100 + i * 250
            y = 50 + i * 30
            # Gambar awan dengan beberapa elips
            pygame.draw.ellipse(self.screen, WHITE, (x, y, 80, 40))
            pygame.draw.ellipse(self.screen, WHITE, (x + 20, y - 10, 60, 40))
            pygame.draw.ellipse(self.screen, WHITE, (x + 40, y, 70, 40))
        
        # Gambar semua platform
        for platform in self.platforms:
            platform.draw(self.screen)
            
        # Gambar semua musuh
        for enemy in self.enemies:
            enemy.draw(self.screen)
            
        # Gambar semua koin
        for coin in self.coins:
            coin.draw(self.screen)
            
        # Gambar pemain
        self.player.draw(self.screen)
        
        # Gambar UI (teks skor, nyawa, dan koin)
        score_text = self.font.render(f"Skor: {self.player.score}", True, BLACK)
        lives_text = self.font.render(f"Nyawa: {self.player.lives}", True, BLACK)
        coins_left = sum(1 for coin in self.coins if not coin.collected)
        coins_text = self.font.render(f"Koin: {coins_left}", True, BLACK)
        
        # Tampilkan teks di layar
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 50))
        self.screen.blit(coins_text, (10, 90))
        
        # Tampilkan petunjuk kontrol
        inst_text = self.small_font.render("Panah Kiri/Kanan: Bergerak, Panah Atas: Melompat", True, BLACK)
        self.screen.blit(inst_text, (SCREEN_WIDTH // 2 - inst_text.get_width() // 2, SCREEN_HEIGHT - 30))
        
        # Tampilkan layar Game Over jika game sudah berakhir
        if self.game_over:
            # Buat overlay transparan
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0, 0))
            
            # Tentukan pesan berdasarkan kondisi akhir
            if self.player.lives > 0:
                game_over_text = self.font.render("ANDA MENANG!", True, GREEN)
            else:
                game_over_text = self.font.render("GAME OVER", True, RED)
                
            # Tampilkan skor akhir
            final_score_text = self.font.render(f"Skor Akhir: {self.player.score}", True, WHITE)
            # Tampilkan petunjuk restart
            restart_text = self.small_font.render("Tekan R untuk Restart", True, WHITE)
            
            # Posisikan teks di tengah layar
            self.screen.blit(game_over_text, 
                            (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, 
                             SCREEN_HEIGHT // 2 - 50))
            self.screen.blit(final_score_text, 
                            (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2, 
                             SCREEN_HEIGHT // 2 + 10))
            self.screen.blit(restart_text, 
                            (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 
                             SCREEN_HEIGHT // 2 + 50))
        
        # Update tampilan
        pygame.display.flip()
        
    def run(self):
        """
        Loop utama game
        """
        while self.running:
            # Tangani input pemain
            self.handle_events()
            # Update status game
            self.update()
            # Gambar semua elemen
            self.draw()
            # Kontrol kecepatan game (60 FPS)
            self.clock.tick(60)
            
        # Tutup Pygame
        pygame.quit()
        # Keluar dari program
        sys.exit()

# Jalankan game jika file ini dieksekusi langsung
if __name__ == "__main__":
    game = Game()

    game.run()
