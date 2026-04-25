import arcade
import os
from objects import Player
from explosionobjects import Explosion
from time import sleep
WIDTH = 800
HEIGHT = 600
width = 800
height = 600

class Ball(arcade.Sprite):
    def update(self):
        if self.change_y == 0:
            self.change_x = 5
            self.change_y = 5
        if self.center_x < 10:
            self.change_x = 5
        if self.center_x > width:
            self.change_x = -5
        if self.center_y < 10:
            self.change_y = 5
        if self.center_y > height:
            self.change_y = -5
        self.angle += 3
        self.center_y += self.change_y
        self.center_x += self.change_x
    
class GameWindow(arcade.Window):   #from arcade.Window class; images from kenney.nl
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.RED_DEVIL) #below define variables
        self.player = Player(200,300,1.0)
        #self.player = arcade.Sprite("images/zombie_right01.png")
        self.player.center_x = 100
        self.player.center_y = 100
        self.stop = False
        self.ball_list = arcade.SpriteList()
        for i in range(300, WIDTH, 400):
            ball = Ball("images/ladybugL1.png", 0.8)    
            ball.center_x = i
            ball.center_y = 350
            self.ball_list.append(ball)
        
        # self.ball = Ball("images/ladybugL1.png",0.5)
        # self.ball.center_x = 200
        # self.ball.center_y = 200
               
        self.coin_list = arcade.SpriteList()
        for i in range(200, WIDTH, 400):
            coin = Ball("images/smallcoin.png", 0.8)    
            coin.center_x = i
            coin.center_y = 200
            self.coin_list.append(coin)
        # self.coin = Ball("images/smallcoin.png",1.0)
        # self.coin.center_x = 250
        # self.coin.center_y = 150
        
        self.collided = False #SpriteList of all Explosion Sprites
        self.money = False
        self.explosion_list = arcade.SpriteList()
        #all textures/imags for phases of an explosion
        self.explosion_texture_list = []
        for i in range(1, 12):
            #files from www.explosiongenerator.com are numbered sequentially
            #This code loads all of the explosion0000.pgn to explosion0270.png
            #that are part of this explosion
            #put this here and not in objects so that it's not done each time an object created but used as global
            texture_name = f"explosion/tank_explosion{i:02}.png"
            texture = arcade.load_texture(texture_name)
            self.explosion_texture_list.append(texture)  
        self.hits = 0
        self.scores = 0
        
        
    def on_draw(self):
        arcade.start_render()
        self.player.draw()   
        # self.ball.draw()
        # self.coin.draw()
        self.ball_list.draw()
        self.coin_list.draw()
        self.explosion_list.draw()  #draw the image defined above 60x/sec
        if self.collided:
            self.hits += 1
            sleep(0.03)
            arcade.draw_text(f"I got {self.hits} hit(s)", 200, 200, arcade.color.RED, 100)
            explosion = Explosion(self.explosion_texture_list)
            explosion.center_x = self.player.center_x
            explosion.center_y = self.player.center_y
            self.explosion_list.append(explosion)
            #self.ball_list.remove_from_sprite_lists(ball)
            #self.ball_list.remove(ball)
        if self.stop:
            arcade.draw_text(f"You win!!!!, you got hit {self.hits} times",400,400,arcade.color.BLACK,10)
            
        if self.money:
            self.scores += 1
            if self.scores == 10:
                self.stop = True
            sleep(0.03)
            arcade.draw_text(f"I got {self.scores} $$ coin(s)", 200,200, arcade.color.GREEN,100)
            #self.coin_list.remove(coin)
            #self.coin_list.remove_from_sprite_lists(coin)
            
        # if self.hits > self.scores:
        #     x = int(input("GAME OVER: Press 1 to exit "))
        #     if x == 1:
        #         exit()
                
            
        
    def on_update(self, delta_time):
        #delta_time = 1
        self.player.update() 
        self.player.update_animation()
        # self.ball.update()
        # self.coin.update()
        if self.stop != True:
            self.ball_list.update()
            self.coin_list.update()
            self.collided = arcade.check_for_collision_with_list(self.player, self.ball_list)
        #self.hits += 1
            self.money = arcade.check_for_collision_with_list(self.player, self.coin_list)
        #self.scores += 1
        
            self.explosion_list.update()
            if self.collided != True:
              self.collided = arcade.check_for_collision_with_list(self.player,self.ball_list)
            if self.money != True:
               self.money = arcade.check_for_collision_with_list(self.player,self.coin_list)
        
    def on_key_press(self, key, modifiers):
        if self.stop != True:
            if key == arcade.key.LEFT:
                self.player.change_x = -3
            elif key == arcade.key.RIGHT:
                self.player.change_x = 3
            elif key == arcade.key.UP:
                self.player.change_y = 3
            elif key == arcade.key.DOWN:
                self.player.change_y = -3
            elif key == arcade.key.A:    #add this rotates angle by hitting A key
                self.player.angle += 90    #slower
                #self.player.change_angle = 90  #@@moves it 90 with each A key hit; releases too fast
            
    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.player.change_x = 0
        elif key == arcade.key.RIGHT:
            self.player.change_x = 0
        elif key == arcade.key.UP:
            self.player.change_y = 0
        elif key == arcade.key.DOWN:
            self.player.change_y = 0
        # elif key == arcade.key.A:    #add this
        #     self.player.change_angle = 0  #works in concert with @@
    
def main():
    window = GameWindow(WIDTH, HEIGHT, "animated ball collision game")
    arcade.run()
if __name__ == "__main__":
    main()