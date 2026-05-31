"""
Job Scraper Module
Scrapes jobs from multiple sources
"""

import requests
from bs4 import BeautifulSoup
import logging
from datetime import datetime
import re
import hashlib
from config import CATEGORIES

logger = logging.getLogger(__name__)


class JobScraper:
    """Base class for job scrapers"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    
    def normalize_text(self, text):
        """Clean and normalize text"""
        if not text:
            return ""
        return ' '.join(text.split()).strip()
    
    def generate_job_id(self, title, company, source):
        """Generate unique job ID"""
        raw = f"{title}_{company}_{source}"
        return hashlib.md5(raw.encode()).hexdigest()[:16]


class WuzzufScraper(JobScraper):
    """Scraper for Wuzzuf.net"""
    
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.wuzzuf.net"
    
    def search_jobs(self, keywords, limit=20):
        """Search for jobs by keywords"""
        jobs = []
        
        for keyword in keywords:
            try:
                # Build search URL
                search_url = f"{self.base_url}/search/jobs?a=navbar&q={requests.utils.quote(keyword)}"
                
                response = requests.get(search_url, headers=self.headers, timeout=15)
                
                if response.status_code != 200:
                    logger.warning(f"Wuzzuf: Failed to fetch {keyword}")
                    continue
                
                soup = BeautifulSoup(response.text, 'html.parser')
                job_cards = soup.find_all('div', class_='job-result-card')
                
                for card in job_cards[:limit]:
                    try:
                        title_elem = card.find('h2', class_='job-title')
                        company_elem = card.find('a', class_='company-name')
                        location_elem = card.find('span', class_='location-tag')
                        link_elem = card.find('a', class_='job-title-link')
                        
                        if title_elem and link_elem:
                            job_data = {
                                'job_id': self.generate_job_id(
                                    title_elem.text.strip(),
                                    company_elem.text.strip() if company_elem else "Unknown",
                                    'wuzzuf'
                                ),
                                'title': self.normalize_text(title_elem.text),
                                'company': self.normalize_text(company_elem.text) if company_elem else "غير محدد",
                                'location': self.normalize_text(location_elem.text) if location_elem else "غير محدد",
                                'url': link_elem.get('href', ''),
                                'source': 'wuzzuf',
                                'category': keyword,
                                'posted_date': ''
                            }
                            jobs.append(job_data)
                    except Exception as e:
                        logger.warning(f"Wuzzuf: Error parsing card: {e}")
                        continue
                
                # Be respectful - add delay
                import time
                time.sleep(1)
                
            except Exception as e:
                logger.error(f"Wuzzuf: Error searching '{keyword}': {e}")
                continue
        
        return jobs


class LinkedInScraper(JobScraper):
    """Scraper for LinkedIn Jobs (mock implementation)"""
    
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.linkedin.com/jobs"
    
    def search_jobs(self, keywords, limit=20):
        """
        Search for jobs by keywords
        Note: LinkedIn requires authentication for most features
        This is a simplified implementation
        """
        jobs = []
        
        for keyword in keywords:
            try:
                search_url = f"{self.base_url}/search/?keywords={requests.utils.quote(keyword)}"
                
                response = requests.get(search_url, headers=self.headers, timeout=15)
                
                if response.status_code != 200:
                    logger.warning(f"LinkedIn: Failed to fetch {keyword}")
                    continue
                
                soup = BeautifulSoup(response.text, 'html.parser')
                job_cards = soup.find_all('div', class_='job-search-card')
                
                for card in job_cards[:limit]:
                    try:
                        title_elem = card.find('h3', class_='job-search-card__title')
                        company_elem = card.find('a', class_='job-search-card__company-name')
                        location_elem = card.find('span', class_='job-search-card__location')
                        link_elem = card.find('a', class_='job-search-card__link')
                        
                        if title_elem and link_elem:
                            job_data = {
                                'job_id': self.generate_job_id(
                                    title_elem.text.strip(),
                                    company_elem.text.strip() if company_elem else "Unknown",
                                    'linkedin'
                                ),
                                'title': self.normalize_text(title_elem.text),
                                'company': self.normalize_text(company_elem.text) if company_elem else "غير محدد",
                                'location': self.normalize_text(location_elem.text) if location_elem else "غير محدد",
                                'url': f"https://www.linkedin.com{link_elem.get('href', '')}",
                                'source': 'linkedin',
                                'category': keyword,
                                'posted_date': ''
                            }
                            jobs.append(job_data)
                    except Exception as e:
                        logger.warning(f"LinkedIn: Error parsing card: {e}")
                        continue
                
                import time
                time.sleep(2)
                
            except Exception as e:
                logger.error(f"LinkedIn: Error searching '{keyword}': {e}")
                continue
        
        return jobs


class ForasnaScraper(JobScraper):
    """Scraper for Forasna.com"""
    
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.forasna.com"
    
    def search_jobs(self, keywords, limit=20):
        """Search for jobs by keywords"""
        jobs = []
        
        for keyword in keywords:
            try:
                search_url = f"{self.base_url}/jobs?search={requests.utils.quote(keyword)}"
                
                response = requests.get(search_url, headers=self.headers, timeout=15)
                
                if response.status_code != 200:
                    logger.warning(f"Forasna: Failed to fetch {keyword}")
                    continue
                
                soup = BeautifulSoup(response.text, 'html.parser')
                job_cards = soup.find_all('div', class_='job-card')
                
                for card in job_cards[:limit]:
                    try:
                        title_elem = card.find('h3', class_='job-title')
                        company_elem = card.find('span', class_='company-name')
                        location_elem = card.find('span', class_='location')
                        link_elem = card.find('a', class_='job-link')
                        
                        if title_elem and link_elem:
                            job_data = {
                                'job_id': self.generate_job_id(
                                    title_elem.text.strip(),
                                    company_elem.text.strip() if company_elem else "Unknown",
                                    'forasna'
                                ),
                                'title': self.normalize_text(title_elem.text),
                                'company': self.normalize_text(company_elem.text) if company_elem else "غير محدد",
                                'location': self.normalize_text(location_elem.text) if location_elem else "غير محدد",
                                'url': self.base_url + link_elem.get('href', ''),
                                'source': 'forasna',
                                'category': keyword,
                                'posted_date': ''
                            }
                            jobs.append(job_data)
                    except Exception as e:
                        logger.warning(f"Forasna: Error parsing card: {e}")
                        continue
                
                import time
                time.sleep(1)
                
            except Exception as e:
                logger.error(f"Forasna: Error searching '{keyword}': {e}")
                continue
        
        return jobs


def scrape_all_jobs():
    """Scrape jobs from all sources for all categories"""
    all_jobs = []
    
    # Initialize scrapers
    scrapers = {
        'wuzzuf': WuzzufScraper(),
        # 'linkedin': LinkedInScraper(),  # Uncomment when ready
        # 'forasna': ForasnaScraper()     # Uncomment when ready
    }
    
    # Collect all keywords from categories
    all_keywords = set()
    for cat_data in CATEGORIES.values():
        all_keywords.update(cat_data['keywords'])
    
    # Scrape from each source
    for source, scraper in scrapers.items():
        print(f"🔍 Scraping from {source}...")
        try:
            jobs = scraper.search_jobs(list(all_keywords), limit=30)
            print(f"   Found {len(jobs)} jobs")
            all_jobs.extend(jobs)
        except Exception as e:
            print(f"   Error: {e}")
    
    return all_jobs


def scrape_category_jobs(category_id):
    """Scrape jobs for a specific category"""
    if category_id not in CATEGORIES:
        return []
    
    cat_data = CATEGORIES[category_id]
    keywords = cat_data['keywords']
    
    scraper = WuzzufScraper()  # Default scraper
    return scraper.search_jobs(keywords, limit=20)


if __name__ == '__main__':
    # Test scraper
    jobs = scrape_all_jobs()
    print(f"\n📊 Total jobs scraped: {len(jobs)}")