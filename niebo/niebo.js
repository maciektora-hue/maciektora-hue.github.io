// Silnik „Nieba z tekstów”: wspólny dla wszystkich nieb, po polsku i po angielsku. Ustawienia daje window.NIEBO w pliku HTML, język — atrybut lang.
{
const $=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const KOL=['#4a7df5','#c99400','#d6336c','#12a5b0'],{GR,OPIS,KOLEKCJE,domyslna,POMIN=[],STRONY={}}=window.NIEBO;
const EN=document.documentElement.lang==='en',_=(pl,en)=>EN?en:pl;
const spokoj=matchMedia('(prefers-reduced-motion:reduce)').matches;
GR.forEach((g,i)=>{const s=el('span'),k=el('i');k.style.background=KOL[i];s.append(k,g);$('kol').append(s)});
const start=D=>{
  const {docs,secs}=D,kg=i=>KOL[docs[secs[i].d].g];
  // odleglosc, z ktorej miesci sie cale niebo, takze po obrocie
  const WYS=Math.max(...secs.map(s=>Math.abs(s.q[1]))),SZE=Math.max(...secs.map(s=>Math.hypot(s.q[0],s.q[2]))),SK=Math.max(1,Math.max(WYS,SZE)/185);
  // gwiazdy
  const tex=k=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);
    g.addColorStop(0,'#fff');g.addColorStop(.1,'#fff');g.addColorStop(.2,k);g.addColorStop(.42,k+'44');g.addColorStop(1,k+'00');x.fillStyle=g;x.fillRect(0,0,128,128);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t};
  const T=KOL.map(tex),SP=[];
  const nodes=secs.map((s,i)=>({id:i,fx:s.q[0],fy:s.q[1],fz:s.q[2],x:s.q[0],y:s.q[1],z:s.q[2]}));
  const links=[];
  secs.forEach((s,i)=>s.n.forEach(([j])=>links.push({source:i,target:j,nit:i})));
  let sel=-1,dok=-1,traf=null,pow=true,wyc=0;
  const wid=l=>l.nit===sel;
  const G=new ForceGraph3D($('sky'),{controlType:'orbit'}).backgroundColor('#070b1a').showNavInfo(false).enableNodeDrag(false)
    .cooldownTicks(6).warmupTicks(0).nodeLabel(()=>'').linkLabel(()=>'')
    .nodeThreeObject(n=>{const m=new THREE.Sprite(new THREE.SpriteMaterial({map:T[docs[secs[n.id].d].g],transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));
      const r=7+Math.min(9,Math.sqrt(secs[n.id].w)*.42)+(secs[n.id].p<0?6:0);m.userData.r=r;m.scale.set(r,r,1);SP[n.id]=m;return m})
    .linkVisibility(wid).linkColor(()=>'#ffffff').linkOpacity(.85).linkWidth(.35).linkCurvature(.12)
    .linkDirectionalParticles(spokoj?0:4).linkDirectionalParticleWidth(1.5).linkDirectionalParticleSpeed(.006).linkDirectionalParticleColor(()=>'#ffffff')
    .graphData({nodes,links})
    .onNodeClick(n=>gwiazda(n.id)).onBackgroundClick(()=>zamknij())
    .onNodeHover(n=>{$('sky').style.cursor=n?'pointer':'';const h=n?n.id:-1;if(h!==hov){hov=h;nitki()}$('podp').hidden=!n||!mysz;if(n)$('podp').textContent=secs[n.id].t});
  let hov=-1,mysz=false;
  const scena=G.scene();
  // linie gwiazdozbiorow: rodzic–dziecko
  const P=[],C=[],col=new THREE.Color(),ln=[];
  secs.forEach((s,i)=>{if(s.p<0)return;P.push(...s.q,...secs[s.p].q);ln.push(i);col.set(kg(i));C.push(col.r,col.g,col.b,col.r,col.g,col.b)});
  const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(P,3));lg.setAttribute('color',new THREE.Float32BufferAttribute(C,3));
  const C0=C.slice();scena.add(new THREE.LineSegments(lg,new THREE.LineBasicMaterial({vertexColors:true,transparent:true,opacity:.38,depthWrite:false,blending:THREE.AdditiveBlending})));
  // powiazania: kazda para najblizszych sekcji z roznych tekstow to jeden luk, tym jasniejszy, im mocniejsze wspolne hasla
  const PARY=[],mam=new Set();secs.forEach((s,i)=>s.n.forEach(([j,k,m])=>{const q=Math.min(i,j)+'-'+Math.max(i,j);if(!mam.has(q)){mam.add(q);PARY.push({i,j,k,m})}}));
  PARY.sort((a,b)=>b.m-a.m);const maxM=PARY.length?PARY[0].m:1,OD=14,JAS=Math.min(1,(771/PARY.length)**.9);
  const np=new Float32Array(PARY.length*OD*6),nc=new Float32Array(PARY.length*OD*6),ka=new THREE.Color(),kb=new THREE.Color();
  PARY.forEach((l,n)=>{const A=new THREE.Vector3(...secs[l.i].q),B=new THREE.Vector3(...secs[l.j].q),M=A.clone().add(B).multiplyScalar(.5);
    M.add(M.clone().normalize().multiplyScalar(A.distanceTo(B)*.18));l.luk=new THREE.QuadraticBezierCurve3(A,M,B);
    const P=l.luk.getPoints(OD);for(let z=0;z<OD;z++){P[z].toArray(np,(n*OD+z)*6);P[z+1].toArray(np,(n*OD+z)*6+3)}});
  const ng=new THREE.BufferGeometry();ng.setAttribute('position',new THREE.BufferAttribute(np,3));ng.setAttribute('color',new THREE.BufferAttribute(nc,3));
  const NL=new THREE.LineSegments(ng,new THREE.LineBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));NL.raycast=()=>{};NL.frustumCulled=false;scena.add(NL);
  // iskry plyna po najmocniejszych
  const IS=spokoj?[]:PARY.slice(0,160),ip=new Float32Array(IS.length*3),ig=new THREE.BufferGeometry();ig.setAttribute('position',new THREE.BufferAttribute(ip,3));
  const IP=new THREE.Points(ig,new THREE.PointsMaterial({color:'#ffffff',size:2.4,sizeAttenuation:false,transparent:true,opacity:.85,depthWrite:false}));IP.raycast=()=>{};IP.frustumCulled=false;scena.add(IP);
  function nitki(){NL.visible=pow;IP.visible=pow&&!traf&&sel<0&&dok<0;if(!pow)return;
    PARY.forEach((l,n)=>{const sila=(.035+.5*(l.m/maxM)**1.4)*JAS,da=secs[l.i].d,db=secs[l.j].d;let f=sila;
      if(traf)f=traf.has(l.i)&&traf.has(l.j)?1:0;else if(sel>=0)f=0;else if(dok>=0)f=da===dok||db===dok?.2+sila:0;
      if(hov>=0&&sel<0&&!traf)f=l.i===hov||l.j===hov?1.5:f*.35;
      ka.set(kg(l.i)).multiplyScalar(f);kb.set(kg(l.j)).multiplyScalar(f);
      for(let z=0;z<=OD;z++){const t=z/OD,R=ka.r+(kb.r-ka.r)*t,g=ka.g+(kb.g-ka.g)*t,b=ka.b+(kb.b-ka.b)*t;
        if(z<OD){const o=(n*OD+z)*6;nc[o]=R;nc[o+1]=g;nc[o+2]=b}if(z){const o=(n*OD+z-1)*6+3;nc[o]=R;nc[o+1]=g;nc[o+2]=b}}});
    ng.attributes.color.needsUpdate=true}
  // pyl
  const Q=[];for(let i=0;i<1400;i++){const u=Math.random()*2-1,f=Math.random()*6.283,r=(700+Math.random()*900)*SK,w=Math.sqrt(1-u*u);Q.push(r*w*Math.cos(f),r*u,r*w*Math.sin(f))}
  const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute(Q,3));
  scena.add(new THREE.Points(pg,new THREE.PointsMaterial({color:'#9fb2dd',size:1.6,sizeAttenuation:false,transparent:true,opacity:.55,depthWrite:false})));
  const ctl=G.controls();ctl.autoRotate=!spokoj;ctl.autoRotateSpeed=.45;ctl.enableDamping=true;ctl.minDistance=40;ctl.maxDistance=1100*SK;
  $('sky').addEventListener('pointerdown',()=>{ctl.autoRotate=false});$('sky').addEventListener('wheel',()=>{ctl.autoRotate=false},{passive:true});
  $('sky').addEventListener('pointermove',e=>{mysz=e.pointerType==='mouse';$('podp').style.transform=`translate(${Math.min(e.clientX+14,innerWidth-280)}px,${e.clientY+14}px)`});
  const dal=()=>Math.max(WYS*1.3,SZE*1.02/(innerWidth/innerHeight))/.466;
  const MS=spokoj?0:1200;
  const lec=(q,d)=>{const k=G.camera().position,v=new THREE.Vector3(k.x-q[0],k.y-q[1],k.z-q[2]).setLength(d);
    G.cameraPosition({x:q[0]+v.x,y:q[1]+v.y,z:q[2]+v.z},{x:q[0],y:q[1],z:q[2]},MS)};
  // panel zaslania czesc ekranu, wiec srodek obrazu przesuwa sie na to, co widac
  const kadr=()=>{const W=innerWidth,H=innerHeight,o=!$('pan').hidden,t=W<=700;G.camera().setViewOffset(W,H,o&&!t?195:0,o&&t?H*.24:0,W,H)};
  const cale=()=>{G.cameraPosition({x:0,y:40,z:dal()},{x:0,y:0,z:0},MS);ctl.autoRotate=!spokoj};
  G.cameraPosition({x:0,y:40,z:dal()},{x:0,y:0,z:0},0);
  // ktore gwiazdy swieca
  let jasne=null;
  const odsw=()=>{
    if(traf)jasne=traf;else if(sel>=0){jasne=new Set([sel,...secs[sel].n.map(z=>z[0])]);secs.forEach((s,i)=>{if(s.p===sel||secs[sel].p===i)jasne.add(i)})}
    else if(dok>=0){jasne=new Set();secs.forEach((s,i)=>{if(s.d===dok)jasne.add(i)});if(pow)PARY.forEach(l=>{if(secs[l.i].d===dok)jasne.add(l.j);if(secs[l.j].d===dok)jasne.add(l.i)})}else jasne=null;
    const A=lg.attributes.color.array;ln.forEach((i,k)=>{const f=!jasne||dok>=0&&secs[i].d===dok?1:sel>=0&&secs[i].d===secs[sel].d?.75:.16;for(let z=0;z<6;z++)A[k*6+z]=C0[k*6+z]*f});lg.attributes.color.needsUpdate=true;
    nitki();G.linkVisibility(wid);G.d3ReheatSimulation();
  };
  const naglowek=(d,tyt)=>{const p=$('pan');p.replaceChildren();p.hidden=false;kadr();document.body.classList.add('pan');p.scrollTop=0;
    const s=el('div','src');if(d>=0){const k=el('i');k.style.background=KOL[docs[d].g];s.append(k,docs[d].t)}
    const x=el('button','x','×');x.setAttribute('aria-label',_('Zamknij','Close'));x.onclick=zamknij;p.append(s,x,el('h2','',tyt));return p};
  const poz=(t,m,f)=>{const l=el('li'),b=el('button','',t);if(m)b.append(el('small','',m));b.onclick=f;l.append(b);return l};
  const link=(u,t)=>{const a=el('a','go',t);a.href=u;a.target='_blank';a.rel='noopener';return a};
  function zamknij(){sel=-1;dok=-1;wyc=0;$('pan').hidden=true;kadr();document.body.classList.remove('pan');odsw()}
  function gwiazda(i){ctl.autoRotate=false;sel=i;dok=-1;traf=null;$('szukaj').value='';$('ile').textContent='';const s=secs[i],p=naglowek(s.d,s.t);
    p.append(el('p','',s.x),link(s.u,_('Czytaj tę sekcję','Read this section')+docs[s.d].j),el('h3','',s.n.length?_('Najbliżej w innych tekstach','Closest in other texts'):_('Samotna gwiazda: żadne hasło nie łączy jej z innym tekstem.','A lone star: no keyword links it to another text.')));
    const u=el('ul');s.n.forEach(([j,k])=>u.append(poz(secs[j].t,docs[secs[j].d].s+_(' · łączy: ',' · shared: ')+k.join(', '),()=>gwiazda(j))));p.append(u);
    if(wyc){const b=el('button','',wyc<W.length?_('Dalej','Next'):_('Koniec wycieczki','End of tour'));b.style.marginTop='14px';b.onclick=()=>wyc<W.length?krok():(zamknij(),cale());p.append(b)}
    odsw();
    const Z=[s.q,...s.n.map(z=>secs[z[0]].q)],m=[0,1,2].map(a=>Z.reduce((x,q)=>x+q[a],0)/Z.length),R=Math.max(...Z.map(q=>Math.hypot(q[0]-m[0],q[1]-m[1],q[2]-m[2])));
    lec(m,Math.max(110,R*(innerWidth<=700?4:2.9)+30))}
  function tekst(d){ctl.autoRotate=false;sel=-1;dok=d;traf=null;wyc=0;$('szukaj').value='';$('ile').textContent='';const p=naglowek(d,docs[d].s);p.append(link(docs[d].u,_('Otwórz tekst','Open the text')+docs[d].j));
    const L=PARY.filter(l=>secs[l.i].d===d||secs[l.j].d===d);if(L.length){const u=el('ul');
      L.slice(0,6).forEach(l=>{const [a,b]=secs[l.i].d===d?[l.i,l.j]:[l.j,l.i];u.append(poz(secs[a].t+' ↔ '+secs[b].t,docs[secs[b].d].s+_(' · łączy: ',' · shared: ')+l.k.join(', '),()=>gwiazda(a)))});
      p.append(el('h3','',_('Najmocniejsze powiązania','Strongest links')),u)}
    const u=el('ul');secs.forEach((s,i)=>{if(s.d===d)u.append(poz(s.t,'',()=>gwiazda(i)))});p.append(el('h3','',_('Sekcje: ','Sections: ')+u.children.length),u);odsw();lec(docs[d].c,docs[d].r*3+50)}
  $('spisb').onclick=()=>{zamknij();const p=naglowek(-1,_('Teksty: ','Texts: ')+docs.length);GR.forEach((g,i)=>{const u=el('ul');docs.forEach((d,k)=>{if(d.g===i)u.append(poz(d.s,secs.filter(s=>s.d===k).length+_(' sekcji',' sections'),()=>tekst(k)))});p.append(el('h3','',g),u)})};
  $('pow').onclick=()=>{pow=!pow;$('pow').setAttribute('aria-pressed',pow);odsw()};
  $('calosc').onclick=()=>{$('szukaj').value='';$('ile').textContent='';traf=null;zamknij();cale()};
  // wycieczka: od gwiazdy do najblizszej w jeszcze nieodwiedzonym tekscie
  let W=[];secs.forEach((s,k)=>{if(s.n.length<3)return;const T2=[],byl=new Set();let i=k;
    while(i!=null&&T2.length<8){T2.push(i);byl.add(secs[i].d);const n=secs[i].n.find(z=>!byl.has(secs[z[0]].d));i=n?n[0]:null}
    const g=t=>t.length*10+new Set(t.map(i=>docs[secs[i].d].g)).size;if(!W.length||g(T2)>g(W))W=T2});
  function krok(){const i=W[wyc++];gwiazda(i)}
  $('wycb').onclick=()=>{wyc=0;krok()};
  const bez=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ł/g,'l'),IDX=secs.map(s=>bez([s.t,s.x,s.k.join(' ')].join(' ')));
  $('szukaj').oninput=()=>{const q=bez($('szukaj').value.trim());zamknij();if(q.length<2){traf=null;$('ile').textContent='';odsw();return}
    if(!traf){cale();ctl.autoRotate=false}/* „paliwo” ma znaleźć też „paliwa” i „paliw” */const slowa=q.split(/\s+/).map(w=>w.length>4?w.replace(EN?/(ies|es|s|y)$/:/[aeiouy]$/,''):w);traf=new Set();IDX.forEach((t,i)=>{if(slowa.every(w=>t.includes(w)))traf.add(i)});$('ile').textContent=traf.size?_('Świeci: ','Glowing: ')+traf.size:_('Nic nie świeci','Nothing glows');odsw()};
  $('szukaj').onkeydown=e=>{if(e.key==='Enter'&&traf&&traf.size){const T2=[...traf],q=$('szukaj').value;wyc=0;const p=naglowek(-1,_(`„${q}”: `,`“${q}”: `)+T2.length),u=el('ul');T2.forEach(i=>u.append(poz(secs[i].t,docs[secs[i].d].s,()=>gwiazda(i))));p.append(u)}};
  addEventListener('keydown',e=>{if(e.key==='Escape')zamknij()});
  const ET=docs.map((d,i)=>{const b=el('button'),k=el('i');k.style.background=KOL[d.g];b.append(k,d.s);b.onclick=()=>tekst(i);$('lab').append(b);return b});
  let SZ=[];const mierz=()=>{SZ=ET.map(b=>[b.offsetWidth,b.offsetHeight]);G.width(innerWidth).height(innerHeight);kadr()};mierz();addEventListener('resize',mierz);document.fonts&&document.fonts.ready.then(mierz);
  const v=new THREE.Vector3();
  const klatka=t=>{
    if(IP.visible&&IS.length){IS.forEach((l,n)=>l.luk.getPoint((t*.00012+n*.37)%1,v).toArray(ip,n*3));ig.attributes.position.needsUpdate=true}
    SP.forEach((m,i)=>{const on=!jasne||jasne.has(i),f=i===sel?2.1:i===hov||traf&&on?1.7:1,tw=spokoj?1:1+.16*Math.sin(t*.0016+i*2.4),r=m.userData.r*f*(on?tw:.75);
      m.material.opacity+=((on?1:.13)-m.material.opacity)*.12;m.scale.set(r,r,1)});
    const cam=G.camera(),zaj=[],wys=docs.map((d,i)=>{v.set(d.c[0],d.c[1]+d.r*.75,d.c[2]);const o=v.distanceTo(cam.position);v.project(cam);return{i,o,z:v.z,x:(v.x+1)/2*innerWidth,y:(1-v.y)/2*innerHeight}}).sort((a,b)=>(b.i===dok)-(a.i===dok)||(sel<0&&dok<0?docs[b.i].r-docs[a.i].r:a.o-b.o));
    const gora=innerWidth<=700?118:62,dol=innerHeight-(innerWidth<=700?130:70);
    wys.forEach(({i,z,x,y})=>{const [w,h]=SZ[i],X=x-w/2,Y=y-h/2,poza=z>1||X<4||X+w>innerWidth-4||Y<gora||Y+h>dol,kol=zaj.some(r=>X<r[2]+4&&X+w+4>r[0]&&Y<r[3]+4&&Y+h+4>r[1]),s=ET[i].style;
      const cichy=traf&&![...traf].some(k=>secs[k].d===i)||sel>=0&&i!==secs[sel].d&&!secs[sel].n.some(n=>secs[n[0]].d===i)||dok>=0&&i!==dok&&!(pow&&PARY.some(l=>{const a=secs[l.i].d,b=secs[l.j].d;return a===dok&&b===i||b===dok&&a===i}));
      if(poza||kol||cichy){s.visibility='hidden';return}s.visibility='visible';s.transform=`translate(${X}px,${Y}px)`;zaj.push([X,Y,X+w,Y+h])});
    requestAnimationFrame(klatka)};
  nitki();requestAnimationFrame(klatka);$('stan').hidden=true;
};
const policz=rows=>{
  let z=7;const los=()=>{z=z+0x6D2B79F5|0;let t=Math.imul(z^z>>>15,1|z);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},norm=()=>Math.sqrt(-2*Math.log(1-los()))*Math.cos(6.2832*los());
  const kody=[...new Set([...Object.keys(OPIS),...rows.map(r=>r.document_code)])].filter(c=>rows.some(r=>r.document_code===c)),ix=new Map(kody.map((c,i)=>[c,i]));
  rows.sort((a,b)=>ix.get(a.document_code)-ix.get(b.document_code)||a.structure_order-b.structure_order);
  const n=rows.length,m=kody.length,Dk=rows.map(r=>ix.get(r.document_code)),K=rows.map(r=>new Set((r.keywords_pl||'').split(' · ').filter(Boolean))),ile=new Map();
  K.forEach(s=>s.forEach(k=>ile.set(k,(ile.get(k)||0)+1)));
  // im rzadsze wspolne haslo, tym blizej sekcje
  const w=k=>Math.log(n/ile.get(k)),dl=K.map(s=>Math.sqrt([...s].reduce((a,k)=>a+w(k)**2,0))),sim=K.map(()=>new Float64Array(n));
  for(let i=0;i<n;i++)for(let j=0;j<i;j++){let c=0;K[i].forEach(k=>{if(K[j].has(k))c+=w(k)**2});if(c)sim[i][j]=sim[j][i]=c/(dl[i]*dl[j])}
  const wg=s=>[...s].sort((a,b)=>w(b)-w(a));
  const near=K.map((s,i)=>[...sim[i].keys()].filter(j=>Dk[j]!==Dk[i]&&sim[i][j]>0).sort((a,b)=>sim[i][b]-sim[i][a]||a-b).slice(0,3).map(j=>[j,wg([...s].filter(k=>K[j].has(k))),[...s].reduce((a,k)=>a+(K[j].has(k)?w(k):0),0)*sim[i][j]]));
  // układ zawsze liczą hasła polskie, więc oba języki mają to samo niebo; angielskie tylko się wyświetlają
  const SL=new Map();if(EN)rows.forEach(r=>{const a=(r.keywords_en||'').split(' · ');(r.keywords_pl||'').split(' · ').forEach((k,i)=>SL.set(k,a[i]||k))});const na=L=>L.map(k=>SL.get(k)||k);
  const sid=new Map(rows.map((r,i)=>[r.section_id,i])),root=kody.map((x0,d)=>Dk.indexOf(d)),par=rows.map((r,i)=>i===root[Dk[i]]?-1:sid.get(r.parent_section_id)??root[Dk[i]]);
  // tomy Kolumbryny: w bazie tom i jego rozdziały leżą obok siebie, tu rozdziały wiszą na tomie
  let tom=-1;rows.forEach((r,i)=>{if(tom>=0&&Dk[tom]!==Dk[i])tom=-1;if(r.section_kind==='volume')tom=i;else if(tom>=0&&par[i]===par[tom])par[i]=tom});
  const wd=kody.map((x0,d)=>[...Dk.keys()].filter(i=>Dk[i]===d)),R=wd.map(I=>8+8.5*I.length**.45);
  // podobienstwo dokumentow: srednia z najlepszych par sekcji w obie strony
  const mx=(A,B)=>A.reduce((s,i)=>s+Math.max(...B.map(j=>sim[i][j])),0)/A.length,DS=wd.map(A=>wd.map(B=>A===B?0:mx(A,B)+mx(B,A))),top=Math.max(1e-9,...DS.flat());
  const LUZ=16+Math.max(0,n-400)*.08; // wiecej sekcji, wiecej oddechu miedzy gwiazdozbiorami
  const C=kody.map(()=>[norm()*140,norm()*140,norm()*140]),sc=[.004,.006,.009];
  for(let t=0;t<4000;t++){const F=C.map(()=>[0,0,0]);
    for(let a=0;a<m;a++)for(let b=0;b<a;b++){const d=[0,1,2].map(k=>C[a][k]-C[b][k]),L=Math.hypot(...d)+1e-6,mn=R[a]+R[b]+LUZ,f=(L>mn?-DS[a][b]/top*(L-mn)*.03:(mn-L)*.25)/L;for(let k=0;k<3;k++){F[a][k]+=d[k]*f;F[b][k]-=d[k]*f}}
    C.forEach((c,a)=>{for(let k=0;k<3;k++)c[k]+=F[a][k]-c[k]*sc[k]})}
  const sr=Q=>[0,1,2].map(k=>Q.reduce((s,q)=>s+q[k],0)/Q.length),c0=sr(C);C.forEach(c=>c.forEach((x0,k)=>c[k]-=c0[k]));
  const P=Array(n);
  wd.forEach((I,a)=>{const q=I.map(()=>[norm()*R[a]*.4,norm()*R[a]*.4,norm()*R[a]*.4]),loc=new Map(I.map((i,k)=>[i,k]));
    for(let t=0;t<700;t++){const F=q.map(()=>[0,0,0]);
      for(let x=0;x<q.length;x++)for(let y=0;y<x;y++){const dx=q[x][0]-q[y][0],dy=q[x][1]-q[y][1],dz=q[x][2]-q[y][2],f=9/(dx*dx+dy*dy+dz*dz+4);F[x][0]+=dx*f;F[x][1]+=dy*f;F[x][2]+=dz*f;F[y][0]-=dx*f;F[y][1]-=dy*f;F[y][2]-=dz*f}
      I.forEach((i,x)=>{const y=loc.get(par[i]);if(y==null)return;const d=[0,1,2].map(k=>q[x][k]-q[y][k]),L=Math.hypot(...d)+1e-6,f=(L-10)*.12/L;for(let k=0;k<3;k++){F[x][k]-=d[k]*f;F[y][k]+=d[k]*f}});
      q.forEach((p,x)=>{for(let k=0;k<3;k++)p[k]+=F[x][k]*.35*(1-t/800)})}
    const s=sr(q),g=R[a]/Math.max(1,...q.map(p=>Math.hypot(p[0]-s[0],p[1]-s[1],p[2]-s[2])));I.forEach((i,x)=>P[i]=q[x].map((v,k)=>C[a][k]+(v-s[k])*g))});
  // srodek kadru to srodek calej chmury, nie srednia
  const sro=[0,1,2].map(k=>(Math.max(...P.map(q=>q[k]))+Math.min(...P.map(q=>q[k])))/2);[...C,...P].forEach(q=>q.forEach((x0,k)=>q[k]-=sro[k]));
  const pole=(r,k)=>EN&&r[k+'_en']||r[k]||'';
  // STRONY mówi, dokąd prowadzi angielskie niebo: 'en' = jest index-en.html z tymi samymi kotwicami, 'en0' = jest, ale bez nich, 'oryg' = tekst od razu po angielsku
  const jz=c=>EN?STRONY[c]||'pl':'',ang=r=>r.canonical_url+(jz(r.document_code).startsWith('en')?'index-en.html':''),
    adres=(r,i)=>{const a=ang(r);return i===root[Dk[i]]||jz(r.document_code)==='en0'?a:a===r.canonical_url?r.deep_link:a+'#'+r.anchor};
  return{docs:kody.map((c,a)=>{const r=rows[root[a]],o=OPIS[c]||[pole(r,'document_title'),domyslna(r)];return{s:o[0],g:o[1],t:pole(r,'document_title'),u:ang(r),j:jz(c)==='pl'?' (in Polish)':'',c:C[a],r:R[a],root:root[a]}}),
    secs:rows.map((r,i)=>({t:pole(r,'section_title'),x:pole(r,'description'),u:adres(r,i),d:Dk[i],w:r.word_count||0,k:na(wg(K[i])),p:par[i],q:P[i],n:near[i].map(([j,k,m])=>[j,na(k),m])}))}};
const API='https://piosenki-api.onrender.com/api/content';
const blad=t=>{$('stan').hidden=false;$('co').textContent=t;$('znow').hidden=false};
const laduj=async()=>{$('znow').hidden=true;$('co').textContent=_('Zapalam niebo…','Lighting up the sky…');
  const wolno=setTimeout(()=>{$('co').textContent=_('Serwer się budzi, to może potrwać do minuty…','The server is waking up, this can take up to a minute…')},5000);let rows;
  try{rows=(await Promise.all(KOLEKCJE.map(c=>fetch(`${API}/${c}/explorer`,{cache:'no-store'}).then(r=>{if(!r.ok)throw Error(r.status);return r.json()})))).flatMap(d=>d.rows).filter(r=>!POMIN.includes(r.document_code));if(!rows.length)throw Error('pusto')}
  catch(e){console.error(e);blad(_('Nie udało się wczytać tekstów.','The texts could not be loaded.'));return}finally{clearTimeout(wolno)}
  try{start(policz(rows))}catch(e){console.error(e);$('sky').replaceChildren();$('lab').replaceChildren();blad(_('Ta przeglądarka nie pokazuje grafiki 3D.','This browser does not show 3D graphics.'))}};
$('znow').onclick=laduj;laduj();
}
