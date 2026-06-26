import numpy as np
import pygame


class ParticleSystem:

    def __init__(self, gravity: float) -> None:
        self.gravity = gravity
        self.particles: set["Particle"] = set()
        self.rng = np.random.default_rng()

    def step(self, dt: float) -> None:
        for particle in self.particles:
            particle.step(dt)
        dead = {p for p in self.particles if p.lifetime < 0}
        self.particles -= dead

    def render(self, width: int, height: float) -> pygame.Surface:
        surface = pygame.Surface((width, height), pygame.SRCALPHA, 32)
        for particle in self.particles:
            particle.render(surface)
        return surface

    def explode(
        self, pos: tuple[float, float], n: int, color: tuple[int, int, int]
    ) -> None:
        self.particles |= {
            Particle(
                pos, self.rng.uniform(100, 300), color, self.rng.uniform(0.1, 2), self
            )
            for _ in range(n)
            }


class Particle:

    def __init__(
        self,
        pos: tuple[float, float],
        speed: float,
        color: tuple[int, int, int],
        lifetime: float,
        system: ParticleSystem,
    ) -> None:
        self.pos = np.array(pos)
        self.system = system
        self.randomize_vel(speed)
        self.color = color
        self.lifetime = lifetime

    def step(self, dt: float) -> None:
        self.vel[1] += self.system.gravity
        self.pos += self.vel * dt
        self.lifetime -= dt

    def render(self, surface: pygame.Surface) -> None:
        pygame.draw.circle(surface, self.color, tuple(self.pos), radius=10*self.lifetime/2)

    def randomize_vel(self, speed: float) -> None:
        angle = self.system.rng.uniform(0, 2*np.pi)
        self.vel = speed * np.array([np.cos(angle), np.sin(angle)])
