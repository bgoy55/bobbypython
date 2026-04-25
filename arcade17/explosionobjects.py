#video 10 Animated Sprites Explosions
import arcade

class Explosion(arcade.Sprite):   #This class creates an explosion animation
    def __init__(self, texture_list):    
        super().__init__() 
        self.textures = texture_list  #make explosion sprite by initialize sprite and initialize images
        self.texture_index = 0 #initialize current texture
        self.set_texture(self.texture_index)  #when we draw 1st explosion it will be 1st image from this list
        #or self.texture = self.textures[0]
        #to make explosion slower
        self.frame_count = 0
        
                
    def update(self):  #not on_update; every frame or every fixed number of frames; called from explosion.py
        super().update()  #subclass of Sprite
        if self.frame_count % 9 == 0:
            self.texture_index += 1  #cycles thru all textures and displays them 1 by 1
            if self.texture_index < len(self.textures):
                self.set_texture(self.texture_index)
            else:
                self.kill()  #remove explosion from all sprite list
            
            
    

        
        
    
        
        
        