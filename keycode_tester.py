from casioplot import *

while True:
  k = getkey()
  if k != None:
    clear_screen()
    draw_string(100,100,str(k))
    show_screen()
