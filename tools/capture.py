from playwright.sync_api import sync_playwright
from PIL import Image
N=24
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':1280,'height':800})
    pg.goto('file:///home/claude/build/out.html'); pg.wait_for_timeout(2500)
    pg.evaluate("document.body.classList.add('capture','nolbl')")
    pg.evaluate("__api.dims(false)")
    for i in range(N):
        # start from the corner (street) side, rotate around
        deg = 40 + i*360/N
        pg.evaluate(f"__api.orbit({deg}, 27, 10)"); pg.wait_for_timeout(250)
        pg.screenshot(path=f'cap/f{i:02d}.png')
    pg.evaluate("document.body.classList.remove('nolbl')"); pg.evaluate("__api.dims(true)")
    views={
      'corner':("ext","[21,6,30]","[6,3,11]"),
      'east':("ext","[25,4,15]","[8,3,12]"),
      'yard':("ext","[17,10,-13]","[5,2,6]"),
      'top':("ext","[6.6,40,10.01]","[6.6,0,10]"),
      'eve':("eve","[19,3.2,28]","[6,3.2,11]"),
      'g':("g","[6.5,19,22]","[5,1,10]"),
      'u':("u","[6.5,19,22]","[5,3,10]"),
    }
    for k,(m,pos,tgt) in views.items():
        pg.evaluate("__api.eve(%s)" % ('true' if m=='eve' else 'false'))
        if m=='eve': pg.evaluate("__api.dims(false)"); pg.evaluate("document.body.classList.add('nolbl')")
        else: pg.evaluate("__api.dims(true)"); pg.evaluate("document.body.classList.remove('nolbl')")
        pg.evaluate(f"__api.setMode('{'ext' if m=='eve' else m}')"); pg.wait_for_timeout(1100)
        if m=='eve': pg.evaluate("__api.dims(false)")
        pg.evaluate(f"__api.set({pos},{tgt})"); pg.wait_for_timeout(500)
        pg.screenshot(path=f'cap/v_{k}.png')
    b.close()
strip=Image.new('RGB',(720*N,450))
for i in range(N):
    strip.paste(Image.open(f'cap/f{i:02d}.png').convert('RGB').resize((720,450),Image.LANCZOS),(720*i,0))
strip.save('cap/strip.jpg',quality=68,optimize=True)
for k in ['corner','east','yard','top','eve','g','u']:
    Image.open(f'cap/v_{k}.png').convert('RGB').resize((1024,640),Image.LANCZOS).save(f'cap/v_{k}.jpg',quality=74,optimize=True)
