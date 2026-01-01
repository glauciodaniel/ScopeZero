"""
Serviço de envio de e-mails usando SendGrid.
"""
import os
import sys
import re
from pathlib import Path
from typing import Optional
from email.utils import formataddr

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

try:
    from sendgrid import SendGridAPIClient
    from sendgrid.helpers.mail import Mail, Email, Content
    SENDGRID_AVAILABLE = True
except ImportError:
    SENDGRID_AVAILABLE = False

from app.models import DiscoveryRequest, DiscoveryResponse, Tier


def send_proposal_email(
    recipient_email: str,
    proposal_data: DiscoveryResponse,
    client_data: DiscoveryRequest,
    from_email: Optional[str] = None
) -> dict:
    """
    Envia proposta comercial por e-mail usando SendGrid.
    
    Args:
        recipient_email: E-mail do destinatário
        proposal_data: Dados da proposta (DiscoveryResponse)
        client_data: Dados do cliente (DiscoveryRequest)
        from_email: E-mail remetente (opcional, usa variável de ambiente se não fornecido)
        
    Returns:
        Dict com status do envio
        
    Raises:
        ValueError: Se SendGrid não estiver configurado ou e-mail inválido
        Exception: Erros do SendGrid
    """
    # Validar e-mail
    if not _is_valid_email(recipient_email):
        raise ValueError(f"E-mail inválido: {recipient_email}")
    
    # Verificar se SendGrid está disponível
    api_key = os.getenv("SENDGRID_API_KEY")
    if not api_key or not SENDGRID_AVAILABLE:
        raise ValueError(
            "SendGrid não está configurado. Configure SENDGRID_API_KEY no arquivo .env"
        )
    
    # Obter e-mail remetente
    if not from_email:
        from_email = os.getenv("SENDGRID_FROM_EMAIL", "noreply@scopezero.com")
    
    if not _is_valid_email(from_email):
        raise ValueError(f"E-mail remetente inválido: {from_email}")
    
    # Converter markdown para HTML
    html_content = _markdown_to_html(proposal_data.proposal_text)
    
    # Criar template HTML completo
    html_body = _create_email_template(
        html_content,
        proposal_data,
        client_data
    )
    
    # Criar e-mail
    message = Mail(
        from_email=Email(from_email, "ScopeZero"),
        to_emails=recipient_email,
        subject=f"Proposta Comercial - Discovery: {client_data.client_name}",
        html_content=Content("text/html", html_body)
    )
    
    # Enviar via SendGrid
    try:
        sg = SendGridAPIClient(api_key)
        response = sg.send(message)
        
        return {
            "status": "success",
            "status_code": response.status_code,
            "message": "E-mail enviado com sucesso"
        }
    except Exception as e:
        raise Exception(f"Erro ao enviar e-mail via SendGrid: {str(e)}")


def _is_valid_email(email: str) -> bool:
    """Valida formato de e-mail."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def _markdown_to_html(markdown_text: str) -> str:
    """
    Converte markdown básico para HTML.
    Suporta: títulos, parágrafos, listas, negrito, itálico, código inline.
    """
    html = markdown_text
    
    # Converter títulos
    html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)
    
    # Converter negrito
    html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
    
    # Converter itálico
    html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)
    
    # Converter código inline
    html = re.sub(r'`(.+?)`', r'<code>\1</code>', html)
    
    # Converter listas não ordenadas
    lines = html.split('\n')
    in_list = False
    result_lines = []
    
    for line in lines:
        if re.match(r'^[-*] (.+)$', line):
            if not in_list:
                result_lines.append('<ul>')
                in_list = True
            content = re.sub(r'^[-*] (.+)$', r'\1', line)
            result_lines.append(f'<li>{content}</li>')
        elif re.match(r'^\d+\. (.+)$', line):
            if not in_list:
                result_lines.append('<ol>')
                in_list = True
            content = re.sub(r'^\d+\. (.+)$', r'\1', line)
            result_lines.append(f'<li>{content}</li>')
        else:
            if in_list:
                result_lines.append('</ul>' if '<ul>' in result_lines[-2] else '</ol>')
                in_list = False
            if line.strip() and not line.startswith('<'):
                result_lines.append(f'<p>{line}</p>')
            elif line.strip():
                result_lines.append(line)
    
    if in_list:
        result_lines.append('</ul>')
    
    html = '\n'.join(result_lines)
    
    # Converter separadores
    html = re.sub(r'^---$', r'<hr>', html, flags=re.MULTILINE)
    
    # Limpar parágrafos vazios
    html = re.sub(r'<p>\s*</p>', '', html)
    
    return html


def _create_email_template(
    proposal_html: str,
    proposal_data: DiscoveryResponse,
    client_data: DiscoveryRequest
) -> str:
    """
    Cria template HTML completo para o e-mail.
    """
    tier_names = {
        "light": "Light",
        "standard": "Standard",
        "enterprise": "Enterprise"
    }
    
    tier_colors = {
        "light": "#4CAF50",
        "standard": "#2196F3",
        "enterprise": "#FF9800"
    }
    
    def format_currency(value: float) -> str:
        return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    
    html_template = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Proposta Comercial - Discovery</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .email-container {{
            background-color: #ffffff;
            border-radius: 8px;
            padding: 40px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            border-bottom: 3px solid #2196F3;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            color: #2196F3;
            margin: 0;
            font-size: 28px;
        }}
        .summary {{
            background-color: #f8f9fa;
            border-left: 4px solid {tier_colors[proposal_data.tier]};
            padding: 20px;
            margin: 30px 0;
            border-radius: 4px;
        }}
        .summary h2 {{
            margin-top: 0;
            color: #333;
            font-size: 20px;
        }}
        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }}
        .summary-item {{
            display: flex;
            flex-direction: column;
        }}
        .summary-label {{
            font-weight: 600;
            color: #666;
            font-size: 14px;
            margin-bottom: 5px;
        }}
        .summary-value {{
            font-size: 18px;
            color: #333;
            font-weight: 500;
        }}
        .tier-badge {{
            display: inline-block;
            padding: 6px 12px;
            border-radius: 4px;
            color: white;
            font-weight: 600;
            font-size: 14px;
            background-color: {tier_colors[proposal_data.tier]};
        }}
        .proposal-content {{
            margin-top: 30px;
        }}
        .proposal-content h1 {{
            color: #2196F3;
            font-size: 24px;
            margin-top: 30px;
            margin-bottom: 15px;
        }}
        .proposal-content h2 {{
            color: #333;
            font-size: 20px;
            margin-top: 25px;
            margin-bottom: 12px;
        }}
        .proposal-content h3 {{
            color: #555;
            font-size: 18px;
            margin-top: 20px;
            margin-bottom: 10px;
        }}
        .proposal-content p {{
            margin: 10px 0;
            text-align: justify;
        }}
        .proposal-content ul, .proposal-content ol {{
            margin: 10px 0;
            padding-left: 30px;
        }}
        .proposal-content li {{
            margin: 5px 0;
        }}
        .proposal-content code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 14px;
        }}
        .proposal-content hr {{
            border: none;
            border-top: 2px solid #e0e0e0;
            margin: 30px 0;
        }}
        .footer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #e0e0e0;
            text-align: center;
            color: #666;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div class="email-container">
        <div class="header">
            <h1>ScopeZero</h1>
            <p style="color: #666; margin: 5px 0;">Proposta Comercial - Fase 0: Discovery</p>
        </div>
        
        <div class="summary">
            <h2>Resumo da Proposta</h2>
            <div class="summary-grid">
                <div class="summary-item">
                    <span class="summary-label">Cliente</span>
                    <span class="summary-value">{client_data.client_name}</span>
                </div>
                <div class="summary-item">
                    <span class="summary-label">Tier</span>
                    <span class="summary-value">
                        <span class="tier-badge">{tier_names[proposal_data.tier]}</span>
                    </span>
                </div>
                <div class="summary-item">
                    <span class="summary-label">Investimento</span>
                    <span class="summary-value">{format_currency(proposal_data.min_investment)} - {format_currency(proposal_data.max_investment)}</span>
                </div>
                <div class="summary-item">
                    <span class="summary-label">Prazo Estimado</span>
                    <span class="summary-value">{proposal_data.estimated_weeks} semana{'s' if proposal_data.estimated_weeks > 1 else ''}</span>
                </div>
            </div>
        </div>
        
        <div class="proposal-content">
            {proposal_html}
        </div>
        
        <div class="footer">
            <p>Esta proposta foi gerada automaticamente pelo sistema ScopeZero.</p>
            <p style="margin-top: 10px;">Para dúvidas, entre em contato com {client_data.contact_person} ({client_data.contact_role}).</p>
        </div>
    </div>
</body>
</html>
"""
    return html_template

