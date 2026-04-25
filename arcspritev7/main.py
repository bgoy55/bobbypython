#video 7 Sprite class
import arcade

WIDTH = 800
HEIGHT = 600
class GameWindow(arcade.Window):   #from arcade.Window class; images from kenney.nl
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE) #below define variables
        #Make player object variable from Sprite class
        self.player3 = arcade.Sprite("images/tankgreenbody.png") #create play object in images folder
        self.player3.center_x = 200  #starting coordinates
        self.player3.center_y = 100
        self.player2 = arcade.Sprite("images/bear.png",0.3)  #scales to 3/10 of size
        #self.player2 = arcade.Sprite("images\bear.png",0.3)
        #images\bear.png
        
        self.player2.center_x = 400
        self.player2.center_y = 300
        self.player = arcade.Sprite("images/mario.png", 0.5) #scales to half of size
        self.player.center_x = 600
        self.player.center_y = 300
        #self.player.change_x = 3  #rate of change of X & works in concert with  on_update
        self.player2.change_x = 2
        self.player3.change_x = 1
        #self.player3.change_angle = 4 #rate of change of angle in concert with on_update
        
        
    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        self.player.draw()  #draw the image defined above 60x/sec
        self.player2.draw()
        self.player3.draw()
                    
    def on_update(self, delta_time):
        self.player.update()  #change position of player if I change x, y or angle
        self.player2.update() #takes change_x
        self.player3.update()
        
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
    window = GameWindow(WIDTH, HEIGHT, "Sprites, Tank")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        