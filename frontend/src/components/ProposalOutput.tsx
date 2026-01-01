import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import { DiscoveryResponse, DiscoveryRequest, Tier, sendProposalEmail } from '../services/api';
import './ProposalOutput.css';

interface ProposalOutputProps {
  result: DiscoveryResponse | null;
  clientData: DiscoveryRequest;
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

export default function ProposalOutput({ result, clientData }: ProposalOutputProps) {
  const [email, setEmail] = useState('');
  const [isSending, setIsSending] = useState(false);
  const [emailStatus, setEmailStatus] = useState<{ type: 'success' | 'error' | null; message: string }>({ type: null, message: '' });

  if (!result) {
    return null;
  }

  const validateEmail = (email: string): boolean => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
  };

  const handleSendEmail = async () => {
    if (!email.trim()) {
      setEmailStatus({ type: 'error', message: 'Por favor, informe o e-mail do destinatário' });
      return;
    }

    if (!validateEmail(email)) {
      setEmailStatus({ type: 'error', message: 'Por favor, informe um e-mail válido' });
      return;
    }

    setIsSending(true);
    setEmailStatus({ type: null, message: '' });

    try {
      const response = await sendProposalEmail({
        recipient_email: email,
        proposal_data: result,
        client_data: clientData,
      });

      if (response.status === 'success') {
        setEmailStatus({ type: 'success', message: 'E-mail enviado com sucesso!' });
        setEmail('');
      } else {
        setEmailStatus({ type: 'error', message: response.message || 'Erro ao enviar e-mail' });
      }
    } catch (err) {
      setEmailStatus({
        type: 'error',
        message: err instanceof Error ? err.message : 'Erro desconhecido ao enviar e-mail'
      });
    } finally {
      setIsSending(false);
    }
  };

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

      <div className="email-section">
        <h3>Enviar Proposta por E-mail</h3>
        <div className="email-form">
          <input
            type="email"
            className="email-input"
            placeholder="E-mail do destinatário"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            disabled={isSending}
          />
          <button
            className="send-email-button"
            onClick={handleSendEmail}
            disabled={isSending || !email.trim()}
          >
            {isSending ? 'Enviando...' : 'Enviar por E-mail'}
          </button>
        </div>
        {emailStatus.type && (
          <div className={`email-status email-status-${emailStatus.type}`}>
            {emailStatus.message}
          </div>
        )}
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

