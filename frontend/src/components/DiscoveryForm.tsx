import React, { useState } from 'react';
import { DiscoveryRequest, CompanySize } from '../services/api';
import './DiscoveryForm.css';

interface DiscoveryFormProps {
  onSubmit: (data: DiscoveryRequest) => void;
  isLoading: boolean;
}

export default function DiscoveryForm({ onSubmit, isLoading }: DiscoveryFormProps) {
  const [formData, setFormData] = useState<DiscoveryRequest>({
    client_name: '',
    client_segment: '',
    company_size: 'media',
    regulation_level: 3,
    strategic_importance: 3,
    scope_breadth: 3,
    urgency: 3,
    ai_maturity: 3,
    initial_idea: '',
    contact_person: '',
    contact_role: '',
  });

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>
  ) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: name === 'company_size' ? value : 
               ['regulation_level', 'strategic_importance', 'scope_breadth', 'urgency', 'ai_maturity'].includes(name)
               ? parseInt(value, 10) : value,
    }));
  };

  const handleSliderChange = (name: string, value: number) => {
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form className="discovery-form" onSubmit={handleSubmit}>
      <h2>Dados do Cliente</h2>
      
      <div className="form-group">
        <label htmlFor="client_name">Nome do Cliente *</label>
        <input
          type="text"
          id="client_name"
          name="client_name"
          value={formData.client_name}
          onChange={handleChange}
          required
          placeholder="Ex: Empresa XYZ"
        />
      </div>

      <div className="form-group">
        <label htmlFor="client_segment">Segmento *</label>
        <input
          type="text"
          id="client_segment"
          name="client_segment"
          value={formData.client_segment}
          onChange={handleChange}
          required
          placeholder="Ex: Varejo, Saúde, Financeiro"
        />
      </div>

      <div className="form-group">
        <label htmlFor="company_size">Tamanho da Empresa *</label>
        <select
          id="company_size"
          name="company_size"
          value={formData.company_size}
          onChange={handleChange}
          required
        >
          <option value="pequena">Pequena</option>
          <option value="media">Média</option>
          <option value="grande">Grande</option>
          <option value="enterprise_regulada">Enterprise Regulada</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="contact_person">Pessoa de Contato *</label>
        <input
          type="text"
          id="contact_person"
          name="contact_person"
          value={formData.contact_person}
          onChange={handleChange}
          required
          placeholder="Ex: João Silva"
        />
      </div>

      <div className="form-group">
        <label htmlFor="contact_role">Cargo *</label>
        <input
          type="text"
          id="contact_role"
          name="contact_role"
          value={formData.contact_role}
          onChange={handleChange}
          required
          placeholder="Ex: CTO, Gerente de Inovação"
        />
      </div>

      <h2>Informações do Projeto</h2>

      <div className="form-group">
        <label htmlFor="initial_idea">Ideia Inicial do Projeto *</label>
        <textarea
          id="initial_idea"
          name="initial_idea"
          value={formData.initial_idea}
          onChange={handleChange}
          required
          rows={4}
          placeholder="Descreva brevemente a ideia inicial do projeto de IA..."
        />
      </div>

      <h2>Parâmetros de Avaliação</h2>
      <p className="form-description">
        Avalie cada parâmetro usando a escala de 1 a 5, onde 1 é o mais baixo e 5 é o mais alto.
      </p>

      <div className="slider-group">
        <label htmlFor="regulation_level">
          Nível de Regulação: {formData.regulation_level}
        </label>
        <input
          type="range"
          id="regulation_level"
          name="regulation_level"
          min="1"
          max="5"
          value={formData.regulation_level}
          onChange={(e) => handleSliderChange('regulation_level', parseInt(e.target.value, 10))}
          className="slider"
        />
        <div className="slider-labels">
          <span>1 - Baixo</span>
          <span>5 - Muito Alto</span>
        </div>
      </div>

      <div className="slider-group">
        <label htmlFor="strategic_importance">
          Importância Estratégica: {formData.strategic_importance}
        </label>
        <input
          type="range"
          id="strategic_importance"
          name="strategic_importance"
          min="1"
          max="5"
          value={formData.strategic_importance}
          onChange={(e) => handleSliderChange('strategic_importance', parseInt(e.target.value, 10))}
          className="slider"
        />
        <div className="slider-labels">
          <span>1 - Baixo</span>
          <span>5 - Muito Alto</span>
        </div>
      </div>

      <div className="slider-group">
        <label htmlFor="scope_breadth">
          Amplitude do Escopo: {formData.scope_breadth}
        </label>
        <input
          type="range"
          id="scope_breadth"
          name="scope_breadth"
          min="1"
          max="5"
          value={formData.scope_breadth}
          onChange={(e) => handleSliderChange('scope_breadth', parseInt(e.target.value, 10))}
          className="slider"
        />
        <div className="slider-labels">
          <span>1 - Baixo</span>
          <span>5 - Muito Alto</span>
        </div>
      </div>

      <div className="slider-group">
        <label htmlFor="urgency">
          Urgência: {formData.urgency}
        </label>
        <input
          type="range"
          id="urgency"
          name="urgency"
          min="1"
          max="5"
          value={formData.urgency}
          onChange={(e) => handleSliderChange('urgency', parseInt(e.target.value, 10))}
          className="slider"
        />
        <div className="slider-labels">
          <span>1 - Baixo</span>
          <span>5 - Muito Alto</span>
        </div>
      </div>

      <div className="slider-group">
        <label htmlFor="ai_maturity">
          Maturidade em IA: {formData.ai_maturity}
        </label>
        <input
          type="range"
          id="ai_maturity"
          name="ai_maturity"
          min="1"
          max="5"
          value={formData.ai_maturity}
          onChange={(e) => handleSliderChange('ai_maturity', parseInt(e.target.value, 10))}
          className="slider"
        />
        <div className="slider-labels">
          <span>1 - Baixo</span>
          <span>5 - Muito Alto</span>
        </div>
      </div>

      <button type="submit" className="submit-button" disabled={isLoading}>
        {isLoading ? 'Gerando Proposta...' : 'Gerar Proposta de Discovery'}
      </button>
    </form>
  );
}

