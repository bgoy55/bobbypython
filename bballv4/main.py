#video #4 bouncing ball;basic shell with hello class print
import arcade

WIDTH = 800
HEIGHT = 600
#from arcade.Window class
class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)
        
        self.center_x = WIDTH/2
        self.change_x = 5
        self.radius = 50

    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        #arcade.draw_text("Hello Class!", 100, HEIGHT/2,arcade.color.BLACK,30)
        arcade.draw_circle_filled(self.center_x, HEIGHT/2, self.radius, arcade.color.RED)
    
    def on_update(self,delta_time):
        #called to update our objects 60 times a second
        self.center_x += self.change_x
        
        if self.center_x >= WIDTH-self.radius or self.center_x <= self.radius:
            self.change_x *= -1
        
def main():
    window = GameWindow(WIDTH, HEIGHT, "Basic Bounce")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        