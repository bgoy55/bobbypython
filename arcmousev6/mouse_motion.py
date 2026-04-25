#mouse input video #6 motion
import arcade

WIDTH = 800
HEIGHT = 600
#from arcade.Window class
class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE) #below define variables
        self.center_x = width/2
        self.center_y = height/2
        self.radius = 50
        #self.set_mouse_visible(False)
        
    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        arcade.draw_circle_filled(self.center_x, self.center_y, self.radius, arcade.color.RED)
                    
    def on_mouse_motion(self, x, y, dx, dy): #called automatically to detect mouse motion
        self.center_x = x
        self.center_y = y
    
def main():
    window = GameWindow(WIDTH, HEIGHT, "Mouse Motion")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        