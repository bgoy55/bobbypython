#basic shell with hello class print
import arcade

WIDTH = 800
HEIGHT = 600

class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)

    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        arcade.draw_text("Hello Class!", 100, HEIGHT/2,arcade.color.BLACK,30)
    
    def on_update(self,delta_time):
        #called to update our objects automatically 60 times a second
        pass
        
def main():
    window = GameWindow(WIDTH, HEIGHT, "Basic Drawing")
    arcade.run()
    
    
if __name__ == "__main__":
    main()
        
        
        