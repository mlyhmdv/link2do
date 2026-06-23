import logging

import requests
from django.conf import settings
from rest_framework.exceptions import APIException

logger = logging.getLogger(__name__)

N8N_TIMEOUT_SECONDS = 35

REQUIRED_DATA_FIELDS = ('name', 'category', 'urgency', 'deadline', 'timeLeftLabel', 'notes')


class N8nAnalyzerError(APIException):
    status_code = 502
    default_detail = 'Analysis service unavailable.'
    default_code = 'n8n_unavailable'


class N8nAnalyzerTimeout(APIException):
    status_code = 504
    default_detail = 'Analysis service timed out.'
    default_code = 'n8n_timeout'


def analyze_link_or_text(link_or_text: str) -> dict:
    webhook_url = settings.N8N_ANALYZE_WEBHOOK_URL
    if not webhook_url:
        raise N8nAnalyzerError('Analysis service is not configured.')

    headers = {'Content-Type': 'application/json'}
    if settings.N8N_WEBHOOK_SECRET:
        headers['X-Webhook-Secret'] = settings.N8N_WEBHOOK_SECRET

    try:
        response = requests.post(
            webhook_url,
            json={'linkOrText': link_or_text},
            headers=headers,
            timeout=N8N_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
    except requests.Timeout as exc:
        logger.exception('n8n webhook timed out after %ss', N8N_TIMEOUT_SECONDS)
        raise N8nAnalyzerTimeout('n8n analysis workflow timed out.') from exc
    except requests.RequestException as exc:
        logger.exception('n8n webhook failed: %s', exc)
        raise N8nAnalyzerError('Failed to reach n8n analysis workflow.') from exc

    try:
        payload = response.json()
    except ValueError as exc:
        raise N8nAnalyzerError('n8n returned an invalid JSON response.') from exc

    if not _is_valid_n8n_payload(payload):
        raise N8nAnalyzerError('n8n returned an invalid response structure.')

    return payload


def _is_valid_n8n_payload(payload: object) -> bool:
    if not isinstance(payload, dict):
        return False

    data = payload.get('data')
    if not isinstance(data, dict):
        return False

    for field in REQUIRED_DATA_FIELDS:
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            return False

    company = data.get('company')
    if company is not None and not isinstance(company, str):
        return False

    return True
