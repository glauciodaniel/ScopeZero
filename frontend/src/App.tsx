import React, { useState } from 'react';
import DiscoveryForm from './components/DiscoveryForm';
import ProposalOutput from './components/ProposalOutput';
import { generateDiscoveryProposal, DiscoveryRequest, DiscoveryResponse } from './services/api';
import './App.css';

function App() {
  const [result, setResult] = useState<DiscoveryResponse | null>(null);
  const [clientData, setClientData] = useState<DiscoveryRequest | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (data: DiscoveryRequest) => {
    setIsLoading(true);
    setError(null);
    setResult(null);
    setClientData(data);

    try {
      const response = await generateDiscoveryProposal(data);
      setResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido ao gerar proposta');
      console.error('Erro ao gerar proposta:', err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>ScopeZero</h1>
        <p>Gerador de Propostas Comerciais - Fase 0: Discovery</p>
      </header>

      <main className="app-main">
        <DiscoveryForm onSubmit={handleSubmit} isLoading={isLoading} />

        {error && (
          <div className="error-message">
            <h3>Erro</h3>
            <p>{error}</p>
          </div>
        )}

        {result && clientData && <ProposalOutput result={result} clientData={clientData} />}
      </main>

      <footer className="app-footer">
        <p>ScopeZero - Sistema de Geração de Propostas de Discovery</p>
      </footer>
    </div>
  );
}

export default App;

