const c={l:'caderno',c:[[.10,.50,.36],[.07,0,.0]],f:46,e:{pag:'nomes',esq:'regras',k:.30,escreve:1}};
const m=(p,r)=>({...c,faz:l=>{l.ma.position.set(...p);l.ma.rotation.set(...r);l.ma.scale.setScalar(.92)}});
export const V={
c1:m([.045,.035,.135],[.35,.15,.45]),
c2:m([.04,.06,.13],[.0,.0,.5]),
lia:{l:'padaria',c:[[.0,1.38,-.75],[0,1.02,1.05]],f:44,g:[{n:'lia',p:[0,0,.95],r:3.14,emo:'curioso',fala:1}],voz:.5,h:{leg:'Você também lembra, né?',quem:'LIA'}},
cida:{l:'cida',c:[[.1,1.62,1.35],[0,1.48,-1]],f:48,faz:l=>l.porta.folha.rotation.y=1.5,g:[{n:'oto',p:[.08,0,-.45],r:0,emo:'sono',fala:1}],voz:.4,m:[{n:'mao_solta',p:[.26,-.22,-.42],r:[.5,.3,0]}]},
};
