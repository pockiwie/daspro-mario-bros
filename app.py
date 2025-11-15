import pygame
import sys

# Inisialisasi Pygame
pygame.init()

# Konstanta game
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRAVITY = 0.8
JUMP_STRENGTH = -15
PLAYER_SPEED = 5
COYOTE_TIME = 5

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
SKY_BLUE = (135, 206, 235)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 40
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.coyote_time = 0
        
    def update(self, platforms):
        # Terapkan gravitasi
        if not self.on_ground:
            self.vel_y += GRAVITY
            
        # Update posisi
        self.x += self.vel_x
        self.y += self.vel_y
        
        # Reset status on_ground
        self.on_ground = False
        
        # Deteksi tabrakan dengan platform
        player_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        for platform in platforms:
            if player_rect.colliderect(platform.rect):
                if self.vel_y > 0:  # Jatuh
                    self.y = platform.rect.top - self.height
                    self.vel_y = 0
                    self.on_ground = True
                    self.coyote_time = COYOTE_TIME
                elif self.vel_y < 0:  # Melompat
                    self.y = platform.rect.bottom
                    self.vel_y = 0
                    
        # Batasi pemain di layar
        if self.x < 0:
            self.x = 0
        elif self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width
            
        # Update coyote time
        if not self.on_ground:
            self.coyote_time -= 1
            if self.coyote_time < 0:
                self.coyote_time = 0
                
    def jump(self):
        if self.on_ground or self.coyote_time > 0:
            self.vel_y = JUMP_STRENGTH
            self.coyote_time = 0
            
    def move_left(self):
        self.vel_x = -PLAYER_SPEED
        
    def move_right(self):
        self.vel_x = PLAYER_SPEED
        
    def stop(self):
        self.vel_x = 0
        
    def draw(self, screen):
        # Gambar badan
        pygame.draw.rect(screen, RED, (self.x, self.y + 15, self.width, 25))
        # Gambar kepala
        pygame.draw.circle(screen, ORANGE, (self.x + self.width // 2, self.y + 10), 12)
        # Gambar mata
        pygame.draw.circle(screen, BLACK, (self.x + 8, self.y + 8), 2)
        pygame.draw.circle(screen, BLACK, (self.x + 17, self.y + 8), 2)
        # Gambar kaki
        pygame.draw.rect(screen, BLUE, (self.x + 5, self.y + 35, 8, 5))
        pygame.draw.rect(screen, BLUE, (self.x + 17, self.y + 35, 8, 5))

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        
    def draw(self, screen):
        pygame.draw.rect(screen, BROWN, self.rect)
        # Tambahkan tekstur
        for i in range(0, self.rect.width, 20):
            pygame.draw.line(screen, BLACK, 
                           (self.rect.x + i, self.rect.y), 
                           (self.rect.x + i, self.rect.y + self.rect.height), 1)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Platformer Dasar - Tahap 1")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Buat objek pemain
        self.player = Player(50, 400)
        # Buat platform
        self.platforms = [
            Platform(0, 500, 800, 100),  # Tanah
            Platform(200, 400, 150, 20),
            Platform(450, 350, 150, 20),
            Platform(100, 300, 100, 20),
            Platform(600, 250, 100, 20),
            Platform(350, 200, 100, 20),
        ]
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.player.jump()
                    
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.player.move_left()
        elif keys[pygame.K_RIGHT]:
            self.player.move_right()
        else:
            self.player.stop()
                
    def update(self):
        self.player.update(self.platforms)
                
    def draw(self):
        # Background
        self.screen.fill(SKY_BLUE)
        
        # Gambar platform
        for platform in self.platforms:
            platform.draw(self.screen)
            
        # Gambar pemain
        self.player.draw(self.screen)
        
        # Tampilkan petunjuk
        font = pygame.font.Font(None, 24)
        inst_text = font.render("Panah Kiri/Kanan: Bergerak, Panah Atas: Melompat", True, BLACK)
        self.screen.blit(inst_text, (SCREEN_WIDTH // 2 - inst_text.get_width() // 2, SCREEN_HEIGHT - 30))
        
        pygame.display.flip()
        
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
            
        pygame.quit()
        sys.exit()

# Jalankan game
if __name__ == "__main__":
    game = Game()
    game.run()