#!/usr/bin/env python3
"""Genera el canal de cambios del sitio (Atom) a partir de novedades.json.

Los libros se corrigen y la edición vigente es la del sitio: el canal es la
forma de enterarse sin dejar ningún dato. La fuente es site/novedades.json, una
entrada por cambio que un lector querría conocer, con su texto en español y en
inglés. Salen dos canales espejo: /feed.xml (EN) y /es/feed.xml (ES).

Corre sobre el sitio YA ENSAMBLADO y retira novedades.json del artefacto.
Falla si una entrada no trae los dos idiomas, si un id se repite o si una
fecha no es AAAA-MM-DD.
"""
import datetime, json, os, sys, xml.sax.saxutils as sx

SITE = 'https://agencydomains.org'
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
src = os.path.join(root, 'novedades.json')
items = json.load(open(src, encoding='utf-8'))
if not items:
    sys.exit('gen-feed: novedades.json no trae ninguna entrada')

vistos = set()
for it in items:
    if it['id'] in vistos:
        sys.exit('gen-feed: id repetido: %s' % it['id'])
    vistos.add(it['id'])
    datetime.date.fromisoformat(it['fecha'])
    for lang in ('es', 'en'):
        for campo in ('titulo', 'texto', 'url'):
            if not it.get(lang, {}).get(campo):
                sys.exit('gen-feed: a «%s» le falta %s.%s' % (it['id'], lang, campo))
        if not it[lang]['url'].startswith('/'):
            sys.exit('gen-feed: la url de «%s» (%s) debe ser una ruta del sitio' % (it['id'], lang))

items.sort(key=lambda it: it['fecha'], reverse=True)
CANAL = {
    'es': ('/es/feed.xml', '/es/', 'AgencyDomains · cambios',
           'Cambios en los libros del Mundo Agentivo. La edición vigente es la de agencydomains.org.'),
    'en': ('/feed.xml', '/', 'AgencyDomains · changes',
           'Changes to the books of the Agentive World. The current edition is the one at agencydomains.org.'),
}
e = sx.escape
for lang, (ruta, home, titulo, sub) in CANAL.items():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="%s">' % lang,
           '  <title>%s</title>' % e(titulo),
           '  <subtitle>%s</subtitle>' % e(sub),
           '  <id>%s%s</id>' % (SITE, ruta),
           '  <link rel="self" type="application/atom+xml" href="%s%s"/>' % (SITE, ruta),
           '  <link rel="alternate" type="text/html" href="%s%s"/>' % (SITE, home),
           '  <updated>%sT00:00:00Z</updated>' % items[0]['fecha'],
           '  <author><name>César Obach-Renner</name></author>']
    for it in items:
        t = it[lang]
        out += ['  <entry>',
                '    <title>%s</title>' % e(t['titulo']),
                '    <id>%s/#%s-%s</id>' % (SITE, it['id'], lang),
                '    <link rel="alternate" type="text/html" href="%s%s"/>' % (SITE, t['url']),
                '    <updated>%sT00:00:00Z</updated>' % it['fecha'],
                '    <summary>%s</summary>' % e(t['texto']),
                '  </entry>']
    out.append('</feed>')
    dest = os.path.join(root, ruta.lstrip('/'))
    open(dest, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('gen-feed: %s (%d entradas)' % (ruta, len(items)))
os.remove(src)
