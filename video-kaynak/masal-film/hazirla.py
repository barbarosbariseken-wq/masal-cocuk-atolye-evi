from PIL import Image,ImageEnhance,ImageOps
import subprocess,os,glob
I='/home/claude/masal-cocuk-atolye-evi/assets/img/'; D='/home/claude/drv/'
P={'ucurtma1':I+'arsiv/ucurtma-1.jpg','ucus':I+'arsiv/ucurtma-ucus.jpg','yapim':I+'arsiv/ucurtma-yapim.jpg','ekipmasa':I+'arsiv/ucurtma-ekip.jpg','cikartma':I+'arsiv/ucurtma-cikartma.jpg',
'boya':I+'yeniyil-2027/20-boya.jpg','dans':D+'7203.jpg','sahne':D+'7176.jpg','fircala':D+'3839.jpg','tepsi':D+'3870.jpg','kitap':D+'3690.jpg','canta':D+'3809.jpg','kurabiye':D+'3914.jpg','celenk':D+'7233.jpg','kalabalik':D+'3575.jpg',
'kalp':I+'yeniyil-2027/14.jpg','masa':I+'yeniyil-2027/05.jpg','selfi':I+'yeniyil-2027/15.jpg','p2027':I+'yeniyil-2027/02.jpg','kenter':I+'yeniyil-2027/01.jpg','uclu':I+'yeniyil-2027/13.jpg','kedi':I+'yeniyil-2027/23-kedi.jpg','kart':I+'yeniyil-2027/41-kart.jpg','figur':I+'yeniyil-2027/46-figur.jpg','celenk2':I+'yeniyil-2027/21-celenk.jpg',
'nisanekip':I+'sahne-ekip.jpg','agaclar':I+'yilbasi-1.jpg','yerde':I+'atolye-1.jpg','kartlar':I+'arsiv/yilbasi-kartlar.jpg','salon':I+'arsiv/atolye-salon.jpg','cerceve':I+'arsiv/yilbasi-2026-cerceve.jpg'}
for k,f in P.items():
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); im.thumbnail((1400,1400),Image.LANCZOS)
    im=ImageEnhance.Brightness(im).enhance(1.07); im=ImageEnhance.Color(im).enhance(1.12); im=ImageEnhance.Contrast(im).enhance(1.04)
    im.save(f'a/{k}.jpg',quality=93)
V='/home/claude/masal-cocuk-atolye-evi/assets/video/'
for n,f,ss,d,w in (('nisan','23nisan.mp4',0,5,640),('yeniyil','yeniyil-2027-sahne.mp4',4,5,640),('selam','yeniyil-2027-selam.mp4',0,6.6,960)):
    os.makedirs('a/'+n,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',V+f,'-vf',f'fps=30,scale={w}:-2:flags=lanczos,eq=brightness=0.02:saturation=1.1,unsharp=5:5:0.5','-q:v','3',f'a/{n}/%03d.jpg'],check=True)
    print(n,len(glob.glob(f'a/{n}/*.jpg')))
Image.open('/home/claude/masal-cocuk-atolye-evi/assets/img/logo.jpg').save('a/logo.png')
print(Image.open('a/logo.png').getpixel((3,3)))
