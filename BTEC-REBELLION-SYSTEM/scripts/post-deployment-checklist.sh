#!/bin/bash

# Post-Deployment Checklist for BTEC Rebel System
# Run this script after deploying to verify everything is working

set -e

echo "🚀 BTEC Rebel System - Post Deployment Checklist"
echo "================================================"

# Check if backend is running
echo -n "✓ Checking backend service... "
if curl -s http://localhost:3000/rebel > /dev/null; then
    echo "✅ Backend is running"
else
    echo "❌ Backend is not responding"
    exit 1
fi

# Check database connection
echo -n "✓ Checking database connection... "
if python3 -c "import sqlite3; sqlite3.connect('btec_rebel.db')" 2>/dev/null; then
    echo "✅ Database is accessible"
else
    echo "❌ Database connection failed"
    exit 1
fi

# Check environment variables
echo -n "✓ Checking environment variables... "
if [ -f ".env" ]; then
    echo "✅ .env file exists"
else
    echo "⚠️  .env file not found (may be intentional)"
fi

# Check frontend build
echo -n "✓ Checking frontend build... "
if [ -d "frontend/build" ] || [ -d "frontend/dist" ]; then
    echo "✅ Frontend is built"
else
    echo "⚠️  Frontend build not found"
fi

# Security checks
echo ""
echo "🔒 Security Checks:"
echo -n "  - Checking for exposed secrets... "
if grep -r "password\|secret\|key" .env 2>/dev/null | grep -v "^#" > /dev/null; then
    echo "⚠️  Sensitive data in .env (ensure it's gitignored)"
else
    echo "✅ No obvious secrets exposed"
fi

echo ""
echo "✅ Post-deployment checklist complete!"
echo "🎉 System is ready for the revolution!"
