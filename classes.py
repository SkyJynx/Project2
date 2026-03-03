from direct.showbase.ShowBase import ShowBase
from panda3d.core import * 

class Object(ShowBase):
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float):
        self.modelNode = loader.loadModel(modelPath)
        self.modelNode.reparentTo(parentNode)
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec


class Drone(Object):
    droneCount = 0

class ColorDrone(ShowBase):
    droneCount = 0
    #this just DID NOT want to inherit from object and I am tired of fighting with it for the time being. This does WORK and that's going to have to be good enough for now. I've left the regular "drone" class in with the vague hope of sorting that out.
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName:str, texPath: str, posVec: Vec3, scaleVec: float, r = 0.6, g = 0.6, b = 1.0, a = 1.0):
        #loader=loader, modelPath = model path, parentNode = camera node, texPath = texture path, posVec = position, scaleVec = scale ?
        self.modelNode = loader.loadModel(modelPath)
        self.modelNode.reparentTo(parentNode)
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        self.modelNode.setTexture(tex, 1)

        self.scaleNote = scaleVec
        
        self.modelNode.setColorScale(r, g, b, a)
