import asyncio
import aiohttp
import json
from typing import List, Dict
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class IPChecker:
    def __init__(self):
        self.services = [
            {
                'name': 'ipify',
                'url': 'https://api.ipify.org?format=json',
                'field': 'ip'
            },
            {
                'name': 'httpbin',
                'url': 'https://httpbin.org/ip',
                'field': 'origin'
            },
            {
                'name': 'icanhazip',
                'url': 'https://icanhazip.com/',
                'field': 'text'
            },
            {
                'name': 'jsonip',
                'url': 'https://jsonip.com/',
                'field': 'ip'
            },
            {
                'name': 'seeip',
                'url': 'https://api.seeip.org/jsonip?',
                'field': 'ip'
            }
        ]

    async def get_ip_from_service(self, session: aiohttp.ClientSession, service: Dict) -> str:
        """Получение IP с одного сервиса"""
        try:
            async with session.get(service['url'], timeout=aiohttp.ClientTimeout(total=10)) as response:
                if response.status == 200:
                    if service['name'] == 'icanhazip':
                        text = await response.text()
                        return text.strip()
                    else:
                        data = await response.json()
                        return data.get(service['field'], 'Не найден')
                else:
                    return f"Ошибка HTTP: {response.status}"

        except asyncio.TimeoutError:
            return "Таймаут"
        except aiohttp.ClientError as e:
            return f"Ошибка сети: {e}"
        except json.JSONDecodeError:
            return "Ошибка JSON"
        except Exception as e:
            return f"Ошибка: {e}"

    async def get_all_ips(self) -> List[Dict]:
        """Получение IP со всех сервисов параллельно"""
        async with aiohttp.ClientSession() as session:
            tasks = []
            for service in self.services:
                task = self.get_ip_from_service(session, service)
                tasks.append(task)

            results = await asyncio.gather(*tasks, return_exceptions=True)

            ip_list = []
            for service, result in zip(self.services, results):
                if isinstance(result, Exception):
                    ip_list.append({
                        'service': service['name'],
                        'ip': f"Исключение: {result}",
                        'status': 'error'
                    })
                else:
                    ip_list.append({
                        'service': service['name'],
                        'ip': result,
                        'status': 'success'
                    })

            return ip_list

    async def get_consensus_ip(self) -> str:
        """Получение IP на основе консенсуса между сервисами"""
        ip_list = await self.get_all_ips()

        # Считаем частоту IP адресов
        ip_counts = {}
        for item in ip_list:
            if item['status'] == 'success' and item['ip'] not in ['Таймаут', 'Не найден']:
                ip_counts[item['ip']] = ip_counts.get(item['ip'], 0) + 1

        if ip_counts:
            # Возвращаем самый частый IP
            return max(ip_counts.items(), key=lambda x: x[1])[0]
        else:
            return "Не удалось определить IP"

    async def get_detailed_ip_info(self) -> Dict:
        """Получение подробной информации об IP"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get('http://ip-api.com/json/', timeout=10) as response:
                    if response.status == 200:
                        data = await response.json()
                        return {
                            'ip': data.get('query', 'Неизвестно'),
                            'country': data.get('country', 'Неизвестно'),
                            'city': data.get('city', 'Неизвестно'),
                            'isp': data.get('isp', 'Неизвестно'),
                            'timezone': data.get('timezone', 'Неизвестно'),
                            'coordinates': f"{data.get('lat', '?')}, {data.get('lon', '?')}"
                        }
                    else:
                        return {'error': f'HTTP {response.status}'}
        except Exception as e:
            return {'error': str(e)}


async def main():
    """Основная функция"""
    ip_checker = IPChecker()

    print("🔍 Определение IP адреса...")
    print("=" * 50)

    # 1. Подробная информация об IP
    print("\n📊 Подробная информация:")
    detailed_info = await ip_checker.get_detailed_ip_info()
    if 'error' not in detailed_info:
        for key, value in detailed_info.items():
            print(f"  {key}: {value}")
    else:
        print(f"  ❌ Ошибка: {detailed_info['error']}")

    # 2. Консенсусный IP
    print(f"\n🎯 Основной IP: {await ip_checker.get_consensus_ip()}")

    # 3. Результаты со всех сервисов
    print("\n📡 Результаты с различных сервисов:")
    all_ips = await ip_checker.get_all_ips()

    for result in all_ips:
        status_icon = "✅" if result['status'] == 'success' else "❌"
        print(f"  {status_icon} {result['service']:15} - {result['ip']}")


# Альтернативная простая версия
async def get_simple_ip():
    """Простая версия получения IP"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('https://api.ipify.org?format=json', timeout=10) as response:
                data = await response.json()
                return data['ip']
    except Exception as e:
        return f"Ошибка: {e}"


async def quick_ip_check():
    """Быстрая проверка IP"""
    services = [
        'https://api.ipify.org?format=json',
        'https://httpbin.org/ip',
        'https://icanhazip.com/'
    ]

    async with aiohttp.ClientSession() as session:
        for service in services:
            try:
                async with session.get(service, timeout=5) as response:
                    if service.endswith('icanhazip.com/'):
                        ip = (await response.text()).strip()
                    else:
                        data = await response.json()
                        ip = data.get('ip', data.get('origin', 'Не найден'))
                    print(f"🌐 {service.split('//')[1].split('/')[0]}: {ip}")
                    break
            except Exception:
                continue
        else:
            print("❌ Все сервисы недоступны")


if __name__ == "__main__":
    print("Выберите вариант:")
    print("1 - Полная информация об IP")
    print("2 - Простой IP")
    print("3 - Быстрая проверка")

    choice = input("Введите номер (1-3): ").strip()

    if choice == "1":
        asyncio.run(main())
    elif choice == "2":
        ip = asyncio.run(get_simple_ip())
        print(f"\n🖥️ Ваш IP адрес: {ip}")
    elif choice == "3":
        asyncio.run(quick_ip_check())
    else:
        print("Запуск полной версии...")
        asyncio.run(main())