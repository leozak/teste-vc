#!/usr/bin/env python3
"""
Verification tests for Story 0.1 - Project Setup
These are manual/automated checks to validate the setup is correct.
"""

import os
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path.cwd()

def test_root_structure():
    """Test that root directory contains required files."""
    print("🔍 Testing root directory structure...")
    
    required_files = ['README.md', '.gitignore']
    for file in required_files:
        if not (PROJECT_ROOT / file).exists():
            print(f"❌ Missing required file: {file}")
            return False
        print(f"✅ Found: {file}")
    
    # Optional but recommended
    if (PROJECT_ROOT / 'docker-compose.yml').exists():
        print("✅ Found: docker-compose.yml")
    else:
        print("⚠️  docker-compose.yml not found (optional)")
    
    return True

def test_frontend_structure():
    """Test that frontend directory exists with proper structure."""
    print("\n🔍 Testing frontend structure...")
    
    frontend = PROJECT_ROOT / 'frontend'
    if not frontend.exists():
        print("❌ Frontend directory not found")
        return False
    
    required_files = [
        'package.json',
        'tsconfig.json',
        'vite.config.ts',
        'tailwind.config.js',
        'postcss.config.js',
        'index.html'
    ]
    
    for file in required_files:
        if not (frontend / file).exists():
            print(f"❌ Missing frontend file: frontend/{file}")
            return False
        print(f"✅ Found: frontend/{file}")
    
    # Check src directory
    src = frontend / 'src'
    if not src.exists():
        print("❌ Frontend src directory not found")
        return False
    
    required_src = ['main.tsx', 'App.tsx', 'index.css']
    for file in required_src:
        if not (src / file).exists():
            print(f"❌ Missing src file: frontend/src/{file}")
            return False
        print(f"✅ Found: frontend/src/{file}")
    
    return True

def test_backend_structure():
    """Test that backend directory exists with proper structure."""
    print("\n🔍 Testing backend structure...")
    
    backend = PROJECT_ROOT / 'backend'
    if not backend.exists():
        print("❌ Backend directory not found")
        return False
    
    required_files = [
        'requirements.txt',
        '.env.development'
    ]
    
    for file in required_files:
        if not (backend / file).exists():
            print(f"❌ Missing backend file: backend/{file}")
            return False
        print(f"✅ Found: backend/{file}")
    
    # Check app directory
    app = backend / 'app'
    if not app.exists():
        print("❌ Backend app directory not found")
        return False
    
    required_app = ['main.py', 'routes', 'services', 'models', 'core']
    for item in required_app:
        if not (app / item).exists():
            print(f"❌ Missing backend component: backend/app/{item}")
            return False
        print(f"✅ Found: backend/app/{item}")
    
    # Check health route
    if not (app / 'routes' / 'health.py').exists():
        print("❌ Missing health route: backend/app/routes/health.py")
        return False
    print("✅ Found: backend/app/routes/health.py")
    
    return True

def test_env_examples():
    """Test that .env.example files exist."""
    print("\n🔍 Testing .env.example files...")
    
    # Frontend .env.example
    frontend_env = PROJECT_ROOT / 'frontend' / '.env.example'
    if not frontend_env.exists():
        print("⚠️  Frontend .env.example not found (may be optional)")
    else:
        print("✅ Found: frontend/.env.example")
    
    # Backend .env.example
    backend_env = PROJECT_ROOT / 'backend' / '.env.example'
    if not backend_env.exists():
        print("❌ Backend .env.example not found")
        return False
    print("✅ Found: backend/.env.example")
    
    # Check that GROQ_API_KEY is mentioned
    content = backend_env.read_text()
    if 'GROQ_API_KEY' not in content:
        print("❌ Backend .env.example should mention GROQ_API_KEY")
        return False
    print("✅ Backend .env.example includes GROQ_API_KEY")
    
    return True

def test_gitignore():
    """Test that .gitignore contains proper excludes."""
    print("\n🔍 Testing .gitignore...")
    
    gitignore = PROJECT_ROOT / '.gitignore'
    if not gitignore.exists():
        print("❌ .gitignore not found")
        return False
    
    content = gitignore.read_text()
    required_patterns = ['.env', 'node_modules', '__pycache__', 'venv']
    
    for pattern in required_patterns:
        if pattern not in content:
            print(f"⚠️  .gitignore should exclude: {pattern}")
        else:
            print(f"✅ .gitignore excludes: {pattern}")
    
    return True

def main():
    """Run all verification tests."""
    print("=" * 60)
    print("🧪 STORY 0.1 VERIFICATION TESTS")
    print("=" * 60)
    
    tests = [
        test_root_structure,
        test_frontend_structure,
        test_backend_structure,
        test_env_examples,
        test_gitignore
    ]
    
    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print("📊 VERIFICATION RESULTS")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if all(results):
        print("✅ ALL TESTS PASSED - Project setup is complete!")
        return 0
    else:
        print("❌ SOME TESTS FAILED - Please fix the issues above")
        return 1

if __name__ == '__main__':
    sys.exit(main())
