#video 9 SpriteList Class
import arcade

WIDTH = 800
HEIGHT = 600
class GameWindow(arcade.Window):   #from arcade.Window class; images from kenney.nl
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE) #below define variables
        #Make tank object variable from Sprite class & make tank_list var from SpriteList class
        self.tank = arcade.Sprite("images/tanks_tankGreen_body1RIGHT.png")  #make tank var
        #self.tank.angle = 90  #if you want initial angle turned ccw 90 degrees
        self.tank_list = arcade.SpriteList()   #var for list
        self.tank_list.append(self.tank)    
        self.star_list = arcade.SpriteList()
        for i in range(100, WIDTH, 200):
            star = arcade.Sprite("images/meteor_SE.png", 0.8)    
            star.center_x = i
            star.center_y = 500
            self.star_list.append(star)
        
    def on_draw(self):
        #called automatically 60 times a second to draw objects
        arcade.start_render()
        self.tank_list.draw()  #draw the image defined above 60x/sec
        # self.player2.draw()
        # self.player3.draw()
        #self.star_list.kill(star)
        self.star_list.draw()
                    
    def on_update(self, delta_time):
        self.tank_list.update()
        #self.player.update()  #change position of player if I change x, y or angle
        # self.player2.update() #takes change_x
        # self.player3.update()
        #self.star_list.remove(star_list.star)
        self.star_list.update()  #not needed since change_x change_y for stars is zero
        
        
    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.tank.change_x = -5
        elif key == arcade.key.RIGHT:
            self.tank.change_x = 5
        elif key == arcade.key.UP:
            self.tank.change_y = 5
        elif key == arcade.key.DOWN:
            self.tank.change_y = -5
        elif key == arcade.key.A:    #add this rotates angle by hitting A key
            self.tank.angle += 90    #slower
            #self.player.change_angle = 90  #@@moves it 90 with each A key hit; releases too fast
            
    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.tank.change_x = 0
        elif key == arcade.key.RIGHT:
            self.tank.change_x = 0
        elif key == arcade.key.UP:
            self.tank.change_y = 0
        elif key == arcade.key.DOWN:
            self.tank.change_y = 0
        # elif key == arcade.key.A:    #add this
        #     self.player.change_angle = 0  #works in concert with @@
    
def main():
    window = GameWindow(WIDTH, HEIGHT, "SpriteList Class")
    arcade.run()
if __name__ == "__main__":
    main()
        
        
        