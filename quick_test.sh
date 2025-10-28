#!/bin/bash
echo "🚀 Быстрый тест Review System"
echo "📍 API: http://91.228.153.139:8000"
echo ""

# Проверка здоровья
echo "🔍 Проверка здоровья..."
curl -s http://91.228.153.139:8000/health | python3 -m json.tool

echo ""
echo "📊 Проверка базы данных..."
curl -s http://91.228.153.139:8000/test-db | python3 -m json.tool

echo ""
echo "🏢 Список компаний..."
curl -s http://91.228.153.139:8000/companies | python3 -m json.tool
