import {createServer} from 'node:http';
import {pathToFileURL} from 'node:url';

export function criarServidor({chave=process.env.GNEWS_KEY, consultar=fetch}={}) {
  return createServer(async (req,res)=>{
    const enviar=(status,dados)=>{
      res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store'});
      res.end(JSON.stringify(dados));
    };
    try {
      const url=new URL(req.url,'http://localhost');
      if(req.method!=='GET') return enviar(405,{error:'Use GET.'});
      if(url.pathname!=='/api/noticias') return enviar(404,{error:'Rota inexistente.'});
      const q=url.searchParams.get('q')?.trim();
      if(!q || q.length>200) return enviar(400,{error:'Informe de 1 a 200 caracteres.'});
      if(!chave) return enviar(503,{error:'Provedor de notícias não configurado.'});
      const params=new URLSearchParams({q,lang:'pt',max:'10',apikey:chave});
      const resp=await consultar('https://gnews.io/api/v4/search?'+params,{signal:AbortSignal.timeout(9000),redirect:'error'});
      if(resp.status===429) return enviar(429,{error:'Limite de consultas atingido. Tente mais tarde.'});
      if(!resp.ok) throw Error();
      const {articles}=await resp.json();
      if(!Array.isArray(articles)) throw Error();
      const unicos=new Map();
      for(const a of articles){
        if(typeof a?.title!=='string'||!a.title.trim())continue;
        let link;
        try{link=new URL(a.url)}catch{continue}
        if(link.protocol!=='https:'||link.username||link.password)continue;
        link.hash='';
        const texto=v=>typeof v==='string'?v:'';
        unicos.set(link.href,{url:link.href,title:a.title,description:texto(a.description),publishedAt:texto(a.publishedAt),source:{name:texto(a.source?.name)||link.hostname}});
      }
      enviar(200,{articles:[...unicos.values()]});
    }catch{enviar(502,{error:'Não foi possível consultar o provedor.'})}
  });
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href)
  criarServidor().listen(Number(process.env.PORT||3000),process.env.HOST||'127.0.0.1');
