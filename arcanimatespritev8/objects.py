#video 8 Animated Sprites LR
import arcade

class Tank(arcade.Sprite):   #Tanks object is subclass of Sprite
    def __init__(self):   #to create sprite, we need filename and scaling
        super().__init__() #we don't want to send 1 filename since many so use dafault init call no args
        
        #below define variables
        #images from kenney.nl
        texture = arcade.load_texture("images/tanks_tankGreen_body1RIGHT.png")
        self.textures.append(texture)     #add to my textures list
        texture = arcade.load_texture("images/tanks_tankGreen_body6LEFT.png")
        self.textures.append(texture)     #add to my textures list
        #by default, face right
        self.texture = self.textures[0]   #1st one faces right initially
        #self.texture = self.textures[1]    #2nd one faces left
        #is equivalent to:
        #or I can self.set_texture(0)  #or I can self.set_texture(1)  
               
        #self.player3.change_angle = 4 #rate of change of angle in concert with on_update
        #texture is current variable for sprite when draw() method is called on sprite in current frame
        #sets current "texture" variable to be a Texture object created from tank.pgn image and add 
        #it to the "textures" list
        #textures plura is a list of all images for this Sprite object; for ex. an explosion Sprite object
        #can have a list of textures/images representng various phases of an explosion
        #texture = arcade.load_texture("images/tankgreenbody.png")  
        #self.texture= self.textrues[0] #set current texture to be 1st texture in a list
        #set_texture(index) set the current textrue to be the texture at postions given by index in textures list
        #so self.texture=self.textures[0] is equivalent to self.set_texture(0)
        
    def update(self):  #not on_update
        super().update()  #subclass of Sprite
    #figure out if we should face left or right
        if self.change_x > 0:
            self.set_texture(0)
        elif self.change_x < 0:
            self.set_texture(1)
        
        
    
        
        
        