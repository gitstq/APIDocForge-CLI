"""
AI Enhancement Module for API Documentation
Provides intelligent description generation and optimization
Supports GLM-5.1, OpenAI, DeepSeek, and other LLM providers
"""

import json
import urllib.request
import urllib.error
from typing import Dict, Optional, Any


class AIEnhancer:
    """AI-powered documentation enhancement engine"""

    PROVIDERS = {
        "glm-5.1": {
            "url": "https://open.bigmodel.cn/api/paas/v4/chat/completions",
            "model": "glm-5.1"
        },
        "openai": {
            "url": "https://api.openai.com/v1/chat/completions",
            "model": "gpt-4o-mini"
        },
        "deepseek": {
            "url": "https://api.deepseek.com/v1/chat/completions",
            "model": "deepseek-chat"
        },
        "qwen": {
            "url": "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
            "model": "qwen-turbo"
        }
    }

    def __init__(self, api_key: Optional[str] = None, provider: str = "glm-5.1"):
        self.api_key = api_key
        self.provider = provider.lower()
        self.config = self.PROVIDERS.get(self.provider, self.PROVIDERS["glm-5.1"])

    def _call_api(self, messages: list, temperature: float = 0.3) -> Optional[str]:
        """Make API call to LLM provider"""
        if not self.api_key:
            return None

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }

        payload = {
            "model": self.config["model"],
            "messages": messages,
            "temperature": temperature,
            "max_tokens": 500
        }

        try:
            req = urllib.request.Request(
                self.config["url"],
                data=json.dumps(payload).encode('utf-8'),
                headers=headers,
                method="POST"
            )

            with urllib.request.urlopen(req, timeout=30) as response:
                data = json.loads(response.read().decode('utf-8'))
                if 'choices' in data and len(data['choices']) > 0:
                    return data['choices'][0]['message']['content']
        except Exception:
            pass

        return None

    def enhance_endpoint_description(self, method: str, path: str, summary: str) -> str:
        """Generate enhanced description for an API endpoint"""
        if not self.api_key:
            return self._local_enhance(method, path, summary)

        prompt = f"""Generate a concise, professional API endpoint description (2-3 sentences) in English.

Method: {method}
Path: {path}
Summary: {summary}

Rules:
- Describe what this endpoint does
- Mention key use cases
- Keep it technical and precise
- Maximum 200 characters

Description:"""

        messages = [{"role": "user", "content": prompt}]
        result = self._call_api(messages)

        if result:
            return result.strip()
        return self._local_enhance(method, path, summary)

    def enhance_parameter_description(self, param_name: str, param_type: str, endpoint_path: str) -> str:
        """Generate enhanced parameter description"""
        if not self.api_key:
            return self._local_param_enhance(param_name, param_type)

        prompt = f"""Generate a brief parameter description (5-10 words) in English.

Parameter: {param_name}
Type: {param_type}
Endpoint: {endpoint_path}

Description:"""

        messages = [{"role": "user", "content": prompt}]
        result = self._call_api(messages, temperature=0.2)

        if result:
            return result.strip()
        return self._local_param_enhance(param_name, param_type)

    def _local_enhance(self, method: str, path: str, summary: str) -> str:
        """Local rule-based description enhancement (no API key needed)"""
        if summary and len(summary) > 10:
            return summary

        # Generate based on method and path patterns
        action_map = {
            "GET": "Retrieves",
            "POST": "Creates",
            "PUT": "Updates",
            "DELETE": "Deletes",
            "PATCH": "Partially updates"
        }

        action = action_map.get(method, "Processes")

        # Extract resource name from path
        parts = [p for p in path.split('/') if p and not p.startswith('{')]
        resource = parts[-1] if parts else "resource"
        resource = resource.replace('-', ' ').replace('_', ' ').title()

        descriptions = {
            "GET": f"Retrieves {resource} data. Supports filtering and pagination for large datasets.",
            "POST": f"Creates a new {resource}. Validates input data and returns the created entity.",
            "PUT": f"Updates an existing {resource}. Replaces all fields with the provided data.",
            "DELETE": f"Deletes a {resource}. This action is permanent and cannot be undone.",
            "PATCH": f"Partially updates a {resource}. Only modifies the specified fields."
        }

        return descriptions.get(method, f"{action} {resource}.")

    def _local_param_enhance(self, param_name: str, param_type: str) -> str:
        """Local rule-based parameter description"""
        common_params = {
            "id": "Unique identifier",
            "user_id": "User unique identifier",
            "page": "Page number for pagination",
            "limit": "Number of items per page",
            "offset": "Offset for pagination",
            "search": "Search query string",
            "sort": "Sort field and direction",
            "filter": "Filter criteria",
            "token": "Authentication token",
            "api_key": "API access key",
        }

        if param_name in common_params:
            return common_params[param_name]

        # Generate from name
        words = param_name.replace('_', ' ').replace('-', ' ').split()
        readable = ' '.join(words).title()

        type_hints = {
            "string": f"{readable} as text",
            "integer": f"{readable} as whole number",
            "number": f"{readable} as numeric value",
            "boolean": f"{readable} flag (true/false)",
            "array": f"List of {readable}",
            "object": f"{readable} details"
        }

        return type_hints.get(param_type, f"{readable}")

    def suggest_tags(self, path: str, summary: str) -> list:
        """Suggest API tags based on path and summary"""
        path_lower = path.lower()
        summary_lower = summary.lower()
        combined = path_lower + " " + summary_lower

        tag_keywords = {
            "User": ["user", "account", "profile", "auth", "login", "register"],
            "Content": ["post", "article", "blog", "content", "media", "file"],
            "Data": ["data", "record", "entry", "item", "entity"],
            "Admin": ["admin", "manage", "config", "setting", "system"],
            "Analytics": ["stat", "metric", "analytic", "report", "dashboard"],
            "Notification": ["notification", "alert", "message", "email", "push"],
            "Search": ["search", "query", "find", "filter", "lookup"],
            "Payment": ["payment", "billing", "invoice", "subscription", "price"],
        }

        suggested = []
        for tag, keywords in tag_keywords.items():
            if any(kw in combined for kw in keywords):
                suggested.append(tag)

        if not suggested:
            # Extract from first path segment
            parts = [p for p in path.split('/') if p and not p.startswith('{')]
            if parts:
                suggested.append(parts[0].replace('-', ' ').replace('_', ' ').title())
            else:
                suggested.append("General")

        return suggested[:3]

    def detect_auth_requirement(self, comment: str, path: str) -> bool:
        """Detect if endpoint requires authentication"""
        auth_keywords = ["auth", "token", "login", "protected", "secure", "permission"]
        combined = (comment + " " + path).lower()
        return any(kw in combined for kw in auth_keywords)
