import sys, base64
N=24
src = open('src.html', encoding='utf-8').read()
three = open('package/build/three.min.js', encoding='utf-8').read()
orbit = open('package/examples/js/controls/OrbitControls.js', encoding='utf-8').read()
def uri(p): return 'data:image/jpeg;base64,' + base64.b64encode(open(p,'rb').read()).decode()
have = len(sys.argv) > 1 and sys.argv[1] == 'full'
blank='data:image/gif;base64,R0lGODlhAQABAAAAACw='
inputs=''.join(f'<input type="radio" name="v" id="v_a{i}">' for i in range(N))
step=3  # every 3rd frame as a button -> 8 buttons
labels=''.join(f'<label for="v_a{i}" class="t_a{i}">{int(i*360/N)}°</label>' for i in range(0,N,step))
css=''.join(f'  #v_a{i}:checked ~ .stage .rot {{ display:block; -webkit-animation:none; animation:none; background-position: {i/(N-1)*100:.4f}% 0; }}\n  #v_a{i}:checked ~ .angles .t_a{i} {{ background:#1d2833; color:#fff; }}\n' for i in range(N))
out = (src.replace('/*__THREE__*/', three).replace('/*__ORBIT__*/', orbit)
  .replace('__ANGLE_INPUTS__', inputs).replace('__ANGLE_LABELS__', labels).replace('__ANGLE_CSS__', css)
  .replace('__STRIP__', uri('cap/strip.jpg') if have else blank))
out=out.replace('__REF__', uri('cap/ref.jpg') if have else blank)
for k in ['corner','east','yard','top','eve','g','u']:
    out=out.replace(f'__V_{k}__', uri(f'cap/v_{k}.jpg') if have else blank)
open(sys.argv[2] if len(sys.argv) > 2 else 'out.html', 'w', encoding='utf-8').write(out)
print(len(out))
