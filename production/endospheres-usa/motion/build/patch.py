import re,json,sys
src=open('/home/user/sistema-app/production/endospheres-usa/motion/agent-review2.html',encoding='utf8').read()
words=json.load(open('/tmp/claude-0/s/348687101602/scratchpad/v3/words3.json'))
words=[w for w in words if not (9.3<w['s']<9.72 and w['w'] in ('В','США'))]
DURV=float(sys.argv[1])  # voice duration
OFF=3.2
DUR=round(DURV+OFF+4.1,1)
def rep(old,new,cnt=1):
    global src
    assert src.count(old)>=1,('missing',old[:70])
    src=src.replace(old,new) if cnt==0 else src.replace(old,new,cnt)

# --- header consts
rep("const W=1080,H=1920,DUR=147.2,OFF=3.2","const W=1080,H=1920,DUR=%s,OFF=3.2"%DUR)
# --- words
m=re.search(r"const WORDS0=\[.*?\];",src,re.S)
src=src[:m.start()]+"const WORDS0="+json.dumps(words,ensure_ascii=False)+";"+src[m.end():]
rep("<title>Кейс: AI-агент для медспа — обзор по реальным скринам</title>","<title>Кейс: AI текстовый агент для медспа (California)</title>")
# --- images
rep("bg:'../assets/gen/bg-dark.jpg'","bg:'../assets/gen/bg-lobby.jpg'") if "bg:'../assets/gen/bg-dark.jpg'" in src else None
open('/tmp/claude-0/s/348687101602/scratchpad/v3/stage.html','w',encoding='utf8').write(src)
print('ok',DUR)

# ---------- v3 modifications ----------
src=open('/tmp/claude-0/s/348687101602/scratchpad/v3/stage.html',encoding='utf8').read()
rep("o1:'../assets/gen/olga-pose1-confident.jpg'","o1:'../assets/gen/pose-explain.jpg'")
rep("o2:'../assets/gen/olga-pose2-phone.jpg'","o2:'../assets/gen/pose-laptop.jpg',o4:'../assets/gen/pose-think.jpg',o5:'../assets/gen/pose-point.jpg'")
rep("o3:'../assets/gen/olga-pose3-invite.jpg'","o3:'../assets/gen/pose-welcome.jpg'")
rep("bg:'../assets/gen/bg-lobby.jpg'","bg:'../assets/gen/bg-lobby.jpg',hm:'../assets/gen/hands-master.jpg',ab:'../assets/gen/admin-busy.jpg',ca:'../assets/gen/client-angry.jpg'")
# new K
m=re.search(r"const K=\{.*?\};",src,re.S)
newK="const K={cover:0,hook:OFF,stats:A('шестьдесят два')-.3,pains:A('знакомо'),fear:A('а хочется'),intro:A('вот кейс'),c2:A('вот переписка'),c1:A('депозит и'),c3:A('правила клиники'),c4:A('на вопрос'),c5:A('график работы'),c6:A('запись агент'),vag:A('вот куда'),safe:A('а вопросы'),inside:A('а это часть'),num:A('администратор в'),cta:A('хотите проверить'),end:%s};"%(round(DURV+OFF+0.3,2))
src=src[:m.start()]+newK+src[m.end():]
# grain vignette lighter
rep("v.addColorStop(1,'rgba(0,0,0,.55)')","v.addColorStop(1,'rgba(0,0,0,.28)')")
rep("ctx.globalAlpha=.55;ctx.globalCompositeOperation='overlay';","ctx.globalAlpha=.3;ctx.globalCompositeOperation='overlay';")

OV=r"""
/* ===================== v3 overrides ===================== */
const EM='"Noto Color Emoji","Apple Color Emoji",sans-serif';
window.__reg=[];
function reg(type,x,y,w,h){window.__reg.push({type,x,y,w,h})}
function emo(e,x,y,size){ctx.save();ctx.font=`${size}px ${EM}`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#000';ctx.fillText(e,x,y);ctx.restore()}
function sticker(e,x,y,size,t,a,b,rot=0){if(t<a||t>b+.3)return;const k=eb(pr(t,a,a+.4))*(1-pr(t,b,b+.3));if(k<=0)return;
  ctx.save();ctx.translate(x,y+Math.sin((t-a)*3)*8);ctx.rotate(rot+Math.sin((t-a)*2.2)*.06);ctx.scale(k,k);ctx.globalAlpha=cl(k);
  ctx.shadowColor='rgba(0,0,0,.35)';ctx.shadowBlur=26;ctx.shadowOffsetY=12;ctx.font=`${size}px ${EM}`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#000';ctx.fillText(e,0,0);ctx.restore();
  if(k>.95)reg('stk',x-size*.55,y-size*.55,size*1.1,size*1.1)}
plaque=function(txt,x,y,t,a,b,col,size=40,al='left',icon){
  if(t<a||t>b+.35)return;
  const pin=eb(pr(t,a,a+.35)),pout=1-pr(t,b,b+.3);const k=Math.min(pin,pout);if(k<=0)return;
  const tw=TW(txt,size,800)+(icon?size*1.35:0);const pw=tw+56,ph=size*1.9;
  let px=x;if(al==='center')px=x-pw/2;if(al==='right')px=x-pw;
  ctx.save();ctx.translate(px+pw/2,y+ph/2);ctx.scale(k,k);ctx.globalAlpha=cl(k);
  ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=28;ctx.shadowOffsetY=10;
  rr(-pw/2,-ph/2,pw,ph,ph/2);ctx.fillStyle=col;ctx.fill();ctx.shadowColor='transparent';
  const dark=(col===C.amber||col===C.mint||col==='#fff');ctx.fillStyle=dark?'#1b0a26':'#fff';
  let tx=-pw/2+28;if(icon){emo(icon,tx+size*.5,size*.04,size*.95);tx+=size*1.35}
  T(txt,tx,size*.36,size,ctx.fillStyle,800);ctx.restore();
  if(k>.95)reg('plq',px,y,pw,ph);
};
const _win=win;win=function(img,x,y,w,h,src,t,a,b,o){const r=_win(img,x,y,w,h,src,t,a,b,o);if(r&&t>a+.6&&t<b-.1)reg('win',x,y,w,h);return r};
bg=function(t,mood){
  ctx.fillStyle='#f4ece4';ctx.fillRect(0,0,W,H);
  const im=IMG.bg;if(im){const z=1.05+.025*Math.sin(t*.15);ctx.save();ctx.translate(W/2+Math.sin(t*.2)*12,H/2);ctx.scale(z,z);ctx.drawImage(im,-W/2,-H/2,W,H);ctx.restore()}
  ctx.fillStyle='rgba(28,10,38,.26)';ctx.fillRect(0,0,W,H);
};
photo=function(k,t,shade){const im=IMG[k];if(!im)return;const z=1.07-.05*Math.min(1,t/5);ctx.save();ctx.translate(W/2,H/2);ctx.scale(z,z);ctx.drawImage(im,-W/2,-H/2,W,H);ctx.restore();
  const g=ctx.createLinearGradient(0,H*.5,0,H);g.addColorStop(0,'rgba(16,6,24,0)');g.addColorStop(1,'rgba(16,6,24,'+(shade||.55)+')');ctx.fillStyle=g;ctx.fillRect(0,H*.5,W,H*.5);};
let CURN=0;
chrome=function(t){
  ctx.save();ctx.globalAlpha=.95;
  const lab=CURN?('КЕЙС · СКРИН '+CURN+'/9'):'КЕЙС';const w=TW(lab,28,900,1)+56;
  rr(65,284,w,54,27);ctx.fillStyle='rgba(255,61,154,.95)';ctx.fill();T(lab,93,322,28,'#fff',900,'left',1);
  ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=10;ctx.shadowColor='transparent';{const pl='AI MANAGER';const pw=TW(pl,34,900,2)+96;const pu=1+.03*Math.sin(t*5);ctx.save();ctx.translate(960-pw/2,311);ctx.scale(pu,pu);rr(-pw/2,-30,pw,60,30);ctx.fillStyle='#5CF2B0';ctx.shadowColor='rgba(92,242,176,.8)';ctx.shadowBlur=22;ctx.fill();ctx.shadowColor='transparent';T(pl,18,12,34,'#10061a',900,'center',2);emo('🤖',-pw/2+34,2,38);ctx.restore();}
  ctx.fillStyle='rgba(255,255,255,.28)';rr(65,352,895,6,3);ctx.fill();ctx.fillStyle=C.mint;rr(65,352,895*cl(t/DUR),6,3);ctx.fill();
  ctx.restore();
};
function chat(key,a,b,zt,y0,y1,t,hls,pls,n){
  CURN=n;
  const steps=[{t:zt,src:[0,y0,570,SH]},{t:(zt+b)/2,src:[0,y1,570,SH]}];
  const w=box(key,t,a,b,chatCfg(zt,steps));if(!w)return;
  const zk=pr(t,zt+.6,zt+.9);
  hls.forEach(h=>{if(zk>0)hl(w,h[0],h[1],h[2],h[3],t,h[4],b,h[5])});
  pls.forEach(p=>plaque(p[0],65,p[1],t,Math.max(p[2],zt+.8),b,p[3],p[4]||34,'left',p[5]));
}
function fit(txt,maxW,wt=900,ls=-2){let s=200;while(s>20&&TW(txt,s,wt,ls)>maxW)s-=2;return s}
function Scover(t){
  ctx.save();ctx.globalAlpha=cl(pr(t,0,.3));
  const im=IMG.bg;if(im){const z=1.04+.012*t;ctx.save();ctx.translate(W/2,H/2);ctx.scale(z,z);ctx.drawImage(im,-W/2,-H/2,W,H);ctx.restore()}
  const g=ctx.createRadialGradient(540,780,80,540,780,960);g.addColorStop(0,'rgba(24,8,34,.58)');g.addColorStop(1,'rgba(24,8,34,.2)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.restore();
  const k1=pop(t,.05,.5);ctx.save();ctx.globalAlpha=cl(k1);ctx.translate(0,(1-k1)*30);
  const s0=fit('КЕЙС',880,900,-4);glow('КЕЙС',540,490,Math.min(s0,190),C.white,'center');
  T('USA · CALIFORNIA',540,578,64,C.amber,900,'center',5);ctx.restore();
  const L=[['КАК КЛИНИКА','#fff',770],['ПЕРЕСТАЛА ТЕРЯТЬ','#fff',905],['КЛИЕНТОВ',C.mint,1040]];
  L.forEach((l,i)=>{const k=pop(t,.35+i*.15,.5);if(k<=0)return;ctx.save();ctx.globalAlpha=cl(k);ctx.translate(0,(1-k)*40);const s=fit(l[0],860,900,-3);
    T(l[0],540,l[2]+5,s,'rgba(0,0,0,.5)',900,'center',-3);T(l[0],540,l[2],s,l[1],900,'center',-3);ctx.restore()});
  const kb=pop(t,1.1,.5);ctx.save();ctx.globalAlpha=cl(kb);
  const t1='АВТОМАТИЗАЦИЯ БИЗНЕСА НА РЕАЛЬНОМ КЕЙСЕ';const sz=fit(t1,780,800,1);const pw=TW(t1,Math.min(sz,36),800,1)+70;
  rr(540-pw/2,1110,pw,70,35);ctx.fillStyle='rgba(255,61,154,.95)';ctx.fill();T(t1,540,1156,Math.min(sz,36),'#fff',800,'center',1);ctx.restore();
  const k5=pop(t,1.6);ctx.save();ctx.globalAlpha=cl(k5)*.9;ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=12;T('ТЕКСТОВЫЙ AI-АГЕНТ  ·  Fabrika Business',540,1232,24,'#fff',700,'center',3);ctx.restore();
}
function S1(t){
  const a=K.hook,m=A('мастер'),ad=A('администратор занят'),pv=A('пока вы'),cu=A('клиент уже');
  if(t<m){
    big(['ТЕЛЕФОН ЗВОНИТ,'],75,470,98,[C.white],t,a+.05);
    big(['А РУКИ ЗАНЯТЫ'],75,570,88,[C.amber],t,A('руки')-.1);
    phone(540,880,.66,t,1);
  } else if(t<ad){
    photo('hm',t-m,.35);const k=eb(pr(t,m,m+.3));ctx.save();ctx.globalAlpha=cl(k);phone(165,600,.34,t,1);ctx.restore();
    plaque('Мастер занят с клиентом',540,400,t,m+.1,ad-.05,C.pink,34,'center','💆');
  } else if(t<cu){
    photo('ab',t-ad,.45);
    plaque('Администратор занят у стойки',540,1040,t,ad+.1,cu-.05,C.amber,34,'center','🧑‍💼');
    if(t>=pv)plaque('Звонок остался без ответа',540,970,t,pv,cu-.05,C.red,32,'center','📵');
  } else {
    photo('ca',t-cu,.5);
    plaque('Не дозвонился',540,975,t,cu,K.stats-.05,C.red,34,'center','😡');
    plaque('Ушёл к конкуренту',540,1050,t,cu+.5,K.stats-.05,'#fff',34,'center','🏃');
  }
}
function statCard2(y,big_,label,col,t,a,e){
  const k=eb(pr(t,a,a+.5));if(k<=0)return;ctx.save();ctx.translate(65,y+105);ctx.scale(1,k);ctx.translate(0,-105);ctx.globalAlpha=cl(k);
  ctx.shadowColor='rgba(0,0,0,.45)';ctx.shadowBlur=36;rr(0,0,895,210,30);ctx.fillStyle='rgba(18,7,28,.86)';ctx.fill();ctx.shadowColor='transparent';ctx.lineWidth=4;ctx.strokeStyle=col;rr(0,0,895,210,30);ctx.stroke();
  const bw=TW(big_,120,900,-3);T(big_,40,130,120,col,900,'left',-3);
  TL(label,40+bw+30,92,34,'#fff',700,'left',895-80-bw-30-96,42);emo(e,895-72,105,78);ctx.restore();
}
function S2(t){
  const v1=Math.round(62*eo(pr(t,A('шестьдесят два'),A('шестьдесят два')+.9)));
  const v2=Math.round(85*eo(pr(t,A('восемьдесят пять'),A('восемьдесят пять')+.9)));
  const v3=Math.round(465*eo(pr(t,A('четыреста шестьдесят'),A('четыреста шестьдесят')+1.4)));
  statCard2(425,v1+'%','клиентов, которые не дозвонились, уходят к конкурентам',C.red,t,A('шестьдесят два')+.9,'📵');
  statCard2(655,v2+'%','из них не перезванивают',C.amber,t,A('восемьдесят пять')-.1,'🔕');
  statCard2(885,'$'+v3,'упущенной выручки на одну пропущенную заявку',C.pink,t,A('одна пропущенная')-.1,'💵');
}
function S3(t){
  const a=K.pains;
  if(t<a+1.1){const k=eb(pr(t,a,a+.3));ctx.save();ctx.translate(540,620);ctx.scale(k,k);ctx.rotate(-.05);T('ЗНАКОМО?',0,60,170,'rgba(0,0,0,.4)',900,'center',-4);T('ЗНАКОМО?',0,52,170,C.amber,900,'center',-4);ctx.restore();sticker('😩',880,470,150,t,a+.2,a+1.1)}
  const ch=[['ig','Директ',A('директе'),'Сколько стоит?'],['wa','WhatsApp',A('whatsapp'),'Есть окно в пятницу?'],['fb','Facebook',A('facebook'),'Можно записаться на завтра?'],['tg','Telegram',A('telegram'),'Можно детям?']];
  ch.forEach((c,i)=>{const y=400+i*165;const k=eb(pr(t,c[2]-.3,c[2]+.2));if(k<=0)return;
    ctx.save();ctx.globalAlpha=cl(k);ctx.translate((1-k)*-300,0);
    drawIcon(c[0],140,y+60,100,1);
    const bh=bubble(c[3],220,y+8,560,'#fff','#1b0a26',t,c[2],34);
    const n=Math.floor(cl((t-c[2])*2.2,0,9))+1;ctx.beginPath();ctx.arc(820,y+26,30,0,7);ctx.fillStyle=C.red;ctx.fill();T(String(n),820,y+38,34,'#fff',900,'center');
    T(c[1],220,y+bh+38,28,'#fff',700,'left');ctx.restore()});
  plaque('Сообщения копятся',540,1040,t,A('telegram'),K.fear-.1,C.red,36,'center','📩');
}
function S4(t){
  const a=K.fear;photo('o2',t-a,.6);backing(700,1130);
  big(['А ХОЧЕТСЯ,'],75,820,84,[C.white],t,a+.1);
  big(['ЧТОБЫ КЛИЕНТЫ'],75,915,84,[C.amber],t,a+.5);
  big(['ЗАПИСЫВАЛИСЬ САМИ'],75,1010,76,[C.mint],t,a+1.3);
}
function S5(t){
  const a=K.intro;
  const w=box('site',t,a,K.c2-.1,{zt:a+3.6,steps:[{t:a+3.6,src:[330,140,840,469]}],full:{x:65,y:400,w:895,h:411},zoom:{x:164,y:385,w:752,h:420},rot:-.04});
  if(w){plaque('Клиника эстетической медицины, California',65,832,t,A('клиника'),K.c2-.1,C.pink,30,'left','🏥');plaque('Процедуры Endosphères Therapy',65,900,t,A('эстетической'),K.c2-.1,C.amber,30,'left','🩺')}
  const kr=pop(t,A('мы внедрили'),.5);
  if(kr>0&&t<K.c2){ctx.save();ctx.globalAlpha=cl(kr);rr(65,985,895,130,30);ctx.fillStyle='rgba(18,7,28,.86)';ctx.fill();ctx.restore();
    ctx.save();ctx.globalAlpha=cl(kr);emo('🤖',140,1050,84);ctx.restore();
    [['ig',250],['wa',350],['fb',450],['tg',550]].forEach(([n,x])=>drawIcon(n,x,1050,72,cl(kr)));
    ctx.save();ctx.globalAlpha=cl(kr);T('→',660,1072,54,C.mint,900,'center');ctx.restore();
    const kv=pop(t,A('календарь'),.5);if(kv>0){drawIcon('va',770,1050,72,cl(kv));ctx.save();ctx.globalAlpha=cl(kv);emo('📅',865,1050,64);ctx.restore()}
  }
}
function Sc2(t){const a=K.c2,b=K.c1;
  chat('c2',a,b,a+2.2,110,360,t,[[30,200,440,165,A('цены из'),C.amber]],[['Цены — из базы знаний',R1,A('цены из'),C.amber,34,'💵']],1);
  const ln=Math.max(A('мультиязычно'),a+3.0);if(t>=ln&&t<b)plaque('Мультиязычный: на языке клиента',65,R2,t,ln,b,C.pink,30,'left','🌍');
}
function Sc1(t){const a=K.c1,b=K.c3;
  chat('c1',a,b,a+2.2,200,330,t,[[30,392,440,90,A('пятьдесят долларов'),C.amber],[30,585,440,75,A('возврат при'),C.mint]],[['Депозит: строго по правилам',R1,A('строго по'),C.amber,34,'💳'],['Возврат при отмене за 24+ часа',R2,A('возврат при'),C.mint,30,'↩️']],2)}
function Sc3(t){const a=K.c3,b=K.c4;
  chat('c3',a,b,a+2.2,230,300,t,[[30,380,440,140,A('опоздание'),C.mint]],[['Правила клиники: опоздание, пакеты',R1,A('опоздание'),C.mint,32,'📋'],['По настроенным сценариям — команде',R2,A('по настроенным'),C.pink,30,'👩‍💼']],3)}
function Sc4(t){const a=K.c4,b=K.c5;
  chat('c4',a,b,a+2.2,120,230,t,[[30,150,440,150,A('только факты'),C.amber]],[['Только факты, без выдумок',R1,A('только факты'),C.amber,34,'✅'],['Ссылки на результаты и отзывы',R2,A('результаты и'),C.mint,30,'⭐']],4)}
function Sc5(t){const a=K.c5,b=K.c6;
  chat('c5',a,b,a+2.2,115,255,t,[[30,125,440,90,A('график работы')+.6,C.mint],[30,235,440,85,A('скидка семь'),C.amber],[30,330,440,170,A('просит отзыв'),C.pink]],[['График и способы оплаты',R1,A('график работы')+.6,C.mint,34,'🕘'],['Zelle −7% · Venmo −5% · отзыв Yelp/Google',R2,A('скидка семь'),C.amber,28,'💳']],5)}
function Sc6(t){const a=K.c6,b=K.vag;
  chat('c6',a,b,a+2.2,200,400,t,[[30,335,440,50,A('присылает'),C.mint],[30,488,440,175,A('если клиенту'),C.pink]],[['Свободные окна → ссылка на запись',R1,A('проверяет'),C.mint,32,'📅'],['17 лет: форма от родителей + команда',R2,A('если клиенту'),C.pink,30,'📝']],6)}
function Svag(t){const a=K.vag,b=K.safe;CURN=7;
  const w=box('vag',t,a,b,{zt:a+2.4,steps:[{t:a+2.4,src:[150,330,1000,559]}],full:{x:65,y:440,w:895,h:411},zoom:{x:65,y:385,w:895,h:500},rot:.04});
  if(w){hl(w,160,590,1330,320,t,A('услуга дата'),b,C.mint);
    plaque('Vagaro: услуга · дата · время · оплата',65,R1,t,a+3.2,b,C.mint,30,'left','📅')}
}
function Ssafe(t){const a=K.safe;CURN=8;photo('o1',t-a,.6);backing(760,1130);
  const k=pop(t,a+.2);ctx.save();ctx.globalAlpha=cl(k);
  T('Беременность?',75,860,84,'rgba(0,0,0,.4)',900,'left',-2);T('Беременность?',75,857,84,C.white,900,'left',-2);
  T('Противопоказания?',75,950,76,C.amber,900,'left',-2);ctx.restore();
  const k2=pop(t,A('по настроенному'),.5);ctx.save();ctx.globalAlpha=cl(k2);T('→ команде, по сценарию',75,1035,52,C.mint,900,'left',-1);ctx.restore();
  sticker('🤰',880,830,120,t,a+.3,K.inside-.1);sticker('🩺',880,980,110,t,A('противопоказаниях'),K.inside-.1);
}
function Sflow(t){const a=K.inside,b=K.num;CURN=9;
  big(['ВНУТРИ — СЦЕНАРИИ'],75,450,60,[C.white],t,a+.05);
  const m=A('маршрутизация'),r=A('напоминание'),o=A('просьба об');
  let w=win(IMG.f1,215,490,610,560,[0,0,540,495],t,a+.2,m-.05,{rot:-.05,sweep:1});
  if(w)plaque('Часть сценариев внутри',540,1055,t,a+.3,m-.1,C.pink,32,'center','🔀');
  w=box('f3',t,m,r-.05,{zt:m+1.1,steps:[{t:m+1.1,src:[380,30,620,330]}],full:{x:65,y:500,w:895,h:403},zoom:{x:65,y:430,w:895,h:476},rot:.04});
  if(w){hl(w,670,70,300,60,t,m+1.6,r-.1,C.amber);hl(w,670,205,200,50,t,m+1.9,r-.1,C.mint);plaque('Маршрутизация сообщений',540,980,t,m+.1,r-.1,C.amber,34,'center','🔀')}
  w=box('f2',t,r,o-.05,{zt:r+1.0,steps:[{t:r+1.0,src:[480,0,520,250]}],full:{x:65,y:500,w:895,h:183},zoom:{x:65,y:430,w:895,h:430},rot:-.03});
  if(w){hl(w,650,40,170,50,t,r+1.5,o-.1,C.amber);plaque('Напоминание через 3 часа после визита',540,960,t,r+.2,o-.1,C.mint,32,'center','🔔')}
  w=win(IMG.c5,65,500,895,471,[0,318,570,300],t,o,b-.05,{rot:.05,sweep:1});
  if(w){hl(w,30,330,440,170,t,o+.2,b-.1,C.amber);plaque('Просьба об отзыве: Yelp и Google',540,1010,t,o+.1,b-.1,C.amber,32,'center','⭐')}
}
function bigCard2(y,h,tag,val,suf,sub,col,t,a,e){const k=eb(pr(t,a,a+.5));if(k<=0)return;ctx.save();ctx.translate(65,y+h/2);ctx.scale(1,k);ctx.translate(0,-h/2);ctx.globalAlpha=cl(k);
  ctx.shadowColor='rgba(0,0,0,.45)';ctx.shadowBlur=36;rr(0,0,895,h,32);ctx.fillStyle='rgba(18,7,28,.88)';ctx.fill();ctx.shadowColor='transparent';ctx.lineWidth=5;ctx.strokeStyle=col;rr(0,0,895,h,32);ctx.stroke();
  T(tag,40,64,30,C.grey,800,'left');T(val,40,h-100,118,col,900,'left',-3);T(suf,40+TW(val,118,900,-3)+18,h-100,48,'#fff',800,'left');T(sub,40,h-34,30,C.grey,600,'left');emo(e,895-80,80,86);ctx.restore()}
function Snum(t){const a=K.num;
  big(['ЦИФРЫ'],75,450,84,[C.white],t,a);
  const ta=a,tb=A('агент около'),tl=A('это три'),tp=A('две дополнительные');
  if(t<tl-.1){
    bigCard2(500,300,'АДМИНИСТРАТОР · California','$'+fmt(Math.round(59538*eo(pr(t,ta+.5,ta+2.4)))),'/год','администратор в Калифорнии (от)',C.red,t,ta,'💰');
    bigCard2(830,300,'AI-АГЕНТ · все мессенджеры','≈ $'+Math.round(100*eo(pr(t,tb+.3,tb+1.4))),'/мес','работает 24/7',C.mint,t,tb,'🤖');
  } else if(t<tp-.1){
    const k=pop(t,tl);ctx.save();ctx.globalAlpha=cl(k);
    T('В ДЕНЬ',75,560,48,'#fff',800,'left',2);
    ctx.fillStyle='rgba(255,255,255,.18)';rr(65,600,895,90,20);ctx.fill();
    ctx.fillStyle=C.mint;rr(65,600,895*(3.33/5.5)*eo(pr(t,tl+.3,tl+1.5)),90,20);ctx.fill();T('AI-агент  $3,33',90,660,42,'#08331f',900,'left');
    ctx.fillStyle='rgba(255,200,87,.95)';rr(65,720,895*eo(pr(t,tl+.6,tl+1.8)),90,20);ctx.fill();T('Латте в Калифорнии  $5,50',90,780,42,'#2a1a00',900,'left');
    glow('ДЕШЕВЛЕ ЧАШКИ ЛАТТЕ',540,905,58,C.white,'center');ctx.restore();
    sticker('☕',540,1030,170,t,A('чашки'),tp-.1);
  } else {
    const k=pop(t,tp);ctx.save();ctx.globalAlpha=cl(k);
    T('2 записи в неделю × $150',75,560,48,'#fff',800,'left');
    T('+$'+fmt(Math.round(15600*eo(pr(t,tp+1.2,tp+3.2)))),75,780,170,C.mint,900,'left',-4);
    T('выручки в год',75,860,56,'#fff',800,'left');ctx.restore();
    sticker('💰',860,505,150,t,tp+.5,K.cta-.1);
  }
}
function Scta(t){const a=K.cta;photo('o3',t-a,.7);backing(760,1140);
  big(['ХОТИТЕ ПРОВЕРИТЬ'],75,860,70,[C.white],t,a+.1);big(['НА ВАШЕМ БИЗНЕСЕ?'],75,940,70,[C.amber],t,a+.4);
  const kw=A('слово');const kp=pop(t,kw,.5);const pul=1+.03*Math.sin(t*8);
  if(t>=a+.8){ctx.save();ctx.translate(540,1045);const s=t>=kw?kp*pul:pop(t,a+.8,.4);ctx.scale(s,s);ctx.shadowColor='rgba(255,61,154,.8)';ctx.shadowBlur=40;rr(-420,-54,840,108,54);ctx.fillStyle=t>=kw?C.pink:'rgba(255,255,255,.18)';ctx.fill();ctx.shadowColor='transparent';
    T('Напишите в директ: ДЕМО',0,20,50,'#fff',900,'center');ctx.restore()}
}
"""

OV2=r"""
/* ===================== v4: контраст + рекламный макет ===================== */
bg=function(t,mood){
  ctx.fillStyle='#0e0816';ctx.fillRect(0,0,W,H);
  const im=IMG.bg;if(im){const z=1.05+.025*Math.sin(t*.15);ctx.save();ctx.translate(W/2+Math.sin(t*.2)*12,H/2);ctx.scale(z,z);ctx.drawImage(im,-W/2,-H/2,W,H);ctx.restore()}
  ctx.fillStyle='rgba(14,6,24,.66)';ctx.fillRect(0,0,W,H);
  const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(14,6,24,.35)');g.addColorStop(.5,'rgba(14,6,24,0)');g.addColorStop(1,'rgba(14,6,24,.5)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
};
function poster(t,mode){
  const im=IMG.bg;if(im){const z=1.04+.01*Math.min(t,6);ctx.save();ctx.translate(W/2,H/2);ctx.scale(z,z);ctx.drawImage(im,-W/2,-H/2,W,H);ctx.restore()}
  const g=ctx.createRadialGradient(540,800,60,540,800,980);g.addColorStop(0,'rgba(20,6,30,.74)');g.addColorStop(.7,'rgba(20,6,30,.5)');g.addColorStop(1,'rgba(20,6,30,.3)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  ctx.save();ctx.strokeStyle='rgba(232,194,122,.75)';ctx.lineWidth=3;rr(34,250,W-68,1000,36);ctx.stroke();ctx.restore();
  glow('КЕЙС',540,440,190,'#fff','center');
  ctx.save();ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=14;T('USA · CALIFORNIA',540,528,60,'#FFD27A',900,'center',5);ctx.restore();
  const L=[['КАК КЛИНИКА','#fff',790],['ПЕРЕСТАЛА ТЕРЯТЬ','#fff',925],['КЛИЕНТОВ','#5CF2B0',1060]];
  L.forEach(l=>{const s=fit(l[0],860,900,-3);T(l[0],540,l[2]+6,s,'rgba(0,0,0,.6)',900,'center',-3);T(l[0],540,l[2],s,l[1],900,'center',-3)});
  if(mode==='start'){
    const t1='АВТОМАТИЗАЦИЯ БИЗНЕСА НА РЕАЛЬНОМ КЕЙСЕ';const sz=Math.min(fit(t1,780,800,1),36);const pw=TW(t1,sz,800,1)+70;
    rr(540-pw/2,1118,pw,70,35);ctx.fillStyle='#FF3D9A';ctx.fill();T(t1,540,1164,sz,'#fff',800,'center',1);
  } else {
    const pul=1+.02*Math.sin(t*6);ctx.save();ctx.translate(540,1150);ctx.scale(pul,pul);ctx.shadowColor='rgba(255,61,154,.7)';ctx.shadowBlur=36;rr(-400,-52,800,104,52);ctx.fillStyle='#FF3D9A';ctx.fill();ctx.shadowColor='transparent';T('Напишите в директ: ДЕМО',0,18,46,'#fff',900,'center');ctx.restore();
    T('автоматизация бизнеса на реальном кейсе',540,1220,24,'rgba(255,255,255,.85)',700,'center',1);
  }
  {const pu=1+.025*Math.sin(t*4);ctx.save();ctx.translate(540,625);ctx.scale(pu,pu);ctx.shadowColor='rgba(92,242,176,.85)';ctx.shadowBlur=40;T('TEXT AI MANAGER',0,22,84,'#5CF2B0',900,'center',1);ctx.shadowColor='transparent';ctx.restore();}
  T('Fabrika Business',540,mode==='start'?1236:1262,26,'rgba(255,255,255,.9)',700,'center',2);
  for(let i=0;i<6;i++){const e=['🤖','💬','📅','💵','⭐','📈'][i];const an=t*(.5+i*.07)+i*1.05;const x=(i%2?1048:32),y=720+Math.sin(an*1.1+i)*440;emo(e,x,y,44+6*Math.sin(t*3+i));}
}

// ---- ambient motion icons
const KW=[['телефон','📞'],['звонит','📱'],['руки','🙌'],['мастер','💆'],['администратор','🧑‍💼'],['конкурент','🏃'],['процент','📊'],['долл','💵'],['знакомо','❓'],['директ','💬'],['whatsapp','💬'],['facebook','👍'],['telegram','✈️'],['клиент','🧑'],['записыв','📅'],['кейс','📂'],['клиника','🏥'],['медицин','⚕️'],['калифорн','🌴'],['ai','🤖'],['агент','🤖'],['мессенджер','💬'],['календар','📅'],['vagaro','📅'],['перепис','💬'],['цены','🏷️'],['скидк','🏷️'],['мультиязыч','🌍'],['языке','🌍'],['депозит','💳'],['отмен','↩️'],['правил','📋'],['сценар','⚙️'],['команд','👥'],['факты','✅'],['результат','📈'],['отзыв','⭐'],['yelp','⭐'],['google','⭐'],['zelle','💸'],['venmo','💸'],['график','🗓️'],['оплат','💳'],['запис','📅'],['ссылк','🔗'],['форм','📝'],['родител','👪'],['беремен','🤰'],['противопоказ','🩺'],['напоминан','⏰'],['тысяч','💰'],['выручк','💰'],['год','📆'],['месяц','🗓️'],['день','☀️'],['латте','☕'],['чашк','☕'],['демо','🚀'],['бизнес','💼'],['хочется','✨'],['сами','🎯'],['тысяч','🤑']];
const MONEY=['долл','тысяч','выручк','пятьдесят','пятнадцать','шестьсот','цента','стоим','сто'];
function hsh(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}
const AMB=[];let lastAmb=-9;
WORDS.forEach((wd,i)=>{const w=wd.w.toLowerCase().replace(/[^a-zа-яё0-9]/g,'');
  for(const k of KW){if(w.startsWith(k[0])){const mo=MONEY.some(m=>w.startsWith(m));if(mo||wd.s-lastAmb>2.6){AMB.push({e:k[1],s:wd.s,i,m:i%4,money:mo});lastAmb=wd.s}break}}
  
});
function ambient(t){
  if(t<K.hook||t>K.end-.3)return;
  ctx.save();
  let live=0;
  AMB.forEach(a=>{const age=t-a.s;if(age<0||age>2.4)return;
    const k=eb(pr(age,0,.25))*(1-pr(age,1.9,2.4));if(k<=0)return;
    const r=hsh(a.i),r2=hsh(a.i+9),side=(a.i%2)?1:-1,cx=side>0?900:180;
    let x,y,sz=64+16*r,rot=0;
    if(a.m===0){const an=age*3.2+r*6.28;x=cx+Math.cos(an)*70;y=430+r2*300+Math.sin(an)*60;rot=an*.4}            // orbit
    else if(a.m===1){x=cx+Math.sin(age*7+r*9)*55;y=430+r2*300+Math.cos(age*5+r*4)*50-age*30;rot=Math.sin(age*9)*.5}   // chaotic
    else if(a.m===2){x=cx+side*age*20;y=800-age*170*(.6+r);rot=Math.sin(age*5)*.35}                            // float up
    else {x=cx+Math.cos(age*2.2+r*6)*100*side;y=470+r2*230+Math.sin(age*4.4)*80;rot=age*2}                      // sweep
    const pop=1+.35*Math.max(0,1-age*4);
    ctx.save();ctx.globalAlpha=Math.min(1,k);ctx.translate(x,y);ctx.rotate(rot);ctx.scale(k*pop,k*pop);ctx.shadowColor='rgba(0,0,0,.45)';ctx.shadowBlur=18;emo(a.e,0,0,sz);ctx.restore();
    if(a.money&&age<1.3&&a.i%3===0){ // sudden money burst
      for(let j=0;j<5;j++){const q=hsh(a.i*13+j),q2=hsh(a.i*7+j*3),sd=(j%2?1:-1),px=(sd>0?1000:80)-sd*(20+q*80)*Math.min(1,age*3)+Math.sin(age*9+j)*20,py=300+q2*160+age*(500+q*500)+Math.sin(j*3+age*5)*40;
        const al=1-pr(age,.5,1.3);ctx.save();ctx.globalAlpha=al*Math.min(1,age*12);ctx.translate(px,py);ctx.rotate(age*(q2*14-7));emo(['💵','💰','🪙','💸','🤑'][j%5],0,0,58+q2*50);ctx.restore()}
    }
  });
  ctx.restore();
}
const _chrome4=chrome;chrome=function(t){_chrome4(t);ambient(t)};
function Scover(t){poster(t,'start')}
function Send(t){poster(t,'end')}
photo=function(k,t,shade,flip){const im=IMG[k];if(!im)return;const z=1.07-.05*Math.min(1,t/5);ctx.save();ctx.translate(W/2,H/2);if(flip)ctx.scale(-1,1);ctx.scale(z,z);ctx.drawImage(im,-W/2,-H/2,W,H);ctx.restore()};
function panel(y0,y1,a=.86){const g=ctx.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'rgba(14,6,24,0)');g.addColorStop(.18,'rgba(14,6,24,'+a+')');g.addColorStop(1,'rgba(14,6,24,'+a+')');ctx.fillStyle=g;ctx.fillRect(0,y0,W,y1-y0)}
function S4(t){
  const a=K.fear;photo((t-a)<2.0?'o2':'o4',t-a);panel(840,1130);
  big(['А ХОЧЕТСЯ,'],75,925,66,['#fff'],t,a+.1);
  big(['ЧТОБЫ КЛИЕНТЫ'],75,1000,66,['#FFD27A'],t,a+.5);
  big(['ЗАПИСЫВАЛИСЬ САМИ'],75,1075,62,['#5CF2B0'],t,a+1.3);
}
function Ssafe(t){const a=K.safe;CURN=8;photo('o1',t-a,0,true);panel(780,1130);
  const k=pop(t,a+.2);ctx.save();ctx.globalAlpha=cl(k);
  T('Беременность?',75,900,70,'#fff',900,'left',-2);T('Противопоказания?',75,980,64,'#FFD27A',900,'left',-2);ctx.restore();
  const k2=pop(t,A('по настроенному'),.5);ctx.save();ctx.globalAlpha=cl(k2);T('→ команде, по сценарию',75,1060,46,'#5CF2B0',900,'left',-1);ctx.restore();
  sticker('🤰',880,880,110,t,a+.3,K.inside-.1);sticker('🩺',880,1010,100,t,A('противопоказаниях'),K.inside-.1);
}
function Scta(t){const a=K.cta;photo((t-a)<2.6?'o3':'o5',t-a);panel(850,1260,.9);
  big(['ХОТИТЕ ПРОВЕРИТЬ'],75,960,64,['#fff'],t,a+.1);big(['НА ВАШЕМ БИЗНЕСЕ?'],75,1035,64,['#FFD27A'],t,a+.4);
  const kw=A('слово');const kp=pop(t,kw,.5);const pul=1+.03*Math.sin(t*8);
  if(t>=a+.8){ctx.save();ctx.translate(540,1150);const s=t>=kw?kp*pul:pop(t,a+.8,.4);ctx.scale(s,s);ctx.shadowColor='rgba(255,61,154,.8)';ctx.shadowBlur=40;rr(-420,-50,840,100,50);ctx.fillStyle='#FF3D9A';ctx.fill();ctx.shadowColor='transparent';
    T('Напишите в директ: ДЕМО',0,18,48,'#fff',900,'center');ctx.restore()}
}
"""

rep("window.draw=function(t){",OV+OV2+"\nwindow.draw=function(t){")
rep("window.__rt=t;ctx.clearRect(0,0,W,H);","window.__rt=t;window.__reg=[];CURN=0;ctx.clearRect(0,0,W,H);")
rep("if(t>=OFF-.2)subs(t);","if(t>=OFF-.2&&cur!=='end'&&cur!=='cta'){subs(t);reg('sub',65,1135,950,125)}")
rep("if(cur!=='cover')chrome(t);","if(cur!=='cover'&&cur!=='end')chrome(t);")
rep("const SC=['cover','hook','stats','pains','fear','intro','c2','c1','c3','c4','c5','c6','vag','safe','inside','num','cta'];","const SC=['cover','hook','stats','pains','fear','intro','c2','c1','c3','c4','c5','c6','vag','safe','inside','num','cta','end'];")
rep("cta:Scta})[cur](t);","cta:Scta,end:Send})[cur](t);")
open('/home/user/sistema-app/production/endospheres-usa/motion/agent-review3.html','w',encoding='utf8').write(src)
print('written')
