"""Rebuild the 2017 and 2018 archives offline from the committed site snapshots."""
import hashlib
import json
from pathlib import Path
import runpy
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.bundle/conference-import'))
from bs4 import BeautifulSoup

renderer = runpy.run_path(str(Path(__file__).with_name('conference-pages.py')))
url = renderer['url']


def page_body(year, key, record, files, routes):
    # Only use the article. The archive supplies its own header, menu and footer.
    soup = BeautifulSoup(record['html'], 'html.parser')
    section = soup.select_one('.main > section')
    body = BeautifulSoup(section.decode_contents(), 'html.parser')
    if '{{' in str(body) or '{%' in str(body):
        raise ValueError(f'Unexpected Liquid markup in {record["source"]}')
    for frame in body.select('iframe[src^="https://www.google.com/maps/"]'):
        venue = {2017: 'College of Management, Rishon LeZion',
                 2018: 'Bar-Shira Auditorium, Tel Aviv University'}[year]
        link = body.new_tag('a', href='https://www.google.com/maps/search/?api=1&query=' + quote(venue))
        link.string = 'View venue on Google Maps'
        frame.replace_with(link)
    for node in body.select('script, iframe, [id^="eventbrite-widget-container"]'):
        node.decompose()
    for button in body.select('img[src^="https://www.eventbrite.com/"]'):
        button.replace_with(button['alt'])
    for link in body.select('a[href]'):
        href = link['href']
        if href.startswith('/cdn-cgi/'):
            # Use the original Markdown contact in place of the Cloudflare wrapper.
            link['href'] = record['contact']
        elif href.rstrip('/') == 'https://2017.appsecil.org':
            link['href'] = url('/2017/')
        elif not href.startswith(('http:', 'https:', 'mailto:', '#', '/assets/')):
            link['href'] = url(routes[href.strip('/')])

    if key == 'index':
        body.insert(0, body.new_tag('img', src='assets/img/AppSecIL_logo.png',
                                    alt=f'AppSec Israel {year}'))
        if year == 2018:
            body.insert(1, body.new_tag('img', src='assets/img/TAU_logo.png',
                                        alt='Hosted by Tel Aviv University', width='180'))
    if key == 'Register':
        notice = body.new_tag('p')
        notice.string = f'This is the archived registration page for {year}. Registration is closed.'
        body.insert(0, notice)
    heading = body.find(['h1', 'h2'])
    if heading and heading.get_text(strip=True) == record['title']:
        heading.decompose()
    for heading in body.select('h1'):
        heading.name = 'h2'
    for node in body.select('img, a[href^="/assets/"]'):
        attr = 'src' if node.name == 'img' else 'href'
        path = node[attr].lstrip('/')
        if path not in files:
            raise ValueError(f'Missing asset {path}')
        node[attr] = url(f'/assets/conferences/{year}/' + quote(path.removeprefix('assets/')))
        if '/Sponsors/' in path:
            node['loading'] = 'lazy'
        if node.name == 'img' and not node.has_attr('alt'):
            node['alt'] = node.parent.get('title', Path(path).stem.replace('_', ' '))
    return body


def archive(year):
    directory = ROOT / 'assets/conferences' / str(year)
    data = json.loads((directory / 'source.json').read_text(encoding='utf-8'))
    for path, checksum in data['files'].items():
        asset = directory / path.removeprefix('assets/')
        if hashlib.sha256(asset.read_bytes()).hexdigest() != checksum:
            raise ValueError(f'Checksum mismatch for {asset}')
    routes = {key: f'/{year}/{key.lower()}/' for key in data['pages']}
    routes['index'] = f'/{year}/'
    parts = []
    for key, record in data['pages'].items():
        body = page_body(year, key, record, data['files'], routes)
        parts.append((record['title'], '' if key == 'index' else key.lower(), body))

    def attribution(body):
        source = data['repository'] + '/tree/' + data['revision']
        snapshot = url(f'/assets/conferences/{year}/source.json')
        return f'''<p>Preserved from the <a href="{source}">OWASP AppSec Israel {year} site</a>. <a href="{snapshot}">Source snapshot</a>.</p>
<p>Images and documents are hosted locally. Schedules and other external links depend on their original hosts.</p>'''

    pages = renderer['render_parts'](ROOT, year, f'AppSec Israel {year}', parts, attribution)
    print(f"{year}: {len(pages)} pages, {len(data['files'])} verified files")


if __name__ == '__main__':
    for year in (2017, 2018):
        archive(year)
