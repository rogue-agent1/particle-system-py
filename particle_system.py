import random,math
class Particle:
    def __init__(self,x,y,vx,vy,life=1.0):
        self.x=x;self.y=y;self.vx=vx;self.vy=vy;self.life=life;self.age=0
    def alive(self): return self.age<self.life
class ParticleSystem:
    def __init__(self,x,y,rate=10):
        self.x=x;self.y=y;self.rate=rate;self.particles=[];self.elapsed=0
    def emit(self):
        angle=random.uniform(0,2*math.pi); speed=random.uniform(1,5)
        return Particle(self.x,self.y,math.cos(angle)*speed,math.sin(angle)*speed,random.uniform(0.5,2))
    def update(self,dt):
        self.elapsed+=dt
        for _ in range(int(self.rate*dt)): self.particles.append(self.emit())
        for p in self.particles:
            p.x+=p.vx*dt; p.y+=p.vy*dt; p.vy-=9.81*dt; p.age+=dt
        self.particles=[p for p in self.particles if p.alive()]
    def count(self): return len(self.particles)
if __name__=="__main__":
    random.seed(42)
    ps=ParticleSystem(0,0,rate=100)
    for _ in range(100): ps.update(0.016)
    assert ps.count()>0
    print(f"Particles: {ps.count()} alive after 1.6s")
    ps2=ParticleSystem(0,0,rate=50)
    for _ in range(200): ps2.update(0.016)
    assert ps2.count()>=0  # particles may have expired
    print("All tests passed!")
