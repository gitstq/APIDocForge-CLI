"""
API Documentation Parser Module
Supports multiple comment styles and code structure analysis
"""

import re
import os
import json
from typing import Dict, List, Optional, Any


class EndpointInfo:
    """Represents an API endpoint"""
    def __init__(self):
        self.method: str = "GET"
        self.path: str = ""
        self.summary: str = ""
        self.description: str = ""
        self.parameters: List[Dict[str, Any]] = []
        self.responses: Dict[str, Any] = {}
        self.tags: List[str] = []
        self.deprecated: bool = False
        self.auth_required: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "method": self.method,
            "path": self.path,
            "summary": self.summary,
            "description": self.description,
            "parameters": self.parameters,
            "responses": self.responses,
            "tags": self.tags,
            "deprecated": self.deprecated,
            "auth_required": self.auth_required
        }


class APIDocParser:
    """Parse API documentation from source code comments"""

    # Supported HTTP methods
    HTTP_METHODS = {"GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"}

    # Comment patterns for different languages
    COMMENT_PATTERNS = {
        "python": {
            "docstring": r'"""(.*?)"""',
            "single": r'#\s*(.*)',
        },
        "javascript": {
            "block": r'/\*\*(.*?)\*/',
            "single": r'//\s*(.*)',
        },
        "typescript": {
            "block": r'/\*\*(.*?)\*/',
            "single": r'//\s*(.*)',
        },
        "java": {
            "block": r'/\*\*(.*?)\*/',
            "single": r'//\s*(.*)',
        },
        "go": {
            "block": r'/\*\*(.*?)\*/',
            "single": r'//\s*(.*)',
        },
        "rust": {
            "block": r'/\*\*(.*?)\*/',
            "single": r'//\s*(.*)',
        },
    }

    def __init__(self):
        self.endpoints: List[EndpointInfo] = []
        self.schemas: Dict[str, Dict[str, Any]] = {}

    def detect_language(self, file_path: str) -> str:
        """Detect programming language from file extension"""
        ext = os.path.splitext(file_path)[1].lower()
        mapping = {
            ".py": "python",
            ".js": "javascript",
            ".ts": "typescript",
            ".java": "java",
            ".go": "go",
            ".rs": "rust",
        }
        return mapping.get(ext, "python")

    def extract_docstring_comments(self, content: str, lang: str) -> List[str]:
        """Extract docstring/block comments from source code"""
        patterns = self.COMMENT_PATTERNS.get(lang, self.COMMENT_PATTERNS["python"])
        comments = []

        # Extract block/docstring comments
        if "docstring" in patterns:
            for match in re.finditer(patterns["docstring"], content, re.DOTALL):
                comments.append(match.group(1).strip())
        if "block" in patterns:
            for match in re.finditer(patterns["block"], content, re.DOTALL):
                comments.append(match.group(1).strip())

        return comments

    def parse_endpoint_from_comment(self, comment: str) -> Optional[EndpointInfo]:
        """Parse endpoint information from a comment block"""
        endpoint = EndpointInfo()

        # Extract @api or @endpoint annotation
        api_match = re.search(r'@api\s+(\w+)\s+([/\w\-:{}]+)', comment, re.IGNORECASE)
        if not api_match:
            api_match = re.search(r'@(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS)\s+([/\w\-:{}]+)', comment, re.IGNORECASE)

        if api_match:
            endpoint.method = api_match.group(1).upper()
            endpoint.path = api_match.group(2)
        else:
            # Try to infer from route decorators
            route_match = re.search(r'@.*route.*\(["\']([^"\']+)["\']', comment, re.IGNORECASE)
            if route_match:
                endpoint.path = route_match.group(1)
                method_match = re.search(r'methods=\[(.*?)\]', comment, re.IGNORECASE)
                if method_match:
                    methods = re.findall(r'["\'](\w+)["\']', method_match.group(1))
                    endpoint.method = methods[0].upper() if methods else "GET"
            else:
                return None

        # Extract summary (first line or @summary)
        summary_match = re.search(r'@summary\s+(.+)', comment, re.IGNORECASE)
        if summary_match:
            endpoint.summary = summary_match.group(1).strip()
        else:
            lines = comment.strip().split('\n')
            for line in lines:
                line = line.strip().lstrip('*').strip()
                if line and not line.startswith('@'):
                    endpoint.summary = line[:100]
                    break

        # Extract description
        desc_match = re.search(r'@description\s+(.+?)(?=\n\s*@|\Z)', comment, re.IGNORECASE | re.DOTALL)
        if desc_match:
            endpoint.description = desc_match.group(1).strip()
        else:
            endpoint.description = endpoint.summary

        # Extract parameters
        for param_match in re.finditer(r'@param\s+(?:\{([^}]+)\}\s+)?(\w+)\s*(?:\[(\w+)\])?\s*(.+)?', comment, re.IGNORECASE):
            param = {
                "name": param_match.group(2),
                "type": param_match.group(1) or "string",
                "required": param_match.group(3) != "optional",
                "description": param_match.group(4) or "",
                "in": "query"
            }
            endpoint.parameters.append(param)

        # Extract path parameters
        path_params = re.findall(r'\{(\w+)\}', endpoint.path)
        for pp in path_params:
            existing = next((p for p in endpoint.parameters if p["name"] == pp), None)
            if not existing:
                endpoint.parameters.append({
                    "name": pp,
                    "type": "string",
                    "required": True,
                    "description": f"Path parameter: {pp}",
                    "in": "path"
                })
            else:
                existing["in"] = "path"

        # Extract responses
        for resp_match in re.finditer(r'@response\s+(\d+)\s*(?:\{([^}]+)\})?\s*(.+)?', comment, re.IGNORECASE):
            code = resp_match.group(1)
            resp_type = resp_match.group(2) or "object"
            desc = resp_match.group(3) or ""
            endpoint.responses[code] = {
                "description": desc,
                "type": resp_type
            }

        if not endpoint.responses:
            endpoint.responses["200"] = {"description": "Success", "type": "object"}

        # Extract tags
        tag_match = re.search(r'@tags?\s+(.+)', comment, re.IGNORECASE)
        if tag_match:
            endpoint.tags = [t.strip() for t in tag_match.group(1).split(',')]

        # Check deprecated
        endpoint.deprecated = bool(re.search(r'@deprecated', comment, re.IGNORECASE))

        # Check auth
        endpoint.auth_required = bool(re.search(r'@auth(?:enticated)?', comment, re.IGNORECASE))

        return endpoint

    def parse_file(self, file_path: str) -> List[EndpointInfo]:
        """Parse a single source file for API endpoints"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except (IOError, UnicodeDecodeError):
            return []

        lang = self.detect_language(file_path)
        comments = self.extract_docstring_comments(content, lang)
        endpoints = []

        for comment in comments:
            endpoint = self.parse_endpoint_from_comment(comment)
            if endpoint:
                endpoints.append(endpoint)

        # Also try to find route decorators in code
        endpoints.extend(self._extract_routes_from_code(content, lang))

        return endpoints

    def _extract_routes_from_code(self, content: str, lang: str) -> List[EndpointInfo]:
        """Extract API routes from code decorators/patterns"""
        endpoints = []

        if lang == "python":
            # Flask/FastAPI/Django patterns
            patterns = [
                r'@app\.(route|get|post|put|delete|patch)\s*\(["\']([^"\']+)["\']',
                r'@router\.(route|get|post|put|delete|patch)\s*\(["\']([^"\']+)["\']',
                r'@api_view\s*\(\s*\[(.*?)\]\s*\)',
            ]
            for pattern in patterns:
                for match in re.finditer(pattern, content, re.IGNORECASE):
                    endpoint = EndpointInfo()
                    if match.lastindex >= 2:
                        method_or_path = match.group(1).lower()
                        if method_or_path in ["get", "post", "put", "delete", "patch"]:
                            endpoint.method = method_or_path.upper()
                            endpoint.path = match.group(2)
                        else:
                            endpoint.path = match.group(2)
                    else:
                        methods = re.findall(r'["\'](\w+)["\']', match.group(1))
                        endpoint.method = methods[0].upper() if methods else "GET"

                    # Find associated function docstring
                    func_start = match.end()
                    func_match = re.search(r'def\s+(\w+)\s*\([^)]*\):\s*(?:\'\'\'|\"\"\")(.*?)(?:\'\'\'|\"\"\")', content[func_start:func_start+2000], re.DOTALL)
                    if func_match:
                        endpoint.summary = func_match.group(2).strip().split('\n')[0][:100]

                    if endpoint.path:
                        endpoints.append(endpoint)

        elif lang in ["javascript", "typescript"]:
            # Express/NestJS/Fastify patterns
            patterns = [
                r'\.(get|post|put|delete|patch)\s*\(["\']([^"\']+)["\']',
                r'@(\w+)\s*\(["\']([^"\']+)["\']\)',
            ]
            for pattern in patterns:
                for match in re.finditer(pattern, content, re.IGNORECASE):
                    endpoint = EndpointInfo()
                    method = match.group(1).lower()
                    if method in ["get", "post", "put", "delete", "patch"]:
                        endpoint.method = method.upper()
                        endpoint.path = match.group(2)
                    if endpoint.path:
                        endpoints.append(endpoint)

        return endpoints

    def parse_directory(self, directory: str, extensions: Optional[List[str]] = None) -> List[EndpointInfo]:
        """Recursively parse a directory for API endpoints"""
        if extensions is None:
            extensions = [".py", ".js", ".ts", ".java", ".go", ".rs"]

        all_endpoints = []
        for root, _, files in os.walk(directory):
            for file in files:
                if any(file.endswith(ext) for ext in extensions):
                    file_path = os.path.join(root, file)
                    endpoints = self.parse_file(file_path)
                    all_endpoints.extend(endpoints)

        self.endpoints = all_endpoints
        return all_endpoints

    def generate_openapi(self, title: str = "API Documentation", version: str = "1.0.0") -> Dict[str, Any]:
        """Generate OpenAPI 3.0 specification from parsed endpoints"""
        spec = {
            "openapi": "3.0.0",
            "info": {
                "title": title,
                "version": version,
                "description": "Auto-generated API documentation"
            },
            "paths": {},
            "components": {
                "schemas": self.schemas
            }
        }

        for endpoint in self.endpoints:
            path = endpoint.path
            if path not in spec["paths"]:
                spec["paths"][path] = {}

            method = endpoint.method.lower()
            spec["paths"][path][method] = {
                "summary": endpoint.summary,
                "description": endpoint.description,
                "tags": endpoint.tags,
                "deprecated": endpoint.deprecated,
                "parameters": [],
                "responses": {}
            }

            for param in endpoint.parameters:
                spec["paths"][path][method]["parameters"].append({
                    "name": param["name"],
                    "in": param["in"],
                    "required": param["required"],
                    "description": param["description"],
                    "schema": {"type": param["type"]}
                })

            for code, resp in endpoint.responses.items():
                spec["paths"][path][method]["responses"][code] = {
                    "description": resp["description"],
                    "content": {
                        "application/json": {
                            "schema": {"type": resp["type"]}
                        }
                    }
                }

        return spec

    def generate_markdown(self, title: str = "API Documentation") -> str:
        """Generate Markdown documentation from parsed endpoints"""
        lines = [
            f"# {title}",
            "",
            "Auto-generated API documentation.",
            "",
            "---",
            ""
        ]

        # Group by tags
        tag_groups: Dict[str, List[EndpointInfo]] = {}
        for ep in self.endpoints:
            tag = ep.tags[0] if ep.tags else "Default"
            if tag not in tag_groups:
                tag_groups[tag] = []
            tag_groups[tag].append(ep)

        for tag, endpoints in sorted(tag_groups.items()):
            lines.append(f"## {tag}")
            lines.append("")

            for ep in endpoints:
                method_badge = f"`{ep.method}`"
                lines.append(f"### {method_badge} {ep.path}")
                lines.append("")
                if ep.summary:
                    lines.append(f"**{ep.summary}**")
                    lines.append("")
                if ep.description and ep.description != ep.summary:
                    lines.append(ep.description)
                    lines.append("")

                if ep.parameters:
                    lines.append("#### Parameters")
                    lines.append("")
                    lines.append("| Name | Type | In | Required | Description |")
                    lines.append("|------|------|-----|----------|-------------|")
                    for param in ep.parameters:
                        req = "Yes" if param["required"] else "No"
                        lines.append(f"| {param['name']} | {param['type']} | {param['in']} | {req} | {param['description']} |")
                    lines.append("")

                if ep.responses:
                    lines.append("#### Responses")
                    lines.append("")
                    for code, resp in ep.responses.items():
                        lines.append(f"- **{code}**: {resp['description']}")
                    lines.append("")

                lines.append("---")
                lines.append("")

        return "\n".join(lines)
