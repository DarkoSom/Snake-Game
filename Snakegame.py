import pygame
import random
import pygame
import sys

pygame.init()

INFO = pygame.display.Info()
ScreenWidth, ScreenHeight = INFO.current_w, INFO.current_h
CELL = 22
GRID_X = (ScreenWidth - 80) // CELL
GRID_Y = (ScreenHeight - 80) // CELL

screen = pygame.display.set_mode((ScreenWidth, ScreenHeight), pygame.FULLSCREEN)
pygame.display.set_caption("game")
clock = pygame.time.Clock()

BG = (11, 19, 43)
BoardColor = (15, 32, 39)
ColorSnake1 = (91, 192, 190)
ColorSnake2 = (58, 134, 255)
SnakeFruitsColor = (247, 184, 1)
CardColor = (28, 37, 65)
WHITE = (255, 255, 255)

font = pygame.font.SysFont("segoeui", 22)
big_font = pygame.font.SysFont("segoeui", 34, bold=True)






#
#
# try:
#     eat_sound= pygame.Mixer.Sounds("eat.wav")
#     dead_sound = pygame.Mixer.Sound("dead.wav")
# except:
#     eat_sound = dead_sound = False
#
#


try:
    eat_sound = pygame.mixer.Sound("eat.wav")
    dead_sound = pygame.mixer.Sound("dead.wav")
except:
    eat_sound = dead_sound = None


def drawBg(surface, rect, color, r=14):
    pygame.draw.rect(surface, color, rect, border_radius=r)


def MainShaashad():
    screen.fill((0, 0, 0))
    board = pygame.Rect(40, 40, ScreenWidth - 80, ScreenHeight - 80)
    drawBg(screen, board, BoardColor, 32)
    return board


def Fruits(CabirkaMaska):
    while True:
        pos = (random.randint(0, GRID_X - 1), random.randint(0, GRID_Y - 1))
        if pos not in CabirkaMaska:
            return pos


def resultScreen(ScoreSnake):
    overlay = pygame.Surface((ScreenWidth, ScreenHeight), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    screen.blit(overlay, (0, 0))

    card = pygame.Rect(ScreenWidth // 2 - 170, ScreenHeight // 2 - 140, 340, 260)
    drawBg(screen, card, CardColor, 22)

    title = big_font.render("Game Over", True, WHITE)
    screen.blit(title, (card.centerx - title.get_width() // 2, card.y + 22))

    score_txt = font.render(f"Score: {ScoreSnake}", True, WHITE)
    screen.blit(score_txt, (card.centerx - score_txt.get_width() // 2, card.y + 70))

    play = pygame.Rect(card.x + 40, card.y + 120, 260, 46)
    exitb = pygame.Rect(card.x + 40, card.y + 180, 260, 46)

    drawBg(screen, play, ColorSnake1, 14)
    drawBg(screen, exitb, (239, 71, 111), 14)

    screen.blit(font.render("Play Again", True, (0, 0, 0)),
                (play.centerx - 48, play.centery - 10))
    screen.blit(font.render("Exit", True, WHITE),
                (exitb.centerx - 16, exitb.centery - 10))

    pygame.display.flip()

    while True:
        for e in pygame.event.get():
            # if exitb.collidepoint(e.pos):
            #     pygame.quit();
            #     sys.exit()
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                if play.collidepoint(e.pos):
                    return True
                if exitb.collidepoint(e.pos):
                    pygame.quit(); sys.exit()





while True:
    CabirkaMaska = [(5, 5)]
    DirectionSnake = (1, 0)
    SnakeFruits = Fruits(CabirkaMaska)
    ScoreSnake = 0
    SpeedSnake = 8
    offset = 0.0

    running = True
    while running:
        clock.tick(60)
        offset += SpeedSnake / 60



        if offset < 1:
            continue
        offset = 0

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if e.key == pygame.K_UP and DirectionSnake != (0, 1):
                    DirectionSnake = (0, -1)
                if e.key == pygame.K_DOWN and DirectionSnake != (0, -1):
                    DirectionSnake = (0, 1)
                if e.key == pygame.K_LEFT and DirectionSnake != (1, 0):
                    DirectionSnake = (-1, 0)
                if e.key == pygame.K_RIGHT and DirectionSnake != (-1, 0):
                    DirectionSnake = (1, 0)




            if e.type == pygame.FINGERDOWN:
                start = e.x, e.y
            if e.type == pygame.FINGERUP:
                dx = e.x - start[0]
                dy = e.y - start[1]
                if abs(dx) > abs(dy):
                    DirectionSnake = (1, 0) if dx > 0 else (-1, 0)
                else:
                    DirectionSnake = (0, 1) if dy > 0 else (0, -1)

        head = CabirkaMaska[0]
        new = (head[0] + DirectionSnake[0], head[1] + DirectionSnake[1])

        if (new[0] < 0 or new[1] < 0 or new[0] >= GRID_X or new[1] >= GRID_Y or new in CabirkaMaska):
            if dead_sound: dead_sound.play()
            running = False
            break

        CabirkaMaska.insert(0, new)
        if new == SnakeFruits:
            ScoreSnake += 1
            SpeedSnake = min(20, SpeedSnake + 0.4)
            if eat_sound: eat_sound.play()
            SnakeFruits = Fruits(CabirkaMaska)
        else:
            CabirkaMaska.pop()

        board = MainShaashad()


        # score_draw = font.render(Score {ScoreSnake}", True, WHITE)
        # screen.blit(score_draw, (board.x + 10, board.y - 30))





        score_draw = font.render(f"Score {ScoreSnake}", True, WHITE)
        screen.blit(score_draw, (board.x + 20, board.y - 30))




        fx = board.x + SnakeFruits[0] * CELL
        fy = board.y + SnakeFruits[1] * CELL
        drawBg(screen, pygame.Rect(fx + 6, fy + 6, 12, 12), SnakeFruitsColor, 6)
        # return,










        for i, (x, y) in enumerate(CabirkaMaska):
            px = board.x + x * CELL
            py = board.y + y * CELL
            color = ColorSnake1 if i == 0 else ColorSnake2
            drawBg(screen, pygame.Rect(px + 3, py + 3, 16, 16), color, 8)

        pygame.display.flip()






    if not resultScreen(ScoreSnake):
        break
        #continue





















































