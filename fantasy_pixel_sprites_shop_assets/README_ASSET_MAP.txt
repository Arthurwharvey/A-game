Fantasy pixel shop/settings assets

All PNGs are individual files with transparent backgrounds and hard pixel edges. No anti-aliased white fuzz was used.

Sizes matched to your current Pygame rects:
- shop_panel_698x398.png -> shop = pygame.Rect(51, 151, 698, 398)
- stall images -> stall1 ... stall8 = pygame.Rect(..., ..., 100, 150)
- settings_button_50.png / settings_button_highlight_50.png -> settingsgui = pygame.Rect(675, 25, 50, 50)
- settings_panel_350x150.png -> optional future menu panel

Important: your current code blits settings_button_img and settings_button_highlight_img but does not load them yet.
Use the code below.

# Add these with your other image loads:
settings_button_img = pygame.image.load("fantasy_pixel_sprites/settings_button_50.png").convert_alpha()
settings_button_highlight_img = pygame.image.load("fantasy_pixel_sprites/settings_button_highlight_50.png").convert_alpha()
shop_panel_img = pygame.image.load("fantasy_pixel_sprites/shop_panel_698x398.png").convert_alpha()

stall1_img = pygame.image.load("fantasy_pixel_sprites/stall1_move_upgrade_100x150.png").convert_alpha()
stall1_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall1_move_upgrade_highlight_100x150.png").convert_alpha()
stall2_img = pygame.image.load("fantasy_pixel_sprites/stall2_attack_upgrade_100x150.png").convert_alpha()
stall2_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall2_attack_upgrade_highlight_100x150.png").convert_alpha()
stall3_img = pygame.image.load("fantasy_pixel_sprites/stall3_health_upgrade_100x150.png").convert_alpha()
stall3_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall3_health_upgrade_highlight_100x150.png").convert_alpha()
stall4_img = pygame.image.load("fantasy_pixel_sprites/stall4_extra_attack_upgrade_100x150.png").convert_alpha()
stall4_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall4_extra_attack_upgrade_highlight_100x150.png").convert_alpha()
stall5_img = pygame.image.load("fantasy_pixel_sprites/stall5_armor_upgrade_100x150.png").convert_alpha()
stall5_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall5_armor_upgrade_highlight_100x150.png").convert_alpha()
stall6_img = pygame.image.load("fantasy_pixel_sprites/stall6_gold_upgrade_100x150.png").convert_alpha()
stall6_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall6_gold_upgrade_highlight_100x150.png").convert_alpha()
stall7_img = pygame.image.load("fantasy_pixel_sprites/stall7_potion_upgrade_100x150.png").convert_alpha()
stall7_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall7_potion_upgrade_highlight_100x150.png").convert_alpha()
stall8_img = pygame.image.load("fantasy_pixel_sprites/stall8_magic_upgrade_100x150.png").convert_alpha()
stall8_highlight_img = pygame.image.load("fantasy_pixel_sprites/stall8_magic_upgrade_highlight_100x150.png").convert_alpha()

# Replace the gray shop/stall rectangles in your shopmode block with:
screen.blit(shop_panel_img, shop)

stall_images = [
    (stall1, stall1_img, stall1_highlight_img),
    (stall2, stall2_img, stall2_highlight_img),
    (stall3, stall3_img, stall3_highlight_img),
    (stall4, stall4_img, stall4_highlight_img),
    (stall5, stall5_img, stall5_highlight_img),
    (stall6, stall6_img, stall6_highlight_img),
    (stall7, stall7_img, stall7_highlight_img),
    (stall8, stall8_img, stall8_highlight_img),
]

for rect, normal_img, highlight_img in stall_images:
    if rect.collidepoint(mouse_pos):
        screen.blit(highlight_img, rect)
    else:
        screen.blit(normal_img, rect)
