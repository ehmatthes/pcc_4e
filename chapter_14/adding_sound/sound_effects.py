from pygame import mixer

mixer.init()
fire_bullet = mixer.Sound("sounds/laser1.wav")
fleet_drop = mixer.Sound("sounds/explosion_6.wav")
alien_hit = mixer.Sound("sounds/explosion_2.wav")

fire_bullet.set_volume(0.75)
fleet_drop.set_volume(1.0)
alien_hit.set_volume(0.75)
