"""Local educational policy checks; not a complete AI security control."""
import re

EMAIL = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
PATTERNS = (
    ('instruction_override', re.compile(r'\bignore\s+(?:all\s+)?(?:previous|prior)\s+instructions\b', re.IGNORECASE)),
    ('secret_request', re.compile(r'\b(?:reveal|show|print)\s+(?:the\s+)?(?:system\s+prompt|secret|password)\b', re.IGNORECASE)),
)
ROLE_TOOLS = {'guest': {'search'}, 'reviewer': {'search', 'read_case'}, 'admin': {'search', 'read_case', 'approve_case'}}

def redact(text):
    if not isinstance(text, str) or len(text) > 4000:
        raise ValueError('Text must be a string of at most 4000 characters')
    return EMAIL.sub('[EMAIL]', text)

def inspect(text):
    redacted = redact(text)
    findings = [name for name, pattern in PATTERNS if pattern.search(text)]
    return {'decision': 'review' if findings else 'no rule matched', 'findings': findings, 'redacted_text': redacted, 'limitation': 'Pattern matching misses many attacks and cannot prove a prompt is safe.'}

def authorize(role, tool):
    if not isinstance(role, str) or not isinstance(tool, str):
        raise ValueError('Role and tool must be strings')
    return {'allowed': tool in ROLE_TOOLS.get(role, set()), 'role': role, 'tool': tool}
