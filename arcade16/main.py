import arcade
import os
from objects import Player
from explosionobjects import Explosion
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
        #self.player = arcade.Sprite("images/zombie_right01.png",1.0)
        self.player = Player(200,300,1.0)
        self.player.center_x = 100
        self.player.center_y = 100
        self.ball = Ball("images/ladybugL1.png",0.5)
        self.ball.center_x = 200
        self.ball.center_y = 200
        self.collided = False #SpriteList of all Explosion Sprites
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
        
        
    def on_draw(self):
        arcade.start_render()
        self.player.draw()   
        self.ball.draw()
        self.explosion_list.draw()  #draw the image defined above 60x/sec
        if self.collided:
            arcade.draw_text("I hot hit", 200, 200, arcade.color.RED, 100)
            explosion = Explosion(self.explosion_texture_list)
            explosion.center_x = self.ball.center_x
            explosion.center_y = self.ball.center_y
            self.explosion_list.append(explosion)
        
    def on_update(self, delta_time):
        #delta_time = 1
        self.player.update() 
        self.player.update_animation()
        self.ball.update()
        self.collided = arcade.check_for_collision(self.player, self.ball)
        self.explosion_list.update()
        if self.collided != True:
            self.collided = arcade.check_for_collision(self.player,self.ball)
        
    def on_key_press(self, key, modifiers):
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