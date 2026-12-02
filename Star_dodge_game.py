
from casioplot import *
from random import *

best = 0

while True:
  x = 180
  obs = []
  score = 0
  stay = 0
  old = x

  while True:
    k = getkey()
    if k == 23 and x > 12:
      x -= 12
    if k == 25 and x < 360:
      x += 12

    if x == old:
      stay += 1
    else:
      stay = 0
    old = x

    if stay == 25:
      obs.append([x,0])

    if randint(1,max(2,4-score//150)) == 1:
      obs.append([randint(10,360),0])

    v = min(16,10+score//100)

    clear_screen()
    draw_string(x,165,"A",(0,0,255),"large")
    draw_string(5,5,"SCORE:"+str(score))

    hit = False
    for o in obs:
      o[1] += v
      draw_string(o[0],o[1],"*",(255,0,0),"large")
      if abs(o[0]-x) < 12 and 175 < o[1] < 205:
        hit = True

    obs = [o for o in obs if o[1] < 216]
    show_screen()

    if hit:
      break

    score += 1
    for i in range(1000):
      pass

  best = max(best,score)
  clear_screen()
  draw_string(120,75,"GAME OVER",(0,255,0),"large")
  draw_string(120,105,"SCORE:"+str(score))
  draw_string(120,125,"BEST:"+str(best))
  draw_string(100,155,"PRESS OK")
  show_screen()

  while getkey() != 24:
    pass
  while getkey() == 24:
    pass
