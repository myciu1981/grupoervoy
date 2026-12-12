"""Adresy, kolejność materiałów i drobne teksty interfejsu, których nie ma w plikach Word."""

SITE = 'https://ervoy.mx'
LANGS = ['pl', 'es', 'en']
DEFAULT = 'pl'            # polski pod adresem głównym, pozostałe języki w podkatalogach
X_DEFAULT = 'en'          # hreflang x-default: angielski dla użytkowników spoza PL/ES/EN (np. producenci z Niemiec czy Włoch)
PREFIX = {'pl': '', 'es': 'es/', 'en': 'en/'}
HTML_LANG = {'pl': 'pl', 'es': 'es-MX', 'en': 'en'}
# hreflang z regionem: polski dla Polski, hiszpański dla Meksyku, angielski dla wszystkich (x-default też EN)
HREFLANG = {'pl': 'pl-PL', 'es': 'es-MX', 'en': 'en'}
OG_LOCALE = {'pl': 'pl_PL', 'es': 'es_MX', 'en': 'en_US'}

# klucz strony -> ścieżka w każdym języku (bez prefiksu języka)
ROUTES = {
    'home':      {'pl': '', 'es': '', 'en': ''},
    'uslugi':    {'pl': 'uslugi/', 'es': 'servicios/', 'en': 'services/'},
    'u1':        {'pl': 'uslugi/badanie-rynku/', 'es': 'servicios/estudio-de-mercado/', 'en': 'services/market-research/'},
    'u2':        {'pl': 'uslugi/przygotowanie-produktu/', 'es': 'servicios/preparacion-de-producto/', 'en': 'services/product-compliance/'},
    'u3':        {'pl': 'uslugi/reprezentacja/', 'es': 'servicios/representacion/', 'en': 'services/representation/'},
    'u4':        {'pl': 'uslugi/import-i-logistyka/', 'es': 'servicios/importacion-y-logistica/', 'en': 'services/import-and-logistics/'},
    'u5':        {'pl': 'uslugi/dystrybutorzy/', 'es': 'servicios/distribuidores/', 'en': 'services/distributors/'},
    'u6':        {'pl': 'uslugi/targi-i-promocja/', 'es': 'servicios/ferias-y-promocion/', 'en': 'services/trade-shows/'},
    'proces':    {'pl': 'jak-pracujemy/', 'es': 'como-trabajamos/', 'en': 'how-we-work/'},
    'wiedza':    {'pl': 'baza-wiedzy/', 'es': 'conocimiento/', 'en': 'knowledge/'},
    'wiedza.akt': {'pl': 'baza-wiedzy/aktualnosci/', 'es': 'conocimiento/novedades/', 'en': 'knowledge/updates/'},
    'art.1':     {'pl': 'baza-wiedzy/pierwsze-kroki/', 'es': 'conocimiento/primeros-pasos/', 'en': 'knowledge/first-steps/'},
    'art.2':     {'pl': 'baza-wiedzy/normy-nom/', 'es': 'conocimiento/normas-nom/', 'en': 'knowledge/nom-standards/'},
    'art.3':     {'pl': 'baza-wiedzy/kod-taryfowy/', 'es': 'conocimiento/fraccion-arancelaria/', 'en': 'knowledge/tariff-code/'},
    'art.4':     {'pl': 'baza-wiedzy/importer/', 'es': 'conocimiento/importador/', 'en': 'knowledge/importer/'},
    'art.5':     {'pl': 'baza-wiedzy/pochodzenie-i-clo/', 'es': 'conocimiento/origen-y-aranceles/', 'en': 'knowledge/origin-and-duties/'},
    'art.6':     {'pl': 'baza-wiedzy/etykieta-zywnosci/', 'es': 'conocimiento/etiquetado-de-alimentos/', 'en': 'knowledge/food-labelling/'},
    'art.7':     {'pl': 'baza-wiedzy/posiadacz-certyfikatu-nom/', 'es': 'conocimiento/titular-del-certificado-nom/', 'en': 'knowledge/nom-certificate-holder/'},
    'art.8':     {'pl': 'baza-wiedzy/eksport-do-meksyku/', 'es': 'conocimiento/exportar-a-mexico/', 'en': 'knowledge/exporting-to-mexico/'},
    'akt.1':     {'pl': 'baza-wiedzy/zmiany-celne-2026/', 'es': 'conocimiento/reforma-aduanera-2026/', 'en': 'knowledge/customs-reform-2026/'},
    'zas.targi': {'pl': 'baza-wiedzy/targi/', 'es': 'conocimiento/ferias/', 'en': 'knowledge/trade-shows/'},
    'zas.slownik': {'pl': 'baza-wiedzy/slownik/', 'es': 'conocimiento/glosario/', 'en': 'knowledge/glossary/'},
    'marki':     {'pl': 'nasze-marki/', 'es': 'nuestras-marcas/', 'en': 'our-brands/'},
    'onas':      {'pl': 'o-nas/', 'es': 'nosotros/', 'en': 'about/'},
    'kontakt':   {'pl': 'kontakt/', 'es': 'contacto/', 'en': 'contact/'},
    'polityka':  {'pl': 'polityka-prywatnosci/', 'es': 'aviso-de-privacidad/', 'en': 'privacy/'},
}

ARTICLES = ['art.8', 'art.1', 'art.2', 'art.3', 'art.4', 'art.5', 'art.6', 'art.7']
UPDATES = ['akt.1']
# strony tylko w wybranych językach (art.8 pisany pod polskiego eksportera: VAT 0%, IE-599, EORI).
# Przełącznik języka prowadzi wtedy do bazy wiedzy w danym języku, hreflang i sitemap pomijają brakujące wersje.
ONLY_LANGS = {'art.8': ('pl',)}

# schema.org Organization.knowsAbout - tematy, o których firma pisze i w których pracuje
KNOWS_ABOUT = {
    'pl': ['eksport do Meksyku', 'eksport z Polski do Meksyku', 'rynek meksykański', 'normy meksykańskie NOM',
           'etykiety w Meksyku', 'import do Meksyku', 'kod taryfowy', 'dystrybutorzy w Meksyku', 'targi w Meksyku'],
    'es': ['exportación de Europa a México', 'importación a México', 'normas oficiales mexicanas NOM', 'etiquetado',
           'fracción arancelaria', 'distribuidores en México', 'ferias en México', 'productos europeos en México'],
    'en': ['exporting to Mexico', 'Mexican market entry', 'Mexican NOM standards', 'labelling in Mexico',
           'import to Mexico', 'tariff classification', 'distributors in Mexico', 'trade shows in Mexico'],
}

RESOURCES = ['zas.targi', 'zas.slownik']
SERVICES = ['u1', 'u2', 'u3', 'u4', 'u5', 'u6']

# profil firmy w LinkedIn (stopka, schema.org sameAs, llms.txt)
LINKEDIN = 'https://www.linkedin.com/company/ervoy/'

WHATSAPP = {'pl': 'kontakt.osoba1', 'es': 'kontakt.osoba2', 'en': 'kontakt.osoba2'}

UI = {
    'pl': {
        'skip': 'Przejdź do treści', 'menu': 'Menu', 'nav': 'Nawigacja główna', 'langs': 'Wybór języka',
        'lang_names': {'pl': 'Polski', 'es': 'Español', 'en': 'English'},
        'home': 'Strona główna', 'tabs': 'Działy bazy wiedzy', 'more': 'Czytaj dalej',
        'fairs_cols': ['Termin', 'Targi', 'Branża', 'Dla kogo'], 'fairs_industry': 'Branża', 'fairs_city': 'Miasto',
        'all': 'Wszystkie', 'rec': 'Polecamy', 'new_tab': 'otwiera się w nowej karcie',
        'count': ['Pokazujemy {n} imprezę.', 'Pokazujemy {n} imprezy.', 'Pokazujemy {n} imprez.'],
        'fairs_empty': 'Brak nadchodzących targów dla wybranych filtrów. Wybierz inną branżę albo miasto.', 'fairs_upcoming': 'Nadchodzące targi', 'fairs_past': 'Minione targi',
        'gl_search': 'Szukaj w słowniku', 'gl_placeholder': 'np. pedimento, NOM, importer', 'gl_empty': 'Nie znaleźliśmy takiego hasła.',
        'foot_services': 'Usługi', 'foot_company': 'Firma', 'foot_contact': 'Kontakt',
        'privacy_pending': 'Polityka prywatności jest w przygotowaniu i pojawi się tu wkrótce. Jeśli masz pytania o to, jak przetwarzamy dane, napisz na info@ervoy.mx.',
        'privacy_h1': 'Polityka prywatności',
        'call': 'Zadzwoń', 'write': 'Napisz e-mail', 'whatsapp': 'Napisz na WhatsApp', 'address': 'Adres',
        'updated': 'Aktualizacja:', 'or_email': 'albo napisz na', 'on_page': 'Na tej stronie', 'time_now': 'Godzina teraz', 'loc_pl': 'w Polsce', 'loc_mty': 'w Monterrey', 'related': 'Inne usługi', 'svc_nav': 'Usługi ERVOY', 'aside_cta': 'Pierwsza rozmowa jest bezpłatna. Opowiedz nam o produkcie, a powiemy, od czego zacząć.', 'svc_short': ['Badanie rynku', 'Przygotowanie produktu', 'Reprezentacja', 'Import i logistyka', 'Dystrybutorzy', 'Targi i promocja'],
        'facts': [('Monterrey', 'Siedziba spółki w stanie Nuevo León'), ('Meksyk i Polska', 'Zespół po obu stronach Atlantyku'), ('{n} targów', 'W naszym kalendarzu, z terminem, miastem i opisem, dla kogo są'), ('3 marki siostrzane', 'Simple Made Blinds Mexico, Polaca Foods i Navium w GRUPO VOES')],
    },
    'es': {
        'skip': 'Ir al contenido', 'menu': 'Menú', 'nav': 'Navegación principal', 'langs': 'Idioma',
        'lang_names': {'pl': 'Polski', 'es': 'Español', 'en': 'English'},
        'home': 'Inicio', 'tabs': 'Secciones', 'more': 'Leer más',
        'fairs_cols': ['Fecha', 'Feria', 'Industria', 'Para quién'], 'fairs_industry': 'Industria', 'fairs_city': 'Ciudad',
        'all': 'Todas', 'rec': 'Recomendada', 'new_tab': 'se abre en una pestaña nueva',
        'count': ['Mostramos {n} feria.', 'Mostramos {n} ferias.', 'Mostramos {n} ferias.'],
        'fairs_empty': 'No hay próximas ferias con estos filtros. Pruebe con otra industria o ciudad.', 'fairs_upcoming': 'Próximas ferias', 'fairs_past': 'Ferias pasadas',
        'gl_search': 'Buscar en el glosario', 'gl_placeholder': 'p. ej. pedimento, NOM, importador', 'gl_empty': 'No encontramos ese término.',
        'foot_services': 'Servicios', 'foot_company': 'Empresa', 'foot_contact': 'Contacto',
        'privacy_pending': 'Estamos preparando nuestro aviso de privacidad y lo publicaremos aquí en breve. Si tiene dudas sobre el tratamiento de sus datos, escríbanos a info@ervoy.mx.',
        'privacy_h1': 'Aviso de privacidad',
        'call': 'Llamar', 'write': 'Enviar correo', 'whatsapp': 'Escribir por WhatsApp', 'address': 'Dirección',
        'updated': 'Actualizado:', 'or_email': 'o escríbanos a', 'on_page': 'En esta página', 'time_now': 'Hora actual', 'loc_pl': 'en Polonia', 'loc_mty': 'en Monterrey', 'related': 'Otros servicios', 'svc_nav': 'Servicios de ERVOY', 'aside_cta': 'La primera conversación es gratuita. Cuéntenos de su producto y le decimos por dónde empezar.', 'svc_short': ['Estudio de mercado', 'Preparación de producto', 'Representación', 'Importación y logística', 'Distribuidores', 'Ferias y promoción'],
        'facts': [('Monterrey', 'Sede de la empresa en Nuevo León'), ('México y Polonia', 'Equipo a ambos lados del Atlántico'), ('{n} ferias', 'En nuestro calendario, con fecha, ciudad y para quién es cada una'), ('3 marcas hermanas', 'Simple Made Blinds Mexico, Polaca Foods y Navium, de GRUPO VOES')],
    },
    'en': {
        'skip': 'Skip to content', 'menu': 'Menu', 'nav': 'Main navigation', 'langs': 'Language',
        'lang_names': {'pl': 'Polski', 'es': 'Español', 'en': 'English'},
        'home': 'Home', 'tabs': 'Sections', 'more': 'Read more',
        'fairs_cols': ['Dates', 'Trade show', 'Industry', 'Who it is for'], 'fairs_industry': 'Industry', 'fairs_city': 'City',
        'all': 'All', 'rec': 'Recommended', 'new_tab': 'opens in a new tab',
        'count': ['Showing {n} trade show.', 'Showing {n} trade shows.', 'Showing {n} trade shows.'],
        'fairs_empty': 'No upcoming trade shows match these filters. Try another industry or city.', 'fairs_upcoming': 'Upcoming trade shows', 'fairs_past': 'Past trade shows',
        'gl_search': 'Search the glossary', 'gl_placeholder': 'e.g. pedimento, NOM, importer', 'gl_empty': 'We could not find that term.',
        'foot_services': 'Services', 'foot_company': 'Company', 'foot_contact': 'Contact',
        'privacy_pending': 'Our privacy notice is being prepared and will be published here shortly. If you have questions about how we handle personal data, write to info@ervoy.mx.',
        'privacy_h1': 'Privacy notice',
        'call': 'Call', 'write': 'Send an email', 'whatsapp': 'Message on WhatsApp', 'address': 'Address',
        'updated': 'Updated:', 'or_email': 'or email', 'on_page': 'On this page', 'time_now': 'Local time', 'loc_pl': 'in Poland', 'loc_mty': 'in Monterrey', 'related': 'Other services', 'svc_nav': 'ERVOY services', 'aside_cta': 'The first conversation is free. Tell us about your product and we will tell you where to start.', 'svc_short': ['Market research', 'Product preparation', 'Representation', 'Import and logistics', 'Distributors', 'Trade shows'],
        'facts': [('Monterrey', 'Head office in Nuevo León'), ('Mexico and Poland', 'A team on both sides of the Atlantic'), ('{n} trade shows', 'In our calendar, with dates, city and who each one is for'), ('3 sister brands', 'Simple Made Blinds Mexico, Polaca Foods and Navium, part of GRUPO VOES')],
    },
}

# weryfikacja Bing Webmaster Tools (metatag + BingSiteAuth.xml) i klucz IndexNow (plik /<klucz>.txt)
BING_VERIFY = '45E37E2A0C91967ED7B6F8D8DC9996F7'
INDEXNOW_KEY = '77caba8e6fd178824cccadaba9186c12'


# Podstawa prawna w artykułach: nazwa aktu -> oficjalny tekst. Ustawy z serwisu Izby Deputowanych (tekst
# ujednolicony), akty z datą - wydanie DOF z tego dnia. Adresy sprawdzone 04.10.2026. Bez linku zostają
# pozycje, których adresu nie dało się potwierdzić (decyzja 2/2000, dekret z 29.12.2025, Anexo 2.4.1, RGCE).
_DIP = 'https://www.diputados.gob.mx/LeyesBiblio/pdf/'
_DOF = 'https://dof.gob.mx/index.php?year={}&month={}&day={}'
_START = r'(?:^|(?<=; ))'
LEGAL_LINKS = [
    (r'^Decreto por el que se reforman, adicionan y derogan diversas disposiciones de la Ley Aduanera', _DOF.format(2025, 11, 19)),
    (_START + r'Ley Aduanera', _DIP + 'LAdua.pdf'),
    (_START + r'Ley de Infraestructura de la Calidad', _DIP + 'LICal_010720.pdf'),
    (_START + r'Ley de los Impuestos Generales de Importación y de Exportación', _DIP + 'LIGIE_2022.pdf'),
    (r'(?<=; )LIGIE', _DIP + 'LIGIE_2022.pdf'),
    (_START + r'Ley del IEPS', _DIP + 'LIEPS.pdf'),
    (_START + r'Ley del IVA', _DIP + 'LIVA.pdf'),
    (_START + r'Código Fiscal de la Federación', _DIP + 'CFF.pdf'),
    (r'^NOM-051-SCFI/SSA1-2010', _DOF.format(2020, 3, 27)),
    (r'^Acuerdo (?:z|del|of) 10[./]07[./]2020 \(DOF\)', _DOF.format(2020, 7, 10)),
    (r'^Acuerdo (?:z|del|of) 31[./]08[./]2022 \(DOF\)', _DOF.format(2022, 8, 31)),
    (r'^(?:Wytyczne dotyczące żywności w szkołach|Lineamientos para la alimentación en escuelas|Guidelines on food in schools)'
     r' \(DOF 30[./]09[./]2024\)', _DOF.format(2024, 9, 30)),
]

