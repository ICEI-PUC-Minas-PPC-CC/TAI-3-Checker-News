import {test} from 'node:test';
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {criarServidor} from './servidor.mjs';
import {buscarNoticias} from './newsApi.js';

const artigo={title:'Exemplo',url:'https://example.org/materia',source:{name:'Jornal'}};
const resposta=articles=>Response.json({articles});
for(const [nome,q,status,retorno] of [
 ['vazio',' ',400],['excesso','x'.repeat(201),400],['sem chave','teste',503],
 ['cota','teste',429,()=>new Response('',{status:429})],
 ['falha','teste',502,()=>{throw Error('privado')}],
 ['formato','teste',502,()=>Response.json({})],
 ['vazio legítimo','teste',200,()=>resposta([])],
 ['normalização','água & luz',200,()=>resposta([artigo,{...artigo,url:artigo.url+'#top'},{...artigo,url:'javascript:void(0)'},null])]
]){
 test(nome,async t=>{
   const server=criarServidor({chave:status===503?'':'privado',consultar:url=>{
     assert.equal(new URL(url).searchParams.get('q'),q);
     return retorno();
   }});
   server.listen(0,'127.0.0.1');
   await once(server,'listening');
   t.after(()=>server.close());
   const base='http://127.0.0.1:'+server.address().port;
   const r=await fetch(base+'/api/noticias?q='+encodeURIComponent(q));
   assert.equal(r.status,status);
   const json=await r.json();
   assert.ok(!JSON.stringify(json).includes('privado'));
   if(status===200){
     const lista=await buscarNoticias(q,base);
     assert.equal(lista.length,nome==='normalização'?1:0);
   } else await assert.rejects(buscarNoticias(q,base));
 });
}
