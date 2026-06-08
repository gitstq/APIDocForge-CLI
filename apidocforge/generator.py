"""
Documentation Generator Module
Generates various output formats from parsed endpoints
"""

import json
import os
from typing import Dict, List, Any


class DocGenerator:
    """Generate documentation in multiple formats"""

    def __init__(self, endpoints: list, schemas: Dict[str, Any] = None):
        self.endpoints = endpoints
        self.schemas = schemas or {}

    def generate_openapi(self, title: str = "API", version: str = "1.0.0", description: str = "") -> Dict[str, Any]:
        """Generate OpenAPI 3.0 specification"""
        spec = {
            "openapi": "3.0.3",
            "info": {
                "title": title,
                "version": version,
                "description": description or f"Auto-generated API documentation for {title}"
            },
            "servers": [{"url": "/api/v1"}],
            "paths": {},
            "components": {
                "schemas": self.schemas,
                "securitySchemes": {
                    "bearerAuth": {
                        "type": "http",
                        "scheme": "bearer",
                        "bearerFormat": "JWT"
                    },
                    "apiKey": {
                        "type": "apiKey",
                        "in": "header",
                        "name": "X-API-Key"
                    }
                }
            },
            "tags": []
        }

        # Collect all tags
        all_tags = set()
        for ep in self.endpoints:
            for tag in ep.tags:
                all_tags.add(tag)

        spec["tags"] = [{"name": tag} for tag in sorted(all_tags)]

        # Build paths
        for ep in self.endpoints:
            path = ep.path
            if path not in spec["paths"]:
                spec["paths"][path] = {}

            method = ep.method.lower()
            operation = {
                "summary": ep.summary or f"{ep.method} {ep.path}",
                "description": ep.description or ep.summary or "",
                "operationId": self._generate_operation_id(ep),
                "tags": ep.tags or ["Default"],
                "parameters": [],
                "responses": {}
            }

            if ep.deprecated:
                operation["deprecated"] = True

            if ep.auth_required:
                operation["security"] = [{"bearerAuth": []}]

            # Parameters
            for param in ep.parameters:
                param_spec = {
                    "name": param["name"],
                    "in": param.get("in", "query"),
                    "description": param.get("description", ""),
                    "required": param.get("required", False),
                    "schema": {"type": param.get("type", "string")}
                }
                operation["parameters"].append(param_spec)

            # Request body for POST/PUT/PATCH
            if method in ["post", "put", "patch"]:
                body_params = [p for p in ep.parameters if p.get("in") == "body"]
                if body_params:
                    operation["requestBody"] = {
                        "required": True,
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        p["name"]: {"type": p.get("type", "string"), "description": p.get("description", "")}
                                        for p in body_params
                                    }
                                }
                            }
                        }
                    }

            # Responses
            for code, resp in ep.responses.items():
                operation["responses"][code] = {
                    "description": resp.get("description", ""),
                    "content": {
                        "application/json": {
                            "schema": {"type": resp.get("type", "object")}
                        }
                    }
                }

            if not operation["responses"]:
                operation["responses"]["200"] = {
                    "description": "Successful response",
                    "content": {
                        "application/json": {
                            "schema": {"type": "object"}
                        }
                    }
                }

            spec["paths"][path][method] = operation

        return spec

    def generate_markdown(self, title: str = "API Documentation") -> str:
        """Generate Markdown documentation"""
        lines = [
            f"# {title}",
            "",
            "> Auto-generated API documentation.",
            "",
            "---",
            ""
        ]

        # Group by tags
        tag_groups: Dict[str, List[Any]] = {}
        for ep in self.endpoints:
            tag = ep.tags[0] if ep.tags else "General"
            if tag not in tag_groups:
                tag_groups[tag] = []
            tag_groups[tag].append(ep)

        # Table of contents
        lines.append("## Table of Contents")
        lines.append("")
        for tag in sorted(tag_groups.keys()):
            anchor = tag.lower().replace(" ", "-")
            lines.append(f"- [{tag}](#{anchor})")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Endpoints by tag
        for tag in sorted(tag_groups.keys()):
            lines.append(f"## {tag}")
            lines.append("")

            for ep in tag_groups[tag]:
                method_badge = f"**`{ep.method}`**"
                lines.append(f"### {method_badge} `{ep.path}`")
                lines.append("")

                if ep.summary:
                    lines.append(f"{ep.summary}")
                    lines.append("")

                if ep.description and ep.description != ep.summary:
                    lines.append(ep.description)
                    lines.append("")

                if ep.deprecated:
                    lines.append("> ⚠️ **DEPRECATED** This endpoint is deprecated and may be removed in future versions.")
                    lines.append("")

                if ep.auth_required:
                    lines.append("> 🔒 **Authentication Required**")
                    lines.append("")

                # Parameters
                if ep.parameters:
                    lines.append("**Parameters:**")
                    lines.append("")
                    lines.append("| Name | Type | Location | Required | Description |")
                    lines.append("|------|------|----------|----------|-------------|")

                    for param in ep.parameters:
                        req = "Yes" if param.get("required") else "No"
                        loc = param.get("in", "query")
                        ptype = param.get("type", "string")
                        desc = param.get("description", "").replace("|", "\\|")
                        lines.append(f"| `{param['name']}` | {ptype} | {loc} | {req} | {desc} |")

                    lines.append("")

                # Responses
                if ep.responses:
                    lines.append("**Responses:**")
                    lines.append("")
                    for code, resp in ep.responses.items():
                        emoji = "✅" if code.startswith("2") else "🔄" if code.startswith("3") else "❌"
                        lines.append(f"- {emoji} **{code}** - {resp.get('description', '')}")
                    lines.append("")

                lines.append("---")
                lines.append("")

        # Schemas section
        if self.schemas:
            lines.append("## Schemas")
            lines.append("")
            for name, schema in self.schemas.items():
                lines.append(f"### {name}")
                lines.append("")
                lines.append(f"```json")
                lines.append(json.dumps(schema, indent=2))
                lines.append(f"```")
                lines.append("")

        return "\n".join(lines)

    def generate_html(self, title: str = "API Documentation") -> str:
        """Generate standalone HTML documentation"""
        markdown_content = self.generate_markdown(title)

        # Simple markdown to HTML conversion
        html_lines = markdown_content.split('\n')
        body_lines = []
        in_code = False

        for line in html_lines:
            if line.startswith("```"):
                if in_code:
                    body_lines.append("</code></pre>")
                    in_code = False
                else:
                    body_lines.append("<pre><code>")
                    in_code = True
                continue

            if in_code:
                body_lines.append(line)
                continue

            # Headers
            if line.startswith("# "):
                body_lines.append(f"<h1>{line[2:]}</h1>")
            elif line.startswith("## "):
                body_lines.append(f"<h2>{line[3:]}</h2>")
            elif line.startswith("### "):
                body_lines.append(f"<h3>{line[4:]}</h3>")
            elif line.startswith("> "):
                body_lines.append(f"<blockquote>{line[2:]}</blockquote>")
            elif line.startswith("- "):
                body_lines.append(f"<li>{line[2:]}</li>")
            elif line.startswith("| "):
                # Table row
                cells = [c.strip() for c in line.split("|")[1:-1]]
                if "---" not in line:
                    body_lines.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
            elif line.startswith("**") and line.endswith("**"):
                body_lines.append(f"<strong>{line[2:-2]}</strong>")
            elif line == "---":
                body_lines.append("<hr/>")
            elif line.strip():
                body_lines.append(f"<p>{line}</p>")

        body = "\n".join(body_lines)

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 900px; margin: 0 auto; padding: 20px; line-height: 1.6; color: #333; }}
        h1 {{ color: #2563eb; border-bottom: 3px solid #2563eb; padding-bottom: 10px; }}
        h2 {{ color: #1e40af; margin-top: 30px; border-bottom: 1px solid #e5e7eb; padding-bottom: 8px; }}
        h3 {{ color: #374151; margin-top: 20px; }}
        code {{ background: #f3f4f6; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; }}
        pre {{ background: #1f2937; color: #e5e7eb; padding: 16px; border-radius: 8px; overflow-x: auto; }}
        pre code {{ background: none; padding: 0; }}
        blockquote {{ border-left: 4px solid #f59e0b; margin: 0; padding: 10px 20px; background: #fffbeb; }}
        table {{ width: 100%; border-collapse: collapse; margin: 15px 0; }}
        th, td {{ border: 1px solid #e5e7eb; padding: 10px; text-align: left; }}
        th {{ background: #f9fafb; font-weight: 600; }}
        tr:nth-child(even) {{ background: #f9fafb; }}
        hr {{ border: none; border-top: 1px solid #e5e7eb; margin: 20px 0; }}
        .method-get {{ color: #10b981; font-weight: bold; }}
        .method-post {{ color: #3b82f6; font-weight: bold; }}
        .method-put {{ color: #f59e0b; font-weight: bold; }}
        .method-delete {{ color: #ef4444; font-weight: bold; }}
    </style>
</head>
<body>
{body}
</body>
</html>"""

        return html

    def generate_postman_collection(self, name: str = "API Collection") -> Dict[str, Any]:
        """Generate Postman collection JSON"""
        collection = {
            "info": {
                "name": name,
                "description": f"Auto-generated Postman collection for {name}",
                "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
            },
            "item": []
        }

        # Group by tags
        tag_groups: Dict[str, List[Any]] = {}
        for ep in self.endpoints:
            tag = ep.tags[0] if ep.tags else "General"
            if tag not in tag_groups:
                tag_groups[tag] = []
            tag_groups[tag].append(ep)

        for tag, endpoints in sorted(tag_groups.items()):
            folder = {
                "name": tag,
                "item": []
            }

            for ep in endpoints:
                request = {
                    "name": ep.summary or f"{ep.method} {ep.path}",
                    "request": {
                        "method": ep.method,
                        "header": [],
                        "url": {
                            "raw": f"{{{{base_url}}}}{ep.path}",
                            "host": ["{{base_url}}"],
                            "path": ep.path.strip('/').split('/')
                        }
                    }
                }

                # Add auth header
                if ep.auth_required:
                    request["request"]["header"].append({
                        "key": "Authorization",
                        "value": "Bearer {{token}}",
                        "type": "text"
                    })

                # Add parameters
                for param in ep.parameters:
                    if param.get("in") == "path":
                        # Path variable
                        pass
                    elif param.get("in") == "query":
                        if "query" not in request["request"]["url"]:
                            request["request"]["url"]["query"] = []
                        request["request"]["url"]["query"].append({
                            "key": param["name"],
                            "value": "",
                            "description": param.get("description", "")
                        })

                folder["item"].append(request)

            collection["item"].append(folder)

        return collection

    def _generate_operation_id(self, ep) -> str:
        """Generate a unique operation ID"""
        path_parts = [p for p in ep.path.split('/') if p and not p.startswith('{')]
        resource = path_parts[-1] if path_parts else "resource"
        return f"{ep.method.lower()}_{resource.replace('-', '_')}"

    def save(self, output_dir: str, title: str = "API Documentation"):
        """Save all generated formats to output directory"""
        os.makedirs(output_dir, exist_ok=True)

        # OpenAPI JSON
        openapi = self.generate_openapi(title)
        with open(os.path.join(output_dir, "openapi.json"), 'w', encoding='utf-8') as f:
            json.dump(openapi, f, indent=2, ensure_ascii=False)

        # Markdown
        markdown = self.generate_markdown(title)
        with open(os.path.join(output_dir, "api.md"), 'w', encoding='utf-8') as f:
            f.write(markdown)

        # HTML
        html = self.generate_html(title)
        with open(os.path.join(output_dir, "index.html"), 'w', encoding='utf-8') as f:
            f.write(html)

        # Postman Collection
        postman = self.generate_postman_collection(title)
        with open(os.path.join(output_dir, "postman_collection.json"), 'w', encoding='utf-8') as f:
            json.dump(postman, f, indent=2, ensure_ascii=False)

        return output_dir
