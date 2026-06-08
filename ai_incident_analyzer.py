# AI Incident Analyzer
# Built by Deepshikha Balliyan

import json
import os
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def analyze_incident(log_text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """You are a senior performance engineer.
Analyze the given error log and respond in valid JSON only.
No extra text, just JSON with this exact structure:
{
    "issue": "short issue name",
    "severity": "LOW or MEDIUM or HIGH or CRITICAL",
    "root_cause": "one line explanation",
    "actions": ["action1", "action2", "action3"],
    "estimated_fix_time": "e.g. 30 mins or 2 hours"
}"""
            },
            {
                "role": "user",
                "content": f"Analyze this log:\n{log_text}"
            }
        ]
    )

    raw = response.choices[0].message.content
    
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = {"error": "AI returned invalid JSON", "raw": raw}
    
    return parsed


# Test 1 — Memory Error
log1 = """
ERROR 2024-01-15 14:23:45 - Service: payment-service
java.lang.OutOfMemoryError: Java heap space
    at java.util.Arrays.copyOf(Arrays.java:3210)
    at com.payment.OrderProcessor.processOrders(OrderProcessor.java:142)
Pod: payment-pod-7d9f8b-xk2p9
Namespace: production
Memory Usage: 98%
CPU Usage: 45%
"""

# Test 2 — Timeout Error
log2 = """
WARN 2024-01-15 15:45:12 - Service: api-gateway
Request timeout after 30000ms
Endpoint: /api/v1/orders
Response time p99: 28000ms
Response time p50: 450ms
Database connection pool: 98/100 connections used
Active threads: 245/250
Host: api-gateway-prod-1
"""

def print_result(result):
    print("Issue:", result["issue"])
    print("Severity:", result["severity"])
    print("Root Cause:", result["root_cause"])
    print("Fix Time:", result["estimated_fix_time"])
    print("\nActions to take:")
    for action in result["actions"]:
        print("-", action)
    print("="*50)

# Run tests
print("TEST 1 - Memory Error")
print("="*50)
print_result(analyze_incident(log1))

print("TEST 2 - Timeout Error")
print("="*50)
print_result(analyze_incident(log2))
