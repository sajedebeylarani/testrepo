from vpython import * 
 
# تنظیمات صحنه  
scene = canvas(title='3D Minion', width=800, height=600, background=color.white)  
 
# بدنه مینیون ها 
body = ellipsoid(pos=vector(0,0,0), length=3.5, height=4, width=1, color=color.orange)  
 
body = ellipsoid(pos=vector(5,0,0), length=3.5, height=4, width=1, color=color.blue) 
body = ellipsoid(pos=vector(-5.5,0,0), length=3.5, height=5, width=1, color=color.green) 
# چشم‌ها  
eye_pos = vector(0, 0.5, 1)  
eye = sphere(pos=eye_pos, radius=0.5, color=color.white) 
# چشم‌ها  
eye_pos = vector(5, 0.5, 1)  
eye = sphere(pos=eye_pos, radius=0.4, color=color.white) 
eye_pos = vector(4,0.5,1) 
eye = sphere(pos=eye_pos,radius=0.4,color=color.white) 
eye_pos = vector(-5,0.8,1) 
eye = sphere(pos=eye_pos,radius=0.6,color=color.white) 
 
# مردمک چشم (تغییر موقعیت) 
pupil_pos = vector(1, 0.9, -1)  # قرار دادن مردمک کمی جلوتر 
pupil = sphere(pos=pupil_pos, radius=0.2, color=color.black) 
pupil_pos = vector(4.6, 0.5, 2)  # قرار دادن مردمک کمی جلوتر 
pupil = sphere(pos=pupil_pos, radius=0.2, color=color.black) 
pupil_pos = vector(3.6, 0.5, 2)  # قرار دادن مردمک کمی جلوتر 
pupil = sphere(pos=pupil_pos, radius=0.2, color=color.black) 
pupil_pos = vector(-4.6, 0.8, 2)  # قرار دادن مردمک کمی جلوتر 
pupil = sphere(pos=pupil_pos, radius=0.3, color=color.black) 
pupil_pos = vector(0, 0.5, 2)  # قرار دادن مردمک کمی جلوتر 
pupil = sphere(pos=pupil_pos, radius=0.2, color=color.black) 
# دست‌ها  
left_arm = cylinder(pos=vector(-1.5, 0, 1), axis=vector(-1, 1, 2), radius=0.1, color=color.yellow)  
right_arm = cylinder(pos=vector(1.5, 0, 1), axis=vector(1, 1, 2), radius=0.1, color=color.yellow)  
# دست‌ها  
left_arm = cylinder(pos=vector(2.8, 0, 2), axis=vector(-0.8, 1, 2), radius=0.1, color=color.yellow)  
right_arm = cylinder(pos=vector(5.7, 0,2), axis=vector(-1, 1, 2), radius=0.1, color=color.yellow) 
# دست‌ها  
left_arm = cylinder(pos=vector(-6.1, 0, 2), axis=vector(-0.5, 1, 2), radius=0.1, color=color.yellow)  
right_arm = cylinder(pos=vector(-3.2, 0,2), axis=vector(2, 1, 2), radius=0.1, color=color.yellow) 
# پاها  
left_leg = cylinder(pos=vector(-0.5, -1.5, 1), axis=vector(-0.1, -1, 3), radius=0.1, color=color.yellow)  
right_leg = cylinder(pos=vector(0.5, -1.5, 1), axis=vector(0.1, -1, 3), radius=0.1, color=color.yellow)  
left_leg = cylinder(pos=vector(3.7, -1.5, 1), axis=vector(-0.9, -1.2, 1.5), radius=0.1, color=color.yellow) 
right_leg = cylinder(pos=vector(5.4, -1.5, 1), axis=vector(-0.2, -1.2, 1.5), radius=0.1, color=color.yellow)  
left_leg = cylinder(pos=vector(-6.2, -1.5, 1), axis=vector(0, -1.8, 1.5), radius=0.1, color=color.yellow) 
right_leg = cylinder(pos=vector(-4, -1.5, 1), axis=vector(1.2, -1.8, 1.5), radius=0.1, color=color.yellow) 
# لبخند  
smile = curve(pos=[vector(-0.6, -0.5, 2), vector(0, -0.7, 3), vector(0.6, -0.5, 2)], radius=0.03, color=color.black)  
smile = curve(pos=[vector(3.4, -0.5, 2), vector(3.75, -0.7, 3), vector(4.9, -0.5, 2)], radius=0.03, color=color.black) 
smile = curve(pos=[vector(-5.25, -0.5, 2), vector(-4.2, -0.7, 3), vector(-4, -0.5, 2)], radius=0.03, color=color.black) 
# مشاهده 3D  
while True:  
    rate(60)  # کنترل فریم ریت