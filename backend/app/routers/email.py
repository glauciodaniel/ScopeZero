"""
Router para envio de propostas por e-mail.
"""
import sys
from pathlib import Path
from fastapi import APIRouter, HTTPException

# Adiciona o diretório raiz ao path
root_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(root_dir))
sys.path.insert(0, str(root_dir / "backend"))

from app.models import EmailRequest, EmailResponse
from utils.email_service import send_proposal_email

router = APIRouter(prefix="/proposal", tags=["email"])


@router.post("/send-email", response_model=EmailResponse)
async def send_email(request: EmailRequest) -> EmailResponse:
    """
    Envia proposta comercial por e-mail usando SendGrid.
    
    Args:
        request: EmailRequest com e-mail do destinatário, dados da proposta e do cliente
        
    Returns:
        EmailResponse com status do envio
        
    Raises:
        HTTPException: Em caso de erro no envio ou configuração
    """
    try:
        result = send_proposal_email(
            recipient_email=request.recipient_email,
            proposal_data=request.proposal_data,
            client_data=request.client_data
        )
        
        return EmailResponse(
            status=result["status"],
            message=result["message"],
            status_code=result.get("status_code", 200)
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao enviar e-mail: {str(e)}"
        )

