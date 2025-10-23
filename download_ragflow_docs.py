#!/usr/bin/env python3
"""
Скрипт для загрузки документации RAGflow
Сохраняет все страницы в формате HTML и Markdown
"""

import os
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from pathlib import Path
import html2text
import json

class RAGflowDocsDownloader:
    def __init__(self, base_url="https://ragflow.io/docs/dev/", output_dir="ragflow_docs"):
        self.base_url = base_url
        self.output_dir = Path(output_dir)
        self.visited_urls = set()
        self.to_visit = set([base_url])
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
        self.h2t = html2text.HTML2Text()
        self.h2t.ignore_links = False
        self.h2t.ignore_images = False
        
        # Создаём директории
        self.html_dir = self.output_dir / "html"
        self.md_dir = self.output_dir / "markdown"
        self.html_dir.mkdir(parents=True, exist_ok=True)
        self.md_dir.mkdir(parents=True, exist_ok=True)
    
    def is_valid_doc_url(self, url):
        """Проверяет, что URL относится к документации"""
        parsed = urlparse(url)
        return (parsed.netloc == "ragflow.io" and 
                parsed.path.startswith("/docs"))
    
    def get_filename(self, url):
        """Генерирует имя файла из URL"""
        parsed = urlparse(url)
        path = parsed.path.strip('/')
        
        if not path or path == "docs":
            filename = "index"
        else:
            # Заменяем / на _
            filename = path.replace('/', '_').replace('docs_', '')
        
        return filename
    
    def download_page(self, url):
        """Скачивает одну страницу"""
        try:
            print(f"Загружаю: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Сохраняем HTML
            filename = self.get_filename(url)
            html_path = self.html_dir / f"{filename}.html"
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(response.text)
            
            # Конвертируем в Markdown
            # Извлекаем основной контент (обычно в main или article)
            main_content = soup.find('main') or soup.find('article') or soup
            markdown_text = self.h2t.handle(str(main_content))
            
            md_path = self.md_dir / f"{filename}.md"
            with open(md_path, 'w', encoding='utf-8') as f:
                f.write(f"# {url}\n\n")
                f.write(markdown_text)
            
            # Находим все ссылки на другие страницы документации
            new_urls = set()
            for link in soup.find_all('a', href=True):
                absolute_url = urljoin(url, link['href'])
                # Убираем якоря
                absolute_url = absolute_url.split('#')[0]
                
                if (self.is_valid_doc_url(absolute_url) and 
                    absolute_url not in self.visited_urls):
                    new_urls.add(absolute_url)
            
            return new_urls
            
        except Exception as e:
            print(f"Ошибка при загрузке {url}: {e}")
            return set()
    
    def download_all(self):
        """Скачивает всю документацию"""
        print(f"Начинаю загрузку документации RAGflow из {self.base_url}")
        print(f"Сохранение в: {self.output_dir.absolute()}\n")
        
        while self.to_visit:
            url = self.to_visit.pop()
            
            if url in self.visited_urls:
                continue
            
            self.visited_urls.add(url)
            new_urls = self.download_page(url)
            self.to_visit.update(new_urls)
            
            print(f"Прогресс: загружено {len(self.visited_urls)} страниц, "
                  f"в очереди {len(self.to_visit)}\n")
            
            # Пауза между запросами
            time.sleep(1)
        
        # Сохраняем список всех загруженных URL
        index_path = self.output_dir / "index.json"
        with open(index_path, 'w', encoding='utf-8') as f:
            json.dump({
                'total_pages': len(self.visited_urls),
                'urls': sorted(list(self.visited_urls))
            }, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Готово! Загружено {len(self.visited_urls)} страниц")
        print(f"  HTML файлы: {self.html_dir}")
        print(f"  Markdown файлы: {self.md_dir}")
        print(f"  Индекс: {index_path}")

if __name__ == "__main__":
    downloader = RAGflowDocsDownloader()
    downloader.download_all()

