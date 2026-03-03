import math, sys, random
from direct.showbase.ShowBase import ShowBase
from direct.task import Task

import classes as classes
import defensepaths as defensePath

#I'm curious what the difference is between "from import *" and "import as"? I had initially typed it as "from import *" before we actually did so following the lecture slides and changed it, but while I can tell there's a funcitonal difference, I'm having a hard time mentally defining it, if that makes sense.


class SpaceJam(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.accept('escape', self.quit) # hit 'escape' to exit game window
    #LOAD UNIVERSE/SKYBOX
        self.Universe = classes.Object(self.loader,"./Assets/Universe/Universe.x", self.render, "Universe", "./Assets/Universe/universe_tex.jpg", (0 ,0, 0), 15000) #note to self to continue trying to get tiling to work in spare time
    
    #LOAD IN SPACE SHIP
        self.Ship = classes.Object(self.loader,"./Assets/Spacejet/spacejet.x", self.render, "Ship", "./Assets/Spacejet/spacejet_C.png", (0, 0, 0), 5)
    #LOAD IN SPACE STATION
        self.Station = classes.Object(self.loader,"./Assets/SpaceStation1B/spaceStation.x", self.render, "Station", "./Assets/SpaceStation1B/SpaceStation1_Dif2.png", (0, 0, 0), 5)

    #LOAD IN PLANETS
        #RED
        self.Planet1 = classes.Object(self.loader,"./Assets/Planets/protoPlanet.x", self.render, "Planet1", "./Assets/Planets/planet1_tex.jpg", (5000, 600, -5000), 350)
        #BLUE
        self.Planet2 = classes.Object(self.loader,"./Assets/Planets/protoPlanet.x", self.render, "Planet2", "./Assets/Planets/planet2_tex.jpg", (900, -900, 900), 650)
        #PINK
        self.Planet3 = classes.Object(self.loader,"./Assets/Planets/protoPlanet.x", self.render, "Planet3", "./Assets/Planets/planet3_tex.jpg", (1200, -6700, 900), 250)
        #PURPLE
        self.Planet4 = classes.Object(self.loader,"./Assets/Planets/protoPlanet.x", self.render, "Planet4", "./Assets/Planets/planet4_tex.jpg", (4000, 1000, 10500), 500)
        #GOLD
        self.Planet5 = classes.Object(self.loader,"./Assets/Planets/protoPlanet.x", self.render, "Planet5", "./Assets/Planets/planet5_tex.jpg", (200, -700, 200), 250)
        #GREEN
        self.Planet6 = classes.Object(self.loader,"./Assets/Planets/protoPlanet.x", self.render, "Planet6", "./Assets/Planets/planet6_tex.jpg", (-5000, -400, -8000), 980)


        self.RedDrone = classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, "RedDrone", "./Assets/DroneDefender/octotoad1_auv.png", (-100, -100, -100), 10,  r = 0.8, g = 0.2, b = 0.2, a = 1.0)
        self.GreenDrone = classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, "GreenDrone", "./Assets/DroneDefender/octotoad1_auv.png", (100, 100, 100), 10,  r = 0.2, g = 0.8, b = 0.2, a = 1.0)
        self.BlueDrone = classes.ColorDrone(self.loader, "./Assets/DroneDefender/DroneDefender.x", self.render, "BlueDrone", "./Assets/DroneDefender/octotoad1_auv.png", (0, 100, -100), 10,  r = 0.2, g = 0.2, b = 0.8, a = 1.0)


    
        fullCycle = 60
        increment = 10
        p = 0
        theta = p
        for j in range(fullCycle):
            classes.Drone.droneCount += 1
            nickName = "Drone" + str(classes.Drone.droneCount)
            defensePath.DrawCloudDefense(self, self.Planet2, nickName) #planet 1 is off in narnia right now, so I switched it to planet 2 for easier testing.
            defensePath.DrawBaseballSeams(self, self.Station, nickName, j, fullCycle, 2)
        #I'm really not sure what's going on with the baseball seams. Given the complicated nature of the math, I am not in a position to go messing around with it right now, but I'm guessing I just mis-typed something when copying from the powerpoint slides that I need a second pair of eyes to identify.
            defensePath.DrawCircleX(self, self.Planet3, nickName, increment, p, theta)
            defensePath.DrawCircleY(self, self.Planet1, nickName, increment, p, theta)
            defensePath.DrawCircleZ(self, self.Planet4, nickName, increment, p, theta)
        #I could not get the circles working, although I'm fairly certain I'm once again missing something relatively small and stupid. For now, I've opted to submit this as-is and lose the points rather than fall even FURTHER behind.

      
    def quit(self):
        sys.exit()

app = SpaceJam()
app.run()

