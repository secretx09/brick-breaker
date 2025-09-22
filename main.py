import pygame
from settings import Settings
from brick import Brick
from paddle import Paddle
from ball import Ball
from level import Level


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((
            self.settings.screen_width, 
            self.settings.screen_height
            ))
        pygame.display.set_caption("Brick Breaker")

        self.paddle = Paddle(self)
        self.ball = Ball(self)
        self.balls = pygame.sprite.Group()
        self.balls.add(self.ball)
        self.bricks = pygame.sprite.Group()
        self.running = True
        self.level = Level()
        self._create_level()

    def _create_level(self):
        level = Level()
        level1 = level.level_1
        for i, row in enumerate(level1):
            for k, value in enumerate(row):
                if value > 0:
                    brick = Brick(self, 
                                       k*self.settings.brick_width, 
                                       i*self.settings.brick_height)
                    
                    self.bricks.add(brick)


    def run(self):
        #Runs the main loop
        while self.running:
            self._check_events()
            self._update_screen()
            self._draw_screen()

    def _update_screen(self):
        """Update""" 
        self.ball.update()
        self.paddle.update()
        self._check_collisions()
        self._check_ball_boundaries()

    def _draw_screen(self):
        """Draw screen"""
        self.screen.fill(self.settings.bg_color)
        for brick in self.bricks.sprites():
            brick.draw()
        self.ball.draw()
        self.paddle.draw()

        pygame.display.flip()

    def _check_events(self):
        #Check if you are trying to move the paddle
        for event in pygame.event.get():
            
            if event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.QUIT:
                self.running = False
            
    def _check_keydown_events(self, event):
        #Move the paddle
        if event.key == pygame.K_RIGHT:
            self.paddle.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.paddle.moving_left = True

    def _check_keyup_events(self, event):
        #Stop the paddle from moving
        if event.key == pygame.K_RIGHT:
            self.paddle.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.paddle.moving_left = False

    def _check_collisions(self):
        #Bounce off the top
        if self.ball.pos[1] <= self.screen.get_rect().top:
            self.ball.y_speed *= -1

        #Bounce off the walls
            

        #Bounce off the paddle
        if pygame.sprite.spritecollide(self.paddle, self.balls, False):
            self.ball.y_speed *= -1
            self._calculate_x_speed(self.paddle.rect)

        #Hit bricks
            collisions = pygame.sprite.groupcollide(self.balls, self.bricks, False, True)
            if collisions:
                self.ball.y_speed *= -1
                #self._calculate_x_speed()

    def _calculate_x_speed(self, rectangle):
        self.ball.x_speed =( self.ball.rect.midbottom[0] - rectangle.midbottom[0]) / rectangle.width

    
    def _check_ball_boundaries(self):
        if self.ball.rect.top > self.screen.get_rect().bottom:
            self.ball.spawn_ball()

    def _check_win(self):
        if len(self.bricks) == 0:
            self.current_level += 1
            self._create_level()
            self.ball.spawn_ball()



game = Game()
game.run()