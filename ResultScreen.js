import React, { useCallback, useEffect, useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  ActivityIndicator,
} from 'react-native';
import { buscarNoticias } from '../servicos/newsApi';
import ResultCard from '../componentes/ResultCard';

export default function ResultScreen({ route }) {
  const noticia = route?.params?.noticia || '';
  const [artigos, setArtigos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [erro, setErro] = useState('');

  const carregar = useCallback(async () => {
    setLoading(true);
    setErro('');
    setArtigos([]);

    try {
      const resultado = await buscarNoticias(noticia);
      setArtigos(resultado);
    } catch (error) {
      console.error('Falha ao buscar notícias:', error);
      setErro(error?.message || 'Não foi possível carregar as notícias. Tente novamente.');
    } finally {
      setLoading(false);
    }
  }, [noticia]);

  useEffect(() => {
    carregar();
  }, [carregar]);

  if (loading) {
    return (
      <View style={[styles.container, styles.centralizado]}>
        <ActivityIndicator size="large" color="#2563EB" />
        <Text style={styles.textoLoading}>Pesquisando notícias...</Text>
        <Text style={styles.textoAjuda}>Isso pode levar alguns segundos.</Text>
      </View>
    );
  }

  if (erro) {
    return (
      <ScrollView contentContainerStyle={styles.container}>
        <Text style={styles.titulo}>Não foi possível buscar notícias</Text>
        <Text style={styles.pesquisa}>Pesquisa: {noticia}</Text>
        <View style={styles.caixaErro}>
          <Text style={styles.textoErro}>{erro}</Text>
        </View>
        <Text style={styles.textoAjuda}>
          Confira sua conexão e se a chave da GNews está válida. Se estiver usando o Preview Web do Snack,
          o plano gratuito da GNews pode bloquear a chamada por CORS; teste no celular pelo Expo Go ou use um backend.
        </Text>
        <TouchableOpacity style={styles.botao} onPress={carregar}>
          <Text style={styles.textoBotao}>Tentar novamente</Text>
        </TouchableOpacity>
      </ScrollView>
    );
  }

  const fontesEncontradas = new Set(artigos.map(a => a.source.name.toLowerCase()).filter(Boolean)).size;

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.titulo}>Resultado</Text>
      <Text style={styles.pesquisa}>{noticia}</Text>
      <Text style={styles.subtitulo}>Notícias encontradas: {artigos.length}</Text>
      <Text style={[styles.credibilidade, { color: '#17488C' }]}>
        Fontes distintas identificadas: {fontesEncontradas}
      </Text>
      <Text style={styles.fontesInfo}>
        Resultado inconclusivo. Compare o conteúdo e a data de cada matéria. A quantidade de fontes não comprova a notícia.
      </Text>

      {artigos.length === 0 ? (
        <View style={styles.semResultados}>
          <Text style={styles.textoSemResultados}>Nenhuma notícia encontrada.</Text>
          <Text style={styles.textoAjuda}>Tente pesquisar com palavras-chave mais curtas ou gerais.</Text>
          <TouchableOpacity style={styles.botao} onPress={carregar}>
            <Text style={styles.textoBotao}>Pesquisar novamente</Text>
          </TouchableOpacity>
        </View>
      ) : (
        artigos.map((item, index) => (
          <ResultCard key={item.url || String(index)} artigo={item} />
        ))
      )}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flexGrow: 1,
    padding: 20,
    backgroundColor: '#F5F7FA',
  },
  centralizado: {
    justifyContent: 'center',
    alignItems: 'center',
  },
  titulo: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#1E293B',
    marginBottom: 8,
  },
  pesquisa: {
    color: '#475569',
    marginVertical: 12,
  },
  subtitulo: {
    fontSize: 18,
    color: '#1E293B',
    marginBottom: 16,
  },
  credibilidade: {
    fontSize: 19,
    fontWeight: 'bold',
    marginBottom: 12,
  },
  fontesInfo: {
    color: '#475569',
    marginBottom: 18,
  },
  semResultados: {
    marginTop: 20,
    alignItems: 'center',
  },
  textoSemResultados: {
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 10,
    color: '#1E293B',
  },
  textoLoading: {
    marginTop: 14,
    color: '#334155',
    fontSize: 16,
    fontWeight: '600',
  },
  textoAjuda: {
    marginTop: 10,
    color: '#64748B',
    textAlign: 'center',
    lineHeight: 20,
  },
  caixaErro: {
    backgroundColor: '#FEE2E2',
    borderRadius: 10,
    padding: 14,
    marginTop: 14,
  },
  textoErro: {
    color: '#991B1B',
    lineHeight: 20,
  },
  botao: {
    backgroundColor: '#2563EB',
    borderRadius: 10,
    paddingVertical: 13,
    paddingHorizontal: 20,
    marginTop: 18,
    alignSelf: 'center',
  },
  textoBotao: {
    color: '#FFFFFF',
    fontWeight: 'bold',
  },
});
