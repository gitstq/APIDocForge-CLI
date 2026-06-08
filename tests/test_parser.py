"""
Unit tests for APIDocForge Parser module
"""

import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from apidocforge.parser import APIDocParser, EndpointInfo


def test_detect_language():
    parser = APIDocParser()
    assert parser.detect_language("test.py") == "python"
    assert parser.detect_language("test.js") == "javascript"
    assert parser.detect_language("test.ts") == "typescript"
    assert parser.detect_language("test.java") == "java"
    assert parser.detect_language("test.go") == "go"
    assert parser.detect_language("test.rs") == "rust"
    print("✅ test_detect_language passed")


def test_parse_endpoint_from_comment():
    parser = APIDocParser()

    comment = """
    @api GET /users
    Get all users
    @description Retrieve a list of all registered users
    @param {integer} page Page number
    @param {integer} limit Items per page
    @response 200 {array} List of users
    @response 404 User not found
    @tags User
    """

    endpoint = parser.parse_endpoint_from_comment(comment)
    assert endpoint is not None
    assert endpoint.method == "GET"
    assert endpoint.path == "/users"
    assert endpoint.summary == "Get all users"
    assert len(endpoint.parameters) >= 2
    assert "200" in endpoint.responses
    assert "User" in endpoint.tags
    print("✅ test_parse_endpoint_from_comment passed")


def test_parse_python_file():
    parser = APIDocParser()

    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        f.write('''
def get_users():
    """
    @api GET /users
    Get all users
    @param {integer} page Page number
    @response 200 {array} Success
    """
    pass

def create_user():
    """
    @api POST /users
    Create a new user
    @response 201 {object} Created
    """
    pass
''')
        temp_path = f.name

    try:
        endpoints = parser.parse_file(temp_path)
        assert len(endpoints) == 2
        assert endpoints[0].method == "GET"
        assert endpoints[1].method == "POST"
        print("✅ test_parse_python_file passed")
    finally:
        os.unlink(temp_path)


def test_generate_openapi():
    parser = APIDocParser()

    ep1 = EndpointInfo()
    ep1.method = "GET"
    ep1.path = "/users"
    ep1.summary = "Get users"
    ep1.tags = ["User"]
    ep1.responses = {"200": {"description": "Success", "type": "array"}}

    ep2 = EndpointInfo()
    ep2.method = "POST"
    ep2.path = "/users"
    ep2.summary = "Create user"
    ep2.tags = ["User"]
    ep2.responses = {"201": {"description": "Created", "type": "object"}}

    parser.endpoints = [ep1, ep2]
    spec = parser.generate_openapi("Test API", "1.0.0")

    assert spec["openapi"] == "3.0.0"
    assert spec["info"]["title"] == "Test API"
    assert "/users" in spec["paths"]
    assert "get" in spec["paths"]["/users"]
    assert "post" in spec["paths"]["/users"]
    print("✅ test_generate_openapi passed")


def test_generate_markdown():
    parser = APIDocParser()

    ep = EndpointInfo()
    ep.method = "GET"
    ep.path = "/users"
    ep.summary = "Get all users"
    ep.tags = ["User"]
    ep.parameters = [{"name": "page", "type": "integer", "required": False, "description": "Page number", "in": "query"}]
    ep.responses = {"200": {"description": "Success", "type": "array"}}

    parser.endpoints = [ep]
    md = parser.generate_markdown("Test API")

    assert "# Test API" in md
    assert "GET" in md
    assert "/users" in md
    assert "page" in md
    print("✅ test_generate_markdown passed")


def run_all_tests():
    print("🧪 Running APIDocForge Parser Tests...")
    print()

    test_detect_language()
    test_parse_endpoint_from_comment()
    test_parse_python_file()
    test_generate_openapi()
    test_generate_markdown()

    print()
    print("✅ All tests passed!")


if __name__ == "__main__":
    run_all_tests()
