# the 24 world pictures on the game 2 page, from mvr2/prev/webart (mvr2/test/webart.mjs takes them)
from PIL import Image;import os
I='jungle frost volcano cosmic shores bamboo desert haunted candy reef glowcap autumn blossom thunder caverns bayou sky neon ruins tundra toxic savanna dream paradise'.split();B='C:/Users/jason/mvr2/prev/webart/';O='C:/Users/jason/monkey-vine-rush-website/img/two/'
for i,w in enumerate(I):
    a=Image.open(B+w+'-1.png').convert('RGB');big=i in(0,2,4,8);n=(1280,620) if big else (900,436);a.resize(n,3).save(O+f'w{i}.webp',quality=80)
W=Image.new('RGB',(6*320,4*160))
for i in range(24):W.paste(Image.open(O+f'w{i}.webp').resize((318,154)),(i%6*320,i//6*160))
W.save('C:/Users/jason/AppData/Local/Temp/claude/s/508838698673/scratchpad/w24.jpg')
