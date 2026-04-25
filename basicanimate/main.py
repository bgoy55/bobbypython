import arcade
#does TIMER
WIDTH = 800
HEIGHT = 600

class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)
        
        self.timer = 0

    def on_draw(self):
        arcade.start_render()
        arcade.draw_text(f"{self.timer:.2f}", WIDTH/2,HEIGHT/2, arcade.color.BLACK,40)
    
    def on_update(self, delta_time):
        self.timer += delta_time
        
def main():
    windown = GameWindow(WIDTH, HEIGHT, "Basic Drawing")
    arcade.run()
    
if __name__ == "__main__":
    main()
        
        
        