import base64,json
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F="node_modules/@fontsource/";fs=""
for n,p,u in[("Caveat",F+"caveat/files/caveat-latin-700-normal.woff2","U+0000-00FF,U+0131"),("Caveat",F+"caveat/files/caveat-latin-ext-700-normal.woff2","U+0100-0130,U+0132-02AF"),("Anton",F+"anton/files/anton-latin-400-normal.woff2","U+0000-00FF,U+0131"),("Anton",F+"anton/files/anton-latin-ext-400-normal.woff2","U+0100-0130,U+0132-02AF"),("Montserrat","/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf",None)]:
    fs+=f"@font-face{{font-family:{n};font-weight:{'100 900' if u is None else '700' if n=='Caveat' else 400};src:url(data:font/x;base64,{b(p)});{'unicode-range:'+u if u else ''}}}"
open('p.html','w').write(f"<!doctype html><meta charset=utf-8><style>{fs}body{{margin:0}}canvas{{display:block}}</style><canvas id=c width=1080 height=1920></canvas><script>{open('art.js').read()}\n{open('scenes.js').read()}\ninit({open('lines.json').read()});</script>")
