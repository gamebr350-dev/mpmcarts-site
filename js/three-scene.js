import * as THREE from 'three';
import {SVGLoader} from 'three/addons/loaders/SVGLoader.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

const cv=document.getElementById('gl');
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let R;
try{R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'})}catch(e){document.body.classList.add('no-gl');throw e}
R.setPixelRatio(Math.min(devicePixelRatio,2));R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
const S=new THREE.Scene();const C=new THREE.PerspectiveCamera(35,1,.1,100);C.position.set(0,0,9);
const pm=new THREE.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
const key=new THREE.PointLight(0xb07cff,70,30);key.position.set(-3,2,4);S.add(key);
const rim=new THREE.PointLight(0x5a00e6,80,30);rim.position.set(4,-1,-2);S.add(rim);
S.add(new THREE.AmbientLight(0xffffff,.25));

// partículas
const N=700,pg=new THREE.BufferGeometry(),pp=new Float32Array(N*3);
for(let i=0;i<N;i++){pp[i*3]=(Math.random()-.5)*22;pp[i*3+1]=(Math.random()-.5)*14;pp[i*3+2]=-Math.random()*12}
pg.setAttribute('position',new THREE.BufferAttribute(pp,3));
const dust=new THREE.Points(pg,new THREE.PointsMaterial({color:0xcdb6ff,size:.025,transparent:true,opacity:.6}));S.add(dust);

// logo extrudado a partir do vetor
const root=new THREE.Group();S.add(root);
const logo=new THREE.Group();root.add(logo);
const mFace=new THREE.MeshPhysicalMaterial({color:0x7a1fe6,metalness:.75,roughness:.24,emissive:0x2a0060,emissiveIntensity:.35,clearcoat:1,clearcoatRoughness:.15});
const mSide=new THREE.MeshPhysicalMaterial({color:0xd9d9e6,metalness:1,roughness:.18});
const svgTxt=await fetch('img/logo-path.svg').then(r=>r.text());
const data=new SVGLoader().parse(svgTxt);
const shapes=data.paths.flatMap(p=>SVGLoader.createShapes(p));
const geo=new THREE.ExtrudeGeometry(shapes,{depth:46,bevelEnabled:true,bevelThickness:6,bevelSize:4,bevelSegments:4,curveSegments:10});
geo.center();geo.computeVertexNormals();
const lm=new THREE.Mesh(geo,[mFace,mSide]);lm.scale.set(.0058,-.0058,.0058);logo.add(lm);

// paleta: 4 placas
const pal=[[0x5a00e6,.3,.35],[0x050505,.6,.2],[0x0a1530,.35,.4],[0xc9c9d4,.15,1]];
const sw=pal.map(([c,r,m],i)=>{const g=new RoundedBoxGeometry(1,1.45,.1,6,.08);const mesh=new THREE.Mesh(g,new THREE.MeshPhysicalMaterial({color:c,roughness:r,metalness:m,clearcoat:.8}));mesh.scale.setScalar(.001);root.add(mesh);return mesh});

// texturas desenhadas no canvas
const logoImg=await new Promise(res=>{const im=new Image();im.onload=()=>res(im);im.src='img/logo.png'});
const tex=(w,h,draw)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');draw(x,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const cardTex=tex(1024,600,(x,w,h)=>{const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#0b0712');g.addColorStop(1,'#1a0b33');x.fillStyle=g;x.fillRect(0,0,w,h);x.drawImage(logoImg,70,150,300,264);x.fillStyle='#f4f3f8';x.font='800 64px Montserrat, sans-serif';x.fillText('MPMC ARTS',420,280);x.fillStyle='#9b5cff';x.font='500 30px Montserrat, sans-serif';x.fillText('Design, sites e IA',424,335);x.fillStyle='#c4c4ce';x.font='400 26px Montserrat, sans-serif';x.fillText('(35) 9 9868-5089   @mpmc.arts',424,470)});
const bookTex=tex(600,840,(x,w,h)=>{x.fillStyle='#08060c';x.fillRect(0,0,w,h);x.globalAlpha=.9;x.drawImage(logoImg,200,330,200,176);x.globalAlpha=1;x.strokeStyle='rgba(155,92,255,.35)';x.lineWidth=3;x.strokeRect(30,30,w-60,h-60)});
const phoneImg=await new Promise(res=>{const im=new Image();im.onload=()=>res(im);im.src='img/id-social.webp'});
const phoneTex=tex(520,1080,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);const s=Math.max(w/phoneImg.width,h/phoneImg.height)*1.0;x.drawImage(phoneImg,(w-phoneImg.width*s)/2,(h-phoneImg.height*s)/2,phoneImg.width*s,phoneImg.height*s)});
const dark=new THREE.MeshPhysicalMaterial({color:0x0b0812,roughness:.45,metalness:.3,clearcoat:.5});
const mk=(g,front)=>{const mats=[dark,dark,dark,dark,new THREE.MeshPhysicalMaterial({map:front,roughness:.35,clearcoat:.6}),dark];return new THREE.Mesh(g,mats)};
const card=mk(new THREE.BoxGeometry(1.75,1.02,.03),cardTex);
const book=mk(new THREE.BoxGeometry(1.5,2.1,.22),bookTex);
const phone=new THREE.Group();const pb=new THREE.Mesh(new RoundedBoxGeometry(1.02,2.08,.09,6,.12),new THREE.MeshPhysicalMaterial({color:0x1a1622,metalness:.9,roughness:.25}));
const scr=new THREE.Mesh(new THREE.PlaneGeometry(.92,1.96),new THREE.MeshBasicMaterial({map:phoneTex}));scr.position.z=.047;phone.add(pb,scr);
[card,book,phone].forEach(o=>{o.scale.setScalar(.001);root.add(o)});

// estados por etapa
const mob=()=>innerWidth<1000;
const CFG=()=>mob()?{hero:[0,3.3,.6],c:[0,1.95],s1:.66,ls2:.55,ly2:1.05,ls4:.45,ly4:1.2,sp:.7,ss:.58,as:.68,ax:[-.8,.1,.85]}:{hero:[3.55,.2,.78],c:[2.1,0],s1:1.3,ls2:.42,ly2:1.35,ls4:.34,ly4:1.55,sp:1.15,ss:1,as:1,ax:[-1.25,.05,1.45]};
const tall=()=>innerWidth/innerHeight<1.25;
function place(p){
 const g=CFG(),c=g.c;
 if(!mob()){const vh=Math.tan(THREE.MathUtils.degToRad(C.fov/2))*C.position.z,hw=vh*C.aspect;
  g.hero=tall()?[0,vh*.6,.5]:[hw*.7,.2,.78*Math.min(1,hw/4.75)]}
 const k=t=>Math.min(1,Math.max(0,t));const e=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;const lerp=(a,b,t)=>a+(b-a)*t;
 const a=e(k(p)),b=e(k(p-1)),d=e(k(p-2)),f=e(k(p-3));
 let ls=lerp(g.hero[2],g.s1,a);ls=lerp(ls,g.s1*g.ls2,b);ls=lerp(ls,g.s1*g.ls4,f);
 logo.scale.setScalar(ls);
 let lx=lerp(g.hero[0],c[0],a),ly=lerp(g.hero[1],c[1],a);ly=lerp(ly,c[1]+g.ly2,b);ly=lerp(ly,c[1]+g.ly4,f);
 logo.position.set(lx,ly,0);
 logo.rotation.y=lerp(0,Math.PI*2,a);
 sw.forEach((s,i)=>{const show=b*(1-f);const tx=c[0]+(i-1.5)*g.sp;
  const stackX=c[0]-g.sp*.6+i*.07,stackY=c[1]-.35+i*.05;
  s.position.set(lerp(tx,stackX,d),lerp(c[1]-.35,stackY,d),lerp(0,-.3-i*.25,d));
  s.rotation.set(lerp(0,-.25,d),lerp((i-1.5)*-.18,.6,d),lerp(0,.06,d));
  s.scale.setScalar(Math.max(.001,show*g.ss))});
 const ap=Math.max(.001,f*g.as);
 card.position.set(c[0]+g.ax[0],c[1]-.75*g.as,.6);card.rotation.set(-.35,.45,.08);card.scale.setScalar(ap);
 book.position.set(c[0]+g.ax[1],c[1]-.3*g.as,-.4);book.rotation.set(-.12,-.25,-.06);book.scale.setScalar(ap);
 phone.position.set(c[0]+g.ax[2],c[1]-.35*g.as,.3);phone.rotation.set(-.08,-.5,.04);phone.scale.setScalar(ap);
}
// rolagem: hero->pin
const heroEl=document.getElementById('topo'),mkEl=document.getElementById('marca');
let mx=0,my=0;addEventListener('pointermove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5},{passive:true});
const size=()=>{const w=innerWidth,h=innerHeight;R.setSize(w,h,false);C.aspect=w/h;C.position.z=mob()?15:9;C.updateProjectionMatrix()};addEventListener('resize',size);size();
let intro=RM?1:0;const t0=performance.now();
const k01=v=>Math.min(1,Math.max(0,v));
function frame(t){
 const H=innerHeight,hh=heroEl.offsetHeight;
 const pre=k01(scrollY/hh);
 const mr=mkEl.getBoundingClientRect();
 const near=mr.top<H&&mr.bottom>0;
 const heroOn=scrollY<hh;
 let p=0;
 if(near){p=mr.top>2?k01(1-mr.top/H):1+(window.__mk||0)*3.2}
 place(p);
 // no hero o logo sobe junto com a página
 if(!near){const vh=2*Math.tan(THREE.MathUtils.degToRad(C.fov/2))*C.position.z;logo.position.y+=pre*vh*(hh/H)}
 if(!RM){intro=Math.min(1,(t-t0)/1600);const ei=1-Math.pow(1-intro,4);logo.scale.multiplyScalar(ei);logo.rotation.y+=(1-ei)*-3+(near?0:Math.sin(t/2400)*.18)}
 root.rotation.y+=(mx*.35-root.rotation.y)*.05;root.rotation.x+=(my*.2-root.rotation.x)*.05;
 sw.forEach((s,i)=>{if(!RM)s.position.y+=Math.sin(t/900+i)*.02});
 dust.rotation.y=t/40000;dust.position.y=near?0:-scrollY/1400;
 const on=heroOn||near;cv.style.opacity=on?1:0;
 if(on)R.render(S,C);
 requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
