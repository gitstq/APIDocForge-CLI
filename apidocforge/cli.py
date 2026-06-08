"""
APIDocForge-CLI Main Entry Point
Command-line interface for the API documentation generator
"""

import sys
import os
import argparse
import json

from .parser import APIDocParser
from .generator import DocGenerator
from .ai_enhancer import AIEnhancer
from .tui_browser import TUIBrowser


def create_banner() -> str:
    """Create ASCII art banner"""
    return """
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   🦞 APIDocForge-CLI                                          ║
    ║   Lightweight Terminal API Documentation Generator            ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """


def main():
    parser = argparse.ArgumentParser(
        description="APIDocForge-CLI - Generate API documentation from code",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  apidocforge scan ./src --output ./docs
  apidocforge scan ./src --format openapi --output ./docs
  apidocforge scan ./src --ai --api-key YOUR_KEY --provider glm-5.1
  apidocforge browse ./docs/openapi.json
  apidocforge validate ./docs/openapi.json
        """
    )

    parser.add_argument("--version", action="version", version="%(prog)s 1.0.0")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Scan command
    scan_parser = subparsers.add_parser("scan", help="Scan source code and generate documentation")
    scan_parser.add_argument("path", help="Source code directory or file to scan")
    scan_parser.add_argument("-o", "--output", default="./api-docs", help="Output directory (default: ./api-docs)")
    scan_parser.add_argument("-f", "--format", choices=["all", "openapi", "markdown", "html", "postman"],
                            default="all", help="Output format (default: all)")
    scan_parser.add_argument("--title", default="API Documentation", help="API title")
    scan_parser.add_argument("--version", dest="api_version", default="1.0.0", help="API version")
    scan_parser.add_argument("--ai", action="store_true", help="Enable AI enhancement")
    scan_parser.add_argument("--api-key", help="LLM API key for AI enhancement")
    scan_parser.add_argument("--provider", default="glm-5.1",
                            choices=["glm-5.1", "openai", "deepseek", "qwen"],
                            help="LLM provider (default: glm-5.1)")
    scan_parser.add_argument("--extensions", default=".py,.js,.ts,.java,.go,.rs",
                            help="File extensions to scan (comma-separated)")
    scan_parser.add_argument("--watch", action="store_true", help="Watch for changes and regenerate")

    # Browse command
    browse_parser = subparsers.add_parser("browse", help="Browse API documentation in terminal")
    browse_parser.add_argument("path", help="OpenAPI JSON file or source directory")

    # Validate command
    validate_parser = subparsers.add_parser("validate", help="Validate OpenAPI specification")
    validate_parser.add_argument("path", help="OpenAPI JSON file to validate")

    # Init command
    init_parser = subparsers.add_parser("init", help="Initialize API documentation config")
    init_parser.add_argument("--path", default=".", help="Project path")

    args = parser.parse_args()

    if not args.command:
        print(create_banner())
        parser.print_help()
        sys.exit(0)

    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "browse":
        cmd_browse(args)
    elif args.command == "validate":
        cmd_validate(args)
    elif args.command == "init":
        cmd_init(args)


def cmd_scan(args):
    """Execute scan command"""
    print(create_banner())
    print(f"🔍 Scanning: {args.path}")
    print(f"📁 Output: {args.output}")
    print()

    if not os.path.exists(args.path):
        print(f"❌ Error: Path not found: {args.path}")
        sys.exit(1)

    # Parse source code
    doc_parser = APIDocParser()
    extensions = args.extensions.split(",")

    if os.path.isfile(args.path):
        endpoints = doc_parser.parse_file(args.path)
    else:
        endpoints = doc_parser.parse_directory(args.path, extensions)

    print(f"✅ Found {len(endpoints)} API endpoints")

    if not endpoints:
        print("⚠️  No API endpoints found. Make sure your code has proper documentation comments.")
        print()
        print("Supported comment formats:")
        print('  Python: """@api GET /users\nGet all users"""')
        print('  JS/TS: /** @api GET /users\n * Get all users\n */')
        sys.exit(0)

    # AI Enhancement
    if args.ai:
        print(f"🤖 AI Enhancement enabled (Provider: {args.provider})")
        enhancer = AIEnhancer(api_key=args.api_key, provider=args.provider)

        for i, ep in enumerate(endpoints):
            if not ep.description or ep.description == ep.summary:
                ep.description = enhancer.enhance_endpoint_description(
                    ep.method, ep.path, ep.summary
                )

            for param in ep.parameters:
                if not param.get("description"):
                    param["description"] = enhancer.enhance_parameter_description(
                        param["name"], param.get("type", "string"), ep.path
                    )

            if not ep.tags:
                ep.tags = enhancer.suggest_tags(ep.path, ep.summary)

            print(f"  Enhanced {i+1}/{len(endpoints)}: {ep.method} {ep.path}")

        print()

    # Generate documentation
    generator = DocGenerator(endpoints, doc_parser.schemas)
    os.makedirs(args.output, exist_ok=True)

    if args.format in ["all", "openapi"]:
        openapi = generator.generate_openapi(args.title, args.api_version)
        with open(os.path.join(args.output, "openapi.json"), 'w', encoding='utf-8') as f:
            json.dump(openapi, f, indent=2, ensure_ascii=False)
        print(f"📄 Generated: {args.output}/openapi.json")

    if args.format in ["all", "markdown"]:
        markdown = generator.generate_markdown(args.title)
        with open(os.path.join(args.output, "api.md"), 'w', encoding='utf-8') as f:
            f.write(markdown)
        print(f"📄 Generated: {args.output}/api.md")

    if args.format in ["all", "html"]:
        html = generator.generate_html(args.title)
        with open(os.path.join(args.output, "index.html"), 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"📄 Generated: {args.output}/index.html")

    if args.format in ["all", "postman"]:
        postman = generator.generate_postman_collection(args.title)
        with open(os.path.join(args.output, "postman_collection.json"), 'w', encoding='utf-8') as f:
            json.dump(postman, f, indent=2, ensure_ascii=False)
        print(f"📄 Generated: {args.output}/postman_collection.json")

    print()
    print(f"✨ Documentation generation complete!")
    print(f"   Open {args.output}/index.html in your browser to view.")

    # Watch mode
    if args.watch:
        print()
        print("👀 Watch mode enabled. Press Ctrl+C to stop.")
        try:
            import time
            last_mtime = {}
            while True:
                changed = False
                for root, _, files in os.walk(args.path):
                    for file in files:
                        if any(file.endswith(ext) for ext in extensions):
                            filepath = os.path.join(root, file)
                            mtime = os.path.getmtime(filepath)
                            if filepath not in last_mtime or last_mtime[filepath] != mtime:
                                last_mtime[filepath] = mtime
                                changed = True

                if changed:
                    print(f"\n🔄 Changes detected, regenerating...")
                    # Re-parse and regenerate
                    if os.path.isfile(args.path):
                        endpoints = doc_parser.parse_file(args.path)
                    else:
                        endpoints = doc_parser.parse_directory(args.path, extensions)
                    generator = DocGenerator(endpoints, doc_parser.schemas)
                    generator.save(args.output, args.title)
                    print(f"✅ Regenerated at {time.strftime('%H:%M:%S')}")

                time.sleep(2)
        except KeyboardInterrupt:
            print("\n👋 Watch mode stopped.")


def cmd_browse(args):
    """Execute browse command"""
    print(create_banner())

    path = args.path
    endpoints = []

    if os.path.isfile(path) and path.endswith('.json'):
        # Load OpenAPI JSON
        try:
            with open(path, 'r', encoding='utf-8') as f:
                spec = json.load(f)

            for path_key, methods in spec.get("paths", {}).items():
                for method, details in methods.items():
                    if method in ["get", "post", "put", "delete", "patch", "head", "options"]:
                        from .parser import EndpointInfo
                        ep = EndpointInfo()
                        ep.method = method.upper()
                        ep.path = path_key
                        ep.summary = details.get("summary", "")
                        ep.description = details.get("description", "")
                        ep.tags = details.get("tags", [])
                        ep.deprecated = details.get("deprecated", False)
                        endpoints.append(ep)
        except Exception as e:
            print(f"❌ Error loading OpenAPI file: {e}")
            sys.exit(1)
    else:
        # Parse source directory
        doc_parser = APIDocParser()
        endpoints = doc_parser.parse_directory(path)

    if not endpoints:
        print("⚠️  No endpoints found.")
        sys.exit(0)

    browser = TUIBrowser(endpoints, "API Documentation Browser")

    if sys.stdout.isatty():
        try:
            browser.run()
        except Exception:
            browser.print_simple()
    else:
        browser.print_simple()


def cmd_validate(args):
    """Execute validate command"""
    print(create_banner())
    print(f"🔍 Validating: {args.path}")
    print()

    if not os.path.exists(args.path):
        print(f"❌ File not found: {args.path}")
        sys.exit(1)

    try:
        with open(args.path, 'r', encoding='utf-8') as f:
            spec = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON: {e}")
        sys.exit(1)

    errors = []
    warnings = []

    # Check required fields
    if "openapi" not in spec:
        errors.append("Missing 'openapi' field")
    elif not spec["openapi"].startswith("3."):
        warnings.append(f"OpenAPI version {spec['openapi']} may not be fully supported")

    if "info" not in spec:
        errors.append("Missing 'info' field")
    else:
        if "title" not in spec["info"]:
            errors.append("Missing 'info.title' field")
        if "version" not in spec["info"]:
            errors.append("Missing 'info.version' field")

    if "paths" not in spec:
        errors.append("Missing 'paths' field")
    elif not spec["paths"]:
        warnings.append("'paths' is empty")

    # Validate paths
    if "paths" in spec:
        for path, methods in spec["paths"].items():
            if not path.startswith('/'):
                errors.append(f"Path '{path}' must start with '/'")

            for method, details in methods.items():
                if method not in ["get", "post", "put", "delete", "patch", "head", "options"]:
                    warnings.append(f"Unknown HTTP method '{method}' in path '{path}'")

                if "responses" not in details:
                    warnings.append(f"Missing 'responses' in {method.upper()} {path}")

    # Print results
    if errors:
        print(f"❌ {len(errors)} Error(s):")
        for err in errors:
            print(f"   • {err}")
        print()

    if warnings:
        print(f"⚠️  {len(warnings)} Warning(s):")
        for warn in warnings:
            print(f"   • {warn}")
        print()

    if not errors and not warnings:
        print("✅ OpenAPI specification is valid!")
    elif not errors:
        print("✅ OpenAPI specification is valid with warnings.")
    else:
        print("❌ OpenAPI specification has errors.")
        sys.exit(1)


def cmd_init(args):
    """Execute init command"""
    print(create_banner())
    print(f"🚀 Initializing APIDocForge in {args.path}")
    print()

    config = {
        "title": "My API",
        "version": "1.0.0",
        "description": "API documentation configuration",
        "source": "./src",
        "output": "./api-docs",
        "extensions": [".py", ".js", ".ts"],
        "ai": {
            "enabled": False,
            "provider": "glm-5.1",
            "api_key": ""
        }
    }

    config_path = os.path.join(args.path, "apidocforge.json")

    if os.path.exists(config_path):
        print(f"⚠️  Config already exists: {config_path}")
        overwrite = input("Overwrite? (y/N): ").lower().strip()
        if overwrite != 'y':
            print("Cancelled.")
            return

    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

    print(f"✅ Created: {config_path}")
    print()
    print("Next steps:")
    print("  1. Add API documentation comments to your code")
    print("  2. Run: apidocforge scan ./src")
    print("  3. View generated docs in ./api-docs/")


if __name__ == "__main__":
    main()
