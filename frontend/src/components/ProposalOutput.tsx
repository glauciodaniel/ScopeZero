import React from 'react';
import ReactMarkdown from 'react-markdown';
import { DiscoveryResponse, Tier } from '../services/api';
import './ProposalOutput.css';

interface ProposalOutputProps {
  result: DiscoveryResponse | null;
}

const tierNames: Record<Tier, string> = {
  light: 'Light',
  standard: 'Standard',
  enterprise: 'Enterprise',
};

function formatCurrency(value: number): string {
  return new Intl.NumberFormat('pt-BR', {
    style: 'currency',
    currency: 'BRL',
    minimumFractionDigits: 2,
  }).format(value);
}

export default function ProposalOutput({ result }: ProposalOutputProps) {
  if (!result) {
    return null;
  }

  return (
    <div className="proposal-output">
      <div className="proposal-summary">
        <h2>Resumo da Proposta</h2>
        <div className="summary-grid">
          <div className="summary-item">
            <label>Tier:</label>
            <span className={`tier-badge tier-${result.tier}`}>
              {tierNames[result.tier]}
            </span>
          </div>
          <div className="summary-item">
            <label>Investimento:</label>
            <span className="investment">
              {formatCurrency(result.min_investment)} - {formatCurrency(result.max_investment)}
            </span>
          </div>
          <div className="summary-item">
            <label>Prazo Estimado:</label>
            <span className="weeks">
              {result.estimated_weeks} semana{result.estimated_weeks !== 1 ? 's' : ''}
            </span>
          </div>
        </div>
      </div>

      <div className="justification">
        <h3>Justificativa</h3>
        <ReactMarkdown>{result.justification}</ReactMarkdown>
      </div>

      <div className="proposal-text">
        <h3>Proposta Comercial Completa</h3>
        <div className="markdown-content">
          <ReactMarkdown>{result.proposal_text}</ReactMarkdown>
        </div>
      </div>
    </div>
  );
}

