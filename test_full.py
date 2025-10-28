#!/usr/bin/env python3
import requests
import json
import time

BASE_URL = "http://91.228.153.139:8000"

def test_api():
    print("🧪 Полное тестирование Review System API")
    print("=" * 50)
    
    # 1. Тест здоровья системы
    print("1. Проверка здоровья системы...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=10)
        print(f"   ✅ Health: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"   ❌ Health error: {e}")
        return
    
    # 2. Тест базы данных
    print("2. Проверка базы данных...")
    try:
        response = requests.get(f"{BASE_URL}/test-db", timeout=10)
        data = response.json()
        print(f"   ✅ Database: {data.get('status', 'error')}")
        print(f"   📊 Таблицы: {data.get('tables', [])}")
        print(f"   📈 Записей: {data.get('counts', {})}")
    except Exception as e:
        print(f"   ❌ Database error: {e}")
    
    # 3. Создание тестовых компаний
    print("3. Создание тестовых компаний...")
    companies = [
        ("Google", "Поисковая система"),
        ("Amazon", "Электронная коммерция"), 
        ("Microsoft", "Софтверная компания"),
        ("Tesla", "Электромобили"),
        ("Meta", "Социальные сети")
    ]
    
    created_companies = []
    for name, desc in companies:
        try:
            response = requests.post(
                f"{BASE_URL}/companies/{name}",
                params={"description": desc},
                timeout=10
            )
            result = response.json()
            if result.get('status') == 'success':
                created_companies.append(name)
                print(f"   ✅ {name}: создана")
            else:
                print(f"   ⚠️  {name}: {result.get('message', 'error')}")
        except Exception as e:
            print(f"   ❌ {name}: {e}")
    
    # 4. Проверка списка компаний
    print("4. Проверка списка компаний...")
    try:
        response = requests.get(f"{BASE_URL}/companies", timeout=10)
        data = response.json()
        companies_list = data.get('companies', [])
        print(f"   📋 Всего компаний: {data.get('count', 0)}")
        print(f"   🏢 Список: {companies_list}")
    except Exception as e:
        print(f"   ❌ Companies list error: {e}")
    
    print("=" * 50)
    print("🎉 Тестирование завершено!")
    print(f"📍 API доступен по: {BASE_URL}")
    print(f"📚 Документация: {BASE_URL}/docs")

if __name__ == "__main__":
    test_api()
