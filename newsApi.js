const BACKEND_URL = process.env.EXPO_PUBLIC_BACKEND_URL || 'https://backend-checker-news-1.onrender.com';

export async function buscarNoticias(termo, base = BACKEND_URL) {
  const consulta = String(termo || '').trim();
  if (!consulta || consulta.length > 200) throw new Error('Informe de 1 a 200 caracteres.');
  const controle = new AbortController();
  const timer = setTimeout(() => controle.abort(), 15000);
  try {
    const resposta = await fetch(base.replace(/\/$/, '') + '/api/noticias?q=' + encodeURIComponent(consulta), { signal: controle.signal });
    if (!resposta.ok) throw new Error(resposta.status === 429 ? 'Limite atingido. Tente mais tarde.' : 'Busca indisponível. Tente novamente.');
    const dados = await resposta.json();
    if (!Array.isArray(dados?.articles)) throw new Error('Resposta inválida.');
    const validos = new Map();
    for (const a of dados.articles) {
      if (typeof a?.title !== 'string' || typeof a.url !== 'string' || !/^https:\/\/[^/\s@]+(?:\/|$)/i.test(a.url)) continue;
      const url = a.url.split('#')[0];
      const texto = v => typeof v === 'string' ? v : '';
      validos.set(url, {url, title:a.title, description:texto(a.description), publishedAt:texto(a.publishedAt), source:{name:texto(a.source?.name).trim()}});
    }
    return [...validos.values()];
  } catch (erro) {
    if (controle.signal.aborted) throw new Error('A busca demorou demais. Tente novamente.');
    throw erro;
  } finally {
    clearTimeout(timer);
  }
}
