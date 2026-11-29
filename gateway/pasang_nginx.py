# Menyisipkan blok mitra ke gateway/nginx.conf (aman dijalankan ulang). Jalankan dari folder Edvanta di STB:
#   python3 gateway/pasang_nginx.py
import pathlib, shutil, sys
conf = pathlib.Path('gateway/nginx.conf')
snip = pathlib.Path('gateway/nginx_partner.conf').read_text()
# buang baris petunjuk di bagian atas snippet (yang diawali '#')
body = '\n'.join(l for l in snip.splitlines() if not l.startswith('# TEMPEL') and not l.startswith('# tepat')) + '\n'
text = conf.read_text()
if '/api/partner/history/' in text:
    sys.exit('Sudah terpasang, tidak ada yang diubah.')
marker = '# Butuh X-API-Key atau Bearer token'
if marker not in text:
    sys.exit('Penanda tidak ditemukan. Tempel isi nginx_partner.conf manual sebelum "location /api/classes".')
shutil.copy(conf, 'gateway/nginx.conf.bak')
i = text.index(marker)
i = text.rfind('\n', 0, i) + 1
conf.write_text(text[:i] + body + '\n' + text[i:])
print('Terpasang. Cadangan: gateway/nginx.conf.bak')
