import {D,J} from './direcao.js';
const L=await(await fetch('linha.json')).json(),EV=await(await fetch('voz_env.json')).json();const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const FIM=L[L.length-1].ate;const Q=[];
for(const x of L){const S=D[x.k];if(!S)throw Error('sem direção '+x.k);const n=S.length;let livre=n-S.filter(s=>s.w).length,so=1-S.reduce((a,s)=>a+(s.w||0),0),a=x.ini;S.forEach((s,i)=>{const d=(s.w||so/livre)*(x.ate-x.ini),b=i==n-1?x.ate:a+d;s.dur=b-a;Q.push({s,a,b,x,i});a=b})}
export const PLANOS=Q;
function leg(x,t){const W=x.t.split(' '),B=[];let l='';for(const w of W){if((l+' '+w).length>58&&l){B.push(l);l=w}else l=l?l+' '+w:w;if(/[.?!]$/.test(w)&&l.length>26){B.push(l);l=''}}if(l)B.push(l);const T=B.reduce((a,b)=>a+b.length+4,0);let a=x.ini+.03;const D_=x.fim-x.ini;for(const b of B){const d=D_*(b.length+4)/T;if(t<a+d||b==B[B.length-1]){if(b.length<=34)return b;const m=b.length/2;let k=-1;for(let i=0;i<b.length;i++)if(b[i]==' '&&(k<0||Math.abs(i-m)<Math.abs(k-m)))k=i;return b.slice(0,k)+'\n'+b.slice(k+1)}a+=d}}
const QUEM={X:'MARIDO DA CIDA',L:'LIA',T:'TÉO',Y:'DONA CIDA'};
export function em(t){let q=Q.find(p=>t<p.b)||Q[Q.length-1];const s=q.s,x=q.x,u=cl((t-q.a)/(q.b-q.a)),tl=t-q.a,p={...s},f=Math.floor(t*24),voz=cl((EV[f]||0)*.6+(EV[f+1]||0)*.4);const st={voz:/[XLTY]/.test(x.k)||(s.g||[]).some(g=>g.fala)?voz:0,susto:s.susto||0};
 if(s.k){const e={...s.e,k:s.k[0]+(s.k[1]-s.k[0])*u};p.e=e}
 if(s.claro){p.lz=1.25;p.ex=1.15}
 if(s.semsacos){const f0=s.faz;p.faz=(l,u,tl,t)=>{for(const k in l.sacos)l.sacos[k].visible=false}}else if(s.l=='padaria'){const no=J[x.k]?.[0]||1;p.faz=(l)=>{for(const k in l.sacos)l.sacos[k].visible=true;const ab=x.k=='i10'&&q.i==1;l.fone.visible=!ab}}
 // telefone fora do gancho na mão
 const h={a:0};const ln=t-x.ini,R=cl((t-x.ini)/(x.fim-x.ini));const j=J[x.k];if(j){h.a=1;h.noite=j[0];h.hora=s.hora??j[1];let hb=j[2];if(j[3]){const dt=(R-j[4])*(x.fim-x.ini);if(dt>=0){hb=j[3];const k=Math.exp(-dt*2.2);if(j[3]<j[2])h.cai=k;else h.sobe=k}}h.hab=hb}
 if(t<x.fim+.12&&t>=x.ini)h.leg=leg(x,t);const qm=QUEM[x.k[0]];if(qm&&/^[XLTY]\d/.test(x.k)){h.quem=qm;h.lc='#ffe9c2'}
 if(s.obj){const a=cl((tl-.3)/.35)*cl((q.b-t)/.3);h.obj={t:s.obj,a}}
 if(s.esc){const d=Math.min(3.6,(q.b-q.a)*.92),a0=(q.b-q.a)-d,z=tl-a0;if(z>0)h.esc={t:s.esc[0],o:[s.esc[1],s.esc[2]],k:s.esc[3],a:cl(z/.25)*cl((q.b-t)/.2),u:z/d}}
 if(s.tit){const z=t-(x.fim-1.4);if(z>0)h.tit={t:s.tit,a:cl(z/.3)*cl((q.b-t)/.3)};if(z>0)h.leg=null}
 if(s.insc&&R>.3)h.obj={t:'Inscreva-se no canal: agora ficou pessoal',a:cl((R-.3)*8)};
 let pr=0;if(t<.25)pr=1-t/.25;if(s.fim)pr=Math.max(pr,cl((u-.62)/.12));if(x.k=='i12')pr=Math.max(pr,1-cl(tl/1.1));if(s.fimc)pr=Math.max(pr,cl((t-(FIM-.8))/.7));if(s.fim)h.a=1-cl((u-.6)/.1);h.preto=pr;return{p,u,tl,st,h,x,q}}
