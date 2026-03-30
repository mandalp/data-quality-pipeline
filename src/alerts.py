"""
Módulo de alertas para notificações de falhas no pipeline
"""

import logging
from datetime import datetime


def alert_on_failure(results: dict, pipeline_name: str = "pipeline"):
    """
    Envia alerta se as validações falharem
    
    Args:
        results: Resultados das validações Great Expectations
        pipeline_name: Nome do pipeline para identificação
    """
    if not results.get("success", False):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Log de erro
        logging.error(f"""
🚨 FALHA NO PIPELINE: {pipeline_name}
📅 Timestamp: {timestamp}
❌ Expectations falhadas: {results['statistics']['unsuccessful_expectations']}
✅ Expectations passadas: {results['statistics']['successful_expectations']}
📊 Total de expectativas: {results['statistics']['total_expectations']}

Detalhes das falhas:
{_format_failed_expectations(results)}
        """)
        
        # Aqui poderíamos integrar com Slack, email, etc.
        print(f"⚠️  Alerta enviado para pipeline '{pipeline_name}'")
    else:
        print(f"✅ Pipeline '{pipeline_name}' executado com sucesso")


def _format_failed_expectations(results: dict) -> str:
    """
    Formata as expectativas falhadas para exibição
    
    Args:
        results: Resultados das validações
        
    Returns:
        String formatada com detalhes das falhas
    """
    failed_expectations = []
    
    for result in results.get("results", []):
        if not result.get("success", False):
            expectation_type = result.get("expectation_config", {}).get("expectation_type", "Unknown")
            column = result.get("expectation_config", {}).get("kwargs", {}).get("column", "N/A")
            
            failed_expectations.append(
                f"  • {expectation_type} (coluna: {column})"
            )
    
    return "\n".join(failed_expectations) if failed_expectations else "  Nenhuma falha detalhada disponível"


def send_email_alert(to_email: str, subject: str, message: str):
    """
    Envia alerta por email (placeholder para implementação futura)
    
    Args:
        to_email: Email do destinatário
        subject: Assunto do email
        message: Corpo da mensagem
    """
    # Placeholder para implementação de envio de email
    # Exemplo usando smtplib ou serviço como SendGrid
    print(f"📧 Email alert (placeholder): {to_email} - {subject}")


def send_slack_alert(webhook_url: str, message: str):
    """
    Envia alerta para Slack (placeholder para implementação futura)
    
    Args:
        webhook_url: URL do webhook do Slack
        message: Mensagem para enviar
    """
    # Placeholder para implementação de webhook Slack
    # Exemplo usando requests.post(webhook_url, json={"text": message})
    print(f"💬 Slack alert (placeholder): {message[:50]}...")


def log_pipeline_metrics(metrics: dict):
    """
    Registra métricas do pipeline para monitoramento
    
    Args:
        metrics: Dicionário com métricas da execução
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    logging.info(f"""
📊 MÉTRICAS DO PIPELINE
📅 Timestamp: {timestamp}
🔗 Fonte: {metrics.get('source', 'N/A')}
📈 Linhas processadas: {metrics.get('rows_loaded', 0)}
✅ Expectations passadas: {metrics.get('expectations_passed', 0)}
❌ Expectations falhadas: {metrics.get('expectations_failed', 0)}
⏱️  Duração: {metrics.get('duration_seconds', 0)}s
🎯 Status: {metrics.get('status', 'unknown')}
    """)
