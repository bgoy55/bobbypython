import arcade

#print("hello")

WIDTH = 800
HEIGHT = 600

class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)

    def on_draw(self):
        arcade.start_render()
        arcade.draw_text("Hello Class!", 100, HEIGHT/2,arcade.color.BLACK,30)
    
    def on_update(self,delta_time):
        pass
        
def main():
    window = GameWindow(WIDTH, HEIGHT, "Basic Drawing")
    #print('halfway')
    arcade.run()
    #print("out")
    
    
if __name__ == "__main__":
    main()
        
        
        