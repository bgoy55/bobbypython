#arcade 16 from video 11 Animated Walking Sprites 
import arcade

class Player(arcade.AnimatedWalkingSprite):   #Tanks object is subclass of Sprite
    def __init__(self, center_x= 0, center_y= 0, scale=1):   #to create sprite, we need filename and scaling
        super().__init__(center_x=center_x, center_y=center_y, scale=scale)
        #copy paste from AnimatedWalkingSprite class
        #self.state = FACE_RIGHT #LN error
        self.stand_right_textures = []
        self.stand_left_textures = []
        self.walk_left_textures = []
        self.walk_right_textures = []
        self.walk_up_textures = []
        self.walk_down_textures = []
        self.cur_texture_index = 0
        self.texture_change_distance = 20
        self.last_texture_change_center_x = center_x
        self.last_texture_change_center_y = center_y
        
        for i in range(1,3):
            texture_name = f"images/zombie_right{i:02}.png"
            texture = arcade.load_texture(texture_name)
            self.walk_right_textures.append(texture)
            if i == 1:
                self.stand_right_textures.append(texture)
        for i in range(1,3):
            texture_name = f"images/zombie_left{i:02}.png"
            texture = arcade.load_texture(texture_name)
            self.walk_left_textures.append(texture)
            if i == 1:
                self.stand_left_textures.append(texture)
        for i in range(1,3):
            texture_name = f"images/zombie_up{i:02}.png"
            texture = arcade.load_texture(texture_name)
            self.walk_up_textures.append(texture)
        for i in range(1,3):
            texture_name = f"images/zombie_down{i:02}.png"
            texture = arcade.load_texture(texture_name)
            self.walk_down_textures.append(texture)
        
        
        
        
        


        
    # def update(self):  #not on_update   THIS GAVE ERROR from previous program
    #     super().update()  #subclass of Sprite
    # #figure out if we should face left or right
    #     if self.change_x > 0:
    #         self.set_texture(0)
    #     elif self.change_x < 0:
    #         self.set_texture(1)
        
        
    
        
        
        