export type CompanySize = "pequena" | "media" | "grande" | "enterprise_regulada";
export type Tier = "light" | "standard" | "enterprise";

export interface DiscoveryRequest {
  client_name: string;
  client_segment: string;
  company_size: CompanySize;
  regulation_level: number;
  strategic_importance: number;
  scope_breadth: number;
  urgency: number;
  ai_maturity: number;
  initial_idea: string;
  contact_person: string;
  contact_role: string;
}

export interface DiscoveryResponse {
  tier: Tier;
  min_investment: number;
  max_investment: number;
  estimated_weeks: number;
  justification: string;
  proposal_text: string;
}

const API_BASE_URL = "http://localhost:8000";

export async function generateDiscoveryProposal(
  data: DiscoveryRequest
): Promise<DiscoveryResponse> {
  try {
    const response = await fetch(`${API_BASE_URL}/proposal/discovery`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: response.statusText }));
      throw new Error(errorData.detail || `Erro HTTP: ${response.status}`);
    }

    const result: DiscoveryResponse = await response.json();
    return result;
  } catch (error) {
    if (error instanceof Error) {
      throw new Error(`Erro ao gerar proposta: ${error.message}`);
    }
    throw new Error("Erro desconhecido ao gerar proposta");
  }
}

