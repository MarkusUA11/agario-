from pygame import Rect, draw

class Platform:
    def __init__(self,x,y,w,h,color):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.color = color
        self.rect = Rect(self.x,self.y.self.w,self.h)

    def move(self):
        key = key.get_pressed()
        if keys[K_a]:self.rect.x -= 5
        if keys[K_d]:self.rect.x += 5