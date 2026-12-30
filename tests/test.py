"""Browsertest af Graf- og talværksted. Kræver Python-pakken playwright og Chrome. Kør: python3 tests/test.py"""
from playwright.sync_api import sync_playwright
import itertools,json,pathlib,tempfile
APP=(pathlib.Path(__file__).parent.parent/'index.html').as_uri(); O=tempfile.mkdtemp()+'/'
# Tekst uden for kanten eller oven i anden tekst
KANT="""fo=>{let g=tegn(fo),d=document.createElement('div');d.style.width=g.w+'px';d.innerHTML=g.t.replace('max-width:448px','');document.body.append(d);let o=d.getBoundingClientRect(),T=[...d.querySelectorAll('text')].map(t=>{let b=t.getBoundingClientRect();return{t:t.textContent,x:b.x-o.x,y:b.y-o.y,w:b.width,h:b.height}}),nan=/NaN|undefined|Infinity/.test(g.t);d.remove();
let ud=T.filter(b=>b.x<34||b.x+b.w>g.w-34||b.y<0||b.y+b.h>o.height).map(b=>'kant: '+b.t);if(nan)ud.push('NaN');T.forEach((a,i)=>T.slice(i+1).forEach(b=>{let x=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),y=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);if(x>1.5&&y>5.5)ud.push('overlap: '+a.t+' / '+b.t)}));return ud}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':1300,'height':1000}); g=c.new_page(); g.set_default_timeout(6000); err=[]
    g.on('pageerror',lambda e:err.append(str(e))); g.on('console',lambda m:m.type=='error' and err.append(m.text)); g.goto(APP)
    E=g.evaluate; assert g.is_disabled('#export')
    def ind(t):
        g.click('#ind'); g.fill('#indtekst',t); i=g.inner_text('#indinfo'); assert g.is_enabled('#indok'),i; g.click('#indok'); return i
    # tidspunkter
    X=lambda t:E("t=>{let o=tid(t);return o&&[+o.x.toFixed(3),o.l.join(' ')]}",t)
    for t,x,l in [('2016',2016,'2016'),('2016K3',2016.5,'3. kvt. 2016'),('2016Q1',2016,'1. kvt. 2016'),('2. kvartal 2020',2020.25,'2. kvt. 2020'),('2020M07',2020.5,'juli 2020'),('jan 2020',2020,'jan. 2020'),('December 2020',2020.917,'dec. 2020'),('2020-04',2020.25,'april 2020'),('31-12-2020',2020.997,'31. dec. 2020'),('1. maj 2021',2021.329,'1. maj 2021')]: assert X(t)==[x,l],(t,X(t))
    assert all(X(t) is None for t in ('Næstved','31-02-2020','2020M13','12','i alt'))
    # tal gættes ikke
    N=lambda t,d=',':E("([t,d])=>{let k=læsTal(t,d);return k===undefined?'fejl':k}",[t,d])
    for t,k in [('1.204',1204),('1.204,5',1204.5),('14 200',14200),('-3,2',-3.2),('−3',-3),('12 %',12),('kr. 1.200',1200),('..',None),('-',None),('',None),('1.5','fejl'),('1.20','fejl'),('ti','fejl')]: assert N(t)==k,(t,N(t))
    assert N('1,204.5','.')==1204.5
    for k in (1204,1204.5,-0.125,14200,3.125,-1234567.25): assert N(E('feltTal',k))==k,(k,E('feltTal',k))
    # indsæt: årstal i kolonne, i række, Statistikbankens form, CSV, engelske decimaler og fejl
    D="data().S.map(o=>[o.n,...o.k])"
    ind('År\tA\tB\n2017\t2\t\n2016\t1.000\t3'); assert E(D)==[['A',1000,2],['B',3,None]]
    ind('\t2016\t2017\nA\t1\t2\nB\t3\t4'); assert E(D)==[['A',1,2],['B',3,4]]
    ind('Titel\n\nvillaer\t\t2020K1\t2020K2\n\tNæstved\t10\t11\n\tFaxe\t12\t..\n\nKilde: x'.replace('villaer\t\t','\t\t').replace('\tNæstved','Villaer\tNæstved')); assert E(D)==[['Næstved',10,11],['Faxe',12,None]],E(D)
    ind('År;A;"B; C"\n2020;1,5;2\n2021;1,7;3'); assert E(D)==[['A',1.5,1.7],['B; C',2,3]]
    assert 'Punktum er læst som decimaltegn' in ind('År,A,B\n2020,1.5,2\n2021,1.7,3'); assert E(D)==[['A',1.5,1.7],['B',2,3]]
    ind('Kommune\tPris\nNæstved\t5\nFaxe\t4'); assert E('data().erTid') is False
    # datasæt uden tid: hver kolonne har sin egen enhed, og forskellige enheder deler aldrig akse
    BYER='Postnummer & by\tGns. m²-pris (Q3 2026)\tÆndring (12 mdr.)\tHandler (Q3)\tGns. liggetid\n4654 Faxe Ladeplads\t16.144 kr.\t+7,3 %\t17\t168 dage\n4690 Haslev\t15.841 kr.\t+11,4 %\t72\t104 dage\n4683 Rønnede\t12.721 kr.\t+15,4 %\t14\t93 dage\n4653 Karise\t12.282 kr.\t+11,5 %\t25\t179 dage\n4640 Faxe\t10.649 kr.\t+3,4 %\t24\t135 dage'
    ind(BYER); assert E('s.serier.map(q=>[q.n,q.e,q.p,...q.k])')==[['Gns. m²-pris (Q3 2026)','kr.',False,16144,15841,12721,12282,10649],['Ændring (12 mdr.)','%',True,7.3,11.4,15.4,11.5,3.4],['Handler (Q3)','',False,17,72,14,25,24],['Gns. liggetid','dage',False,168,104,93,179,135]] and E('s.hj')=='Postnummer & by'
    assert E('s.graf')=='soejler' and E('grafdata(data()).S.length')==1; g.select_option('#ikol','2'); assert E('data().P[0].t')=='4690 Haslev' and '>72<' in E('tegn().t')
    g.select_option('[data-s=isort]','lav'); g.select_option('[data-s=antal]','5'); assert E('data().P[0].t')=='4683 Rønnede'
    g.click('#ffrem summary'); g.click('#frem label:nth-child(2)'); assert E('tegn().t').count('fill="#f58b1b"')==2 # stregen og Haslev
    g.click('aside [data-v=tabel]'); T=E("tegn('bred').t"); assert all(x in T for x in ('16.144 kr.','+7,3 %','168 dage','Postnummer &amp; by')); g.select_option('[data-s=isort]','hoej'); g.select_option('#iskol','3'); assert E('data().P[0].t')=='4653 Karise'
    # en anden enhed i samme kolonne er en fejl, både i arket og ved indsættelse
    g.fill('#ark input[data-r="0"][data-k="3"]','5 uger'); assert E('s.serier[3].k[0]') is None; g.fill('#ark input[data-r="0"][data-k="3"]','170 dage'); assert E('s.serier[3].k[0]')==170
    g.click('#ind'); g.fill('#indtekst','By\tPris\nA\t1,2 mio. kr.\nB\t900.000 kr.'); assert g.is_disabled('#indok') and 'blander' in g.inner_text('#indinfo'); g.click('#indluk')
    # tilbage til tid giver en kurve igen, og én fælles enhed hører til hele grafikken
    g.click('aside [data-v=soejler]'); ind('År\tA\tB\n2020\t1 kr.\t2 kr.\n2021\t3 kr.\t4 kr.'); assert E('s.graf')=='kurve' and E('s.enhed')=='kr.' and E('s.serier[0].e')==''
    g.fill('[data-s=enhed]','')
    g.click('#ind'); g.fill('#indtekst','År\tA\n2020\t1x2\n2020\t3'); t=g.inner_text('#indinfo'); assert g.is_disabled('#indok') and '1x2' in t and 'mere end én gang' in t; g.click('#indluk')
    # omregning
    ind('År\tA\tB\n2020\t200\t0\n2021\t250\t5\n2022\t300\t6'); g.select_option('[data-s=som]','indeks'); assert E(D)==[['A',100,125,150]] and 'B' in g.inner_text('#status')
    g.select_option('#basis','2021'); assert E(D)[0][1:]==[80,100,120]; g.select_option('[data-s=som]','forrige'); assert [round(k,6) for k in E(D)[0][1:]]==[25,20]; g.select_option('[data-s=som]','tal')
    # skåret akse skal fremgå, og søjler begynder altid ved 0
    ind('År\tA\n2020\t1000\n2021\t1010'); g.select_option('[data-s=akse]','tilpas'); assert 'Aksen begynder ikke ved 0' in E('tegn().t'); g.click('aside [data-v=soejler]'); assert 'Aksen begynder ikke' not in E('tegn().t')
    h=E("[...document.querySelectorAll('#paper g rect')].map(r=>+r.getAttribute('height'))"); assert abs(h[0]/h[1]-1000/1010)<.003,h
    # stabler: højderne svarer til tallene, og andele giver 100
    ind('År\tA\tB\tC\n2020\t10\t20\t30\n2021\t30\t30\t..'); g.select_option('[data-s=soejle]','stabel'); T=E('tegn().t'); assert '>60<' in T and '>?<' in T
    h=E("[...document.querySelectorAll('#paper g rect')].map(r=>+r.getAttribute('height'))"); assert abs((h[1]+1)/(h[0]+1)-2)<.02,h
    g.select_option('[data-s=soejle]','procent'); T=E('tegn().t'); assert all(x in T for x in ('>17 %<','>33 %<','>50 %<')) and '? betyder' in T
    # intet falder uden for eller oven i hinanden
    DATA={'byer':BYER,'lange':BYER.replace('4690 Haslev','4690 Haslev og omegn med et meget langt navn').replace('+3,4 %','').replace('24\t','-3\t'),'få':'År\tNæstved\tFaxe\tSorø\n2019\t14200\t9100\t11800\n2021\t15100\t9900\t12100\n2025\t19300\t10400\t13900',
     'mange':'\t'+'\t'.join(f'{y}K{q}' for y in range(2010,2026) for q in (1,2,3,4))+'\n'+'\n'.join(f'Kommune nummer {i}\t'+'\t'.join(str(9000+i*700+(j*37*(i+3))%900) for j in range(64)) for i in range(9)),
     'negativ':'År\tFødselsoverskud og andet med langt navn\tTilflyttere\n2021\t-120\t340\n2022\t-85\t-20\n2023\t..\t150\n2024\t-10\t210',
     'måneder':'Md\tA\tB\n'+'\n'.join(f'2025M{m:02}\t{m*1.5:.1f}\t{20-m}'.replace('.',',') for m in range(1,13)),
     'tekst':'Kommune\tI år\tSidste år\nNæstved Kommune\t512\t480\nFaxe\t210\t\nVordingborg Kommune\t333\t301','én':'År\tLedige\n2021\t1204\n2022\t980\n2023\t1010\n2024\t1100\n2025\t1050','ét punkt':'Parti\tMandater\nA\t9\nB\t3'}
    fejl=[];antal=0
    for navn,t in DATA.items():
        ind(t); E("s.mark=[{fra:'2022',til:'',tekst:'Renten stiger kraftigt'},{fra:'2023',til:'2024',tekst:'Ny lov træder i kraft'}];s.serier.forEach((q,i)=>q.g=i%2?'Rød':'Blå')")
        valg=[dict(graf='kurve',akse=a,under=u) for a in ('nul','tilpas') for u in (False,True)]+[dict(graf='kurve',som=x,under=False) for x in ('indeks','siden','forrige')]+[dict(graf='soejler',soejle=v,retning=r,vtal=vt) for v in ('gruppe','hver','stabel','procent','stabelgruppe') for r in ('staa','ligge') for vt in (True,False)]+[dict(graf='tabel',ret=r,kol=k,aendring=a,sort=so) for r in ('serier','tid') for k in ('2','4','alle') for a,so in (('procent','aendring'),('ingen','navn'))]
        for v in valg:
            if navn=='mange' and v.get('retning')=='ligge' and v['soejle']!='procent': continue
            E("v=>Object.assign(s,{som:'tal',under:false,ikol:'alle'},v)",v)
            for ik,fo in itertools.product(('alle','1') if navn in ('byer','lange') else ('alle',),('smal','bred')):
                E("v=>s.ikol=v",ik)
                antal+=1; f=E(KANT,fo)
                if f: fejl.append((navn,v,fo,f[:3]))
    for f in fejl[:25]: print(f)
    assert not fejl,len(fejl); print(antal,'grafikker uden overlap')
    # faner: fælles tal rettes ét sted, kopi er uafhængig, skjult og tom fane kommer ikke med ud
    g.click('#eks'); assert E("udgiv().map(t=>t.name)")==['Priser','Antal salg','Tabel','Byer']; g.fill('#ark input[data-r="9"][data-k="0"]','20.000'); g.click('.fane:nth-child(3)>button'); assert '20.000' in E('tegn().t') and 'Priser' in g.inner_text('#delt')
    g.click('.mere3'); g.click('#menu >> text=Skjul for læseren'); assert E("udgiv().length")==3; g.click('.mere3'); g.click('#menu >> text=Vis for læseren')
    g.click('#nyfane'); g.click('text=Uafhængig kopi'); g.fill('#ark input[data-r="9"][data-k="0"]','1'); assert E("med(pr.tabs[0],()=>s.serier[0].k[9])")==20000
    g.click('.mere3'); g.click('#menu >> text=Slet fanen'); g.click('#nyfane'); g.click('text=Ny grafik med egne tal'); assert E("udgiv().length")==4 and E("pr.tabs.length")==5
    g.click('#undo'); assert E("pr.tabs.length")==4; g.wait_for_timeout(500); g.dblclick('.fane:nth-child(1)>button'); g.fill('#fanenavn','<b>Pris</b>'); g.keyboard.press('Enter'); assert E("pr.tabs[0].name")=='<b>Pris</b>' and g.locator('#faner b').count()==0
    # et almindeligt klik på Slet osv. må ikke efterlade ubrugte talsæt
    assert E("Object.keys(pr.sæt).length")==3
    # genindlæsning og projektfil giver samme grafik
    g.wait_for_timeout(600); U="JSON.stringify(udgiv().map(t=>med(t,()=>tegn().t)))"; f=E(U); g.reload(); assert E(U)==f
    with g.expect_download() as d: g.click('[data-gem=json]')
    d.value.save_as(O+'p.json'); g.click('#reset'); assert E('udgiv().length')==0; g.set_input_files('#file',O+'p.json'); g.wait_for_timeout(200); assert E(U)==f
    (pathlib.Path(O)/'x.json').write_text('{"format":"datadrys-projekt","data":{"v":1,"tabs":[],"sæt":{}}}'); g.set_input_files('#file',O+'x.json'); g.wait_for_timeout(200); assert 'kan ikke læses' in g.inner_text('#msg') and E(U)==f
    # projekter fra 1.0 har ikke felterne til datasæt og skal se ud som før
    assert E("(()=>{let før=JSON.stringify(pr.tabs.slice(0,3).map(t=>med(t,()=>tegn().t))),d=structuredClone(pr);d.tabs=d.tabs.slice(0,3);for(let x of d.tabs)for(let k of ['ikol','isort','iskol','antal'])delete x.c[k];for(let q of Object.values(d.sæt)){delete q.hj;delete q.frem;q.serier.forEach(o=>{delete o.e;delete o.p})}let g=pr,n=nu;brug(tjek(d));let efter=JSON.stringify(pr.tabs.map(t=>med(t,()=>tegn().t)));pr=g;nu=n;return før===efter})()")
    # filer
    for e in ('svg','png','html'):
        with g.expect_download() as d: g.click(f'[data-gem={e}]')
        d.value.save_as(O+'f.'+e); assert (pathlib.Path(O)/('f.'+e)).stat().st_size>3000
    g.click('[data-gem=pdf]')
    with g.expect_download() as d: g.click('text=Alle faner som hver sin side')
    d.value.save_as(O+'f.pdf'); q=(pathlib.Path(O)/'f.pdf').read_bytes(); assert q.startswith(b'%PDF') and b'/Count 4' in q
    # embed-koden: ingen scripts, faner virker, og intet bliver skåret af i nogen bredde eller overskriftsform
    g.click('#export'); kode=g.input_value('#code'); assert '<script' not in kode and 'sandbox=""' in kode; g.click('#close')
    h=c.new_page()
    for mode,br in itertools.product(('faelles','egen','begge'),('bred','smal')):
        E("([m,b])=>{s.mode=m;s.bredde=b;s.title='Overskrift på fanen';s.legend='Lidt mere om tallene'}",[mode,br]); side=pathlib.Path(O)/f'{mode}{br}.html'; side.write_text('<!doctype html><meta charset="utf-8"><body style="margin:0">'+E('iframe()'),encoding='utf8'); side=side.as_uri()
        for w in (320,375,599,600,760,1000):
            h.set_viewport_size({'width':w,'height':900}); h.goto(side); fr=h.frames[1]; n=fr.locator('label').count(); assert n==4
            for i in range(n):
                fr.locator('label').nth(i).click(); m=fr.evaluate("[document.documentElement.scrollHeight,innerHeight,document.documentElement.scrollWidth,innerWidth,[...document.querySelectorAll('section')].filter(x=>getComputedStyle(x).display!=='none').length]"); assert m[0]<=m[1]+1 and m[2]<=m[3] and m[4]==1,(mode,br,w,i,m)
    assert not err,err; print('Alt bestået')
