import pygame
import math
from web3 import Web3
import threading
import time

# --- AYARLAR ---
SOMNIA_RPC = "https://dream-rpc.somnia.network" 
WIDTH, HEIGHT = 900, 700
BLACK = (10, 10, 15)
NEON_CYAN = (0, 255, 255)
NEON_PURPLE = (188, 19, 254)
WHITE = (255, 255, 255)

# 1. Blokçeyn Bağlantısı
w3 = Web3(Web3.HTTPProvider(SOMNIA_RPC))
try:
    current_block = w3.eth.block_number
except:
    current_block = 0

tree_growth = 1.0 
GROWTH_STEP = 0.05 
MAX_GROWTH = 10.0

def listen_somnia():
    global current_block, tree_growth
    while True:
        try:
            latest = w3.eth.block_number
            if latest > current_block:
                diff = latest - current_block
                current_block = latest
                if tree_growth < MAX_GROWTH:
                    tree_growth += GROWTH_STEP * diff
        except: pass
        time.sleep(1)

threading.Thread(target=listen_somnia, daemon=True).start()

# 2. Cyber Tree Funksiyası
def draw_cyber_tree(screen, x, y, angle, depth, shift):
    if depth > 0.5:
        length = depth * 14
        x2 = x + int(math.cos(math.radians(angle)) * length)
        y2 = y + int(math.sin(math.radians(angle)) * length)
        color = NEON_CYAN if depth > 5 else NEON_PURPLE
        pygame.draw.line(screen, color, (x, y), (x2, y2), max(1, int(depth)))
        if depth <= 1.5:
            pygame.draw.circle(screen, WHITE, (x2, y2), 2)
        draw_cyber_tree(screen, x2, y2, angle - 20 - shift, depth - 1, shift)
        draw_cyber_tree(screen, x2, y2, angle + 20 + shift, depth - 1, shift)

# 3. Əsas Döngü
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SOMNIA CYBER-PULSE 🌱") 
clock = pygame.time.Clock()

while True:
    screen.fill(BLACK)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: pygame.quit(); exit()

    # --- MƏLUMAT PANELI (Sol yuxarıda balaca qalsın) ---
    font = pygame.font.SysFont("Consolas", 18)
    block_text = font.render(f"LIVE BLOCK: {current_block}", True, WHITE)
    screen.blit(block_text, (30, 30))
    
    progress = min(100, int((tree_growth / MAX_GROWTH) * 100))
    growth_text = font.render(f"REACTIVE GROWTH: {progress}%", True, NEON_PURPLE)
    screen.blit(growth_text, (30, 60))

    # --- AĞACI ÇƏK ---
    # Ağacı bir az daha yuxarı qaldırdım ki, altına yazı sığsın
    shift = math.sin(time.time()) * 2
    draw_cyber_tree(screen, WIDTH // 2, HEIGHT - 150, -90, tree_growth, shift)

    # --- ƏSAS AD (Ağacın düz aşağısında) ---
    title_font = pygame.font.SysFont("Consolas", 45, bold=True)
    title_text = title_font.render("SOMNIA CYBER-PULSE", True, NEON_CYAN)
    # Yazını ağacın altına, mərkəzə yerləşdiririk
    screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT - 80))

    pygame.display.flip()
    clock.tick(30)
    
