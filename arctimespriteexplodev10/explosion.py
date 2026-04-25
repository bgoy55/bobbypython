#video TimeSpriteList, Explosions video 10
import arcade
from objects import Explosion
WIDTH = 800
HEIGHT = 600
class GameWindow(arcade.Window):   #from arcade.Window class; images from kenney.nl
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE) #below define variables
        #SpriteList of all Explosion Sprites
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
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        self.explosion_list.draw()  #draw the image defined above 60x/sec
                    
    def on_update(self, delta_time):
        self.explosion_list.update()
    
    def on_mouse_press(self, x, y, button, modifiers):
        explosion = Explosion(self.explosion_texture_list)
        explosion.center_x = x
        explosion.center_y = y
        self.explosion_list.append(explosion)
    
def main():
    window = GameWindow(WIDTH, HEIGHT, "TimeSprite, Explosions")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        