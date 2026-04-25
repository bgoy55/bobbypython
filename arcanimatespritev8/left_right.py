#video 8 Animated Sprites LR
import arcade
from objects import Tank  #imports Tank class from objects.py

#images\tankgreenbody.png
WIDTH = 800
HEIGHT = 600
class GameWindow(arcade.Window):   #from arcade.Window class; images from kenney.nl
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE) #below define variables
        
        self.player = Tank()
        self.player.center_x = 200
        self.player.center_y = 300
       
        #self.player3.change_angle = 4 #rate of change of angle in concert with on_update
        #texture is current variable for sprite when draw() method is called on sprite in current frame
        #sets current "texture" variable to be a Texture object created from tank.pgn image and add 
        #it to the "textures" list
        #textures plura is a list of all images for this Sprite object; for ex. an explosion Sprite object
        #can have a list of textures/images representng various phases of an explosion
        #texture = arcade.load_texture("images/tankgreenbody.png")  
        #self.texture= self.textrues[0] #set current texture to be 1st texture in a list
        #set_texture(index) set the current textrue to be the texture at postions given by index in textures list
        #so self.texture=self.textures[0] is equivalent to self.set_texture(0)
        
    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        self.player.draw()  #draw the image defined above 60x/sec
        # self.player2.draw()
        # self.player3.draw()            
        
    def on_update(self, delta_time):
        self.player.update()  #change position of player if I change x, y or angle
        # self.player2.update() #takes change_x
        # self.player3.update()
        
    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.player.change_x = -5
        elif key == arcade.key.RIGHT:
            self.player.change_x = 5
        elif key == arcade.key.UP:
            self.player.change_y = 5
        elif key == arcade.key.DOWN:
            self.player.change_y = -5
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
    window = GameWindow(WIDTH, HEIGHT, "Sprites, Tank Left & Right")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        