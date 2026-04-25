#mouse input video #6 press mouse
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
        self.change_x = 0
        self.change_y = 0
        self.set_mouse_visible(True)
        
    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        arcade.draw_rectangle_filled(self.center_x, self.center_y, 40, 40, arcade.color.BLUE)
       
    def on_update(self,delta_time):
        #called to update our objects 60 times a second
        self.center_x += self.change_x
        self.center_y += self.change_y
    
    def on_mouse_press(self, x, y, button, modifiers): #called when ouse pressed
        self.center_x = x
        self.center_y = y
        
    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.change_x = -5
        elif key == arcade.key.RIGHT:
            self.change_x = 5
        elif key == arcade.key.UP:
            self.change_y = 5
        elif key == arcade.key.DOWN:
            self.change_y = -5
        #return super().on_key_press(symbol, modifiers)
    
    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.change_x = 0
        elif key == arcade.key.RIGHT:
            self.change_x = 0
        elif key == arcade.key.UP:
            self.change_y = 0
        elif key == arcade.key.DOWN:
            self.change_y = 0
        #return super().on_key_release(symbol, modifiers)
        
def main():
    window = GameWindow(WIDTH, HEIGHT, "Mouse Press")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        