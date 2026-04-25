#video 12 final- calls objects and fish heart
import arcade
import random
from objects import Player
from bugheart import bug_list
from bugheart import heart_list
WIDTH = 800
HEIGHT = 600
class GameWindow(arcade.Window):   #from arcade.Window class; images from kenney.nl
    def make_bug(self):
        self.bug_list.append(arcade.Sprite("images/ladybugL1.png"))
        self.bug_index = len(self.bug_list)-1
        self.bug_list[self.bug_index].center_x = self.width
        self.bug_list[self.bug_index].center_y = random.randint(1, self.width)
        self.bug_list[self.bug_index].angle = random.randint(0,360)
        self.bug_list[self.bug_index].change_x = random.randint(2,6)
        self.bug_list[self.bug_index].change_x = -(self.bug_list[self.bug_index].change_x)
                
    
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE) #below define variables
        self.width = width
        self.player = Player(200,300,0.5)
        #load bug
        self.bug_list = bug_list()  #change var later
        for i in range (8):
            self.make_bug()
        self.player_collision = False
        
    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        self.player.draw()  #draw the image defined above 60x/sec
        if self.player_collision == False:
            self.player.draw()
       
    def on_update(self, delta_time):
        self.player.update()  #not needed since change_x change_y for stars is zero
        self.player.update_animation() #function provide logic of changing texture
        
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
    window = GameWindow(WIDTH, HEIGHT, "Animated Walking Sprites")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        