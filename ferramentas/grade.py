import sys
from PIL import Image,ImageDraw
f,x0,y0,x1,y1,step,out=sys.argv[1],*map(int,sys.argv[2:7]),sys.argv[7]
im=Image.open(f).convert('RGB').crop((x0,y0,x1,y1)); d=ImageDraw.Draw(im)
for x in range((x0//step+1)*step,x1,step): d.line([(x-x0,0),(x-x0,im.height)],fill=(0,255,255)); d.text((x-x0+2,2),str(x),fill=(0,255,255))
for y in range((y0//step+1)*step,y1,step): d.line([(0,y-y0),(im.width,y-y0)],fill=(255,255,0)); d.text((2,y-y0+2),str(y),fill=(255,255,0))
im.save(out)
