"""Public copy for the staging site. Each pair is Czech, English."""

PAGES = {
    # key: (filename without extension in English, labels, titles, descriptions)
    'index': ('index', ('Domů', 'Home'),
              ('Koktejlový catering a mobilní bar v Praze a po celé ČR',
               'Cocktail catering and mobile bar in Prague and across Czechia'),
              ('Přivezeme mobilní bar, sklo i barmany. Připravíme koktejlové menu pro vaši značku, firemní večírek, svatbu nebo soukromou oslavu.',
               'A mobile cocktail bar with glassware, bartenders and a menu tailored to your brand launch, company event, wedding or private celebration.')),
    'znacky': ('brands', ('Značky a VIP', 'Brands & VIP'),
               ('Koktejly pro značky a VIP akce', 'Cocktails for brands and VIP events'),
               ('Pro otevření butiku nebo představení kolekce navrhneme koktejl, který ladí s barvami značky i s prostorem.',
                'For a boutique opening or a collection launch, we design a drink that reflects your colours and fits the setting.')),
    'firmy': ('corporate', ('Firemní akce', 'Corporate events'),
              ('Koktejlový bar na firemní akci', 'Cocktail bar for corporate events'),
              ('Naplánujeme první přípitek i večerní bar podle programu konference, galavečera nebo firemního večírku.',
               'From the opening toast to the evening bar, we plan service around your conference, gala or team party.')),
    'svatby': ('weddings', ('Svatby', 'Weddings'),
               ('Koktejlový bar na svatbu', 'Wedding cocktail bar'),
               ('Co jste pili na prvním rande? Z oblíbených chutí vás dvou sestavíme svatební menu a připravíme přípitek po obřadu.',
                'What did you order on your first date? We build a menu around your favourite flavours and prepare a toast for after the ceremony.')),
    'oslavy': ('private', ('Soukromé oslavy', 'Private parties'),
               ('Mobilní bar na soukromou oslavu', 'Mobile bar for private parties'),
               ('U vás doma, na zahradě nebo v pronajatém prostoru. Přivezeme bar i sklo a postaráme se o hosty od prvního drinku.',
                'At home, in the garden or at a venue you love. We bring the bar and glassware and look after your guests from the first drink.')),
    'sluzby': ('services', ('Služby', 'Services'),
               ('Barové služby a zážitky', 'Bar services and experiences'),
               ('Vyberte si celý bar, přípitek na uvítanou nebo koktejlový workshop. Jednotlivé služby můžete kombinovat.',
                'Choose a full bar, a welcome drink or a hands-on cocktail workshop. Combine services to suit your event.')),
    'menu': ('cocktails', ('Koktejly', 'Cocktails'),
             ('Autorské koktejly', 'Signature cocktails'),
             ('Ochutnávka z našeho menu. Vyberte si oblíbené chutě, doplníme je o klasiku i nealkoholické koktejly.',
              'A taste of our signature menu. Pick your favourite flavours and we’ll add classics and alcohol-free cocktails to the selection.')),
    'realizace': ('work', ('Realizace', 'Our work'),
                  ('Vybrané realizace', 'Selected events'),
                  ('Komorní setkání v butiku i večírek pro 150 hostů. Podívejte se, jak se liší menu a servis na dvou pražských akcích.',
                   'An intimate gathering in a boutique and a party for 150. See how the menus and service differed at two events in Prague.')),
    'poptavka': ('enquiry', ('Poptávka', 'Enquiry'),
                 ('Jakou akci plánujete?', 'What are you planning?'),
                 ('Stačí pár údajů. Podle termínu, místa a počtu hostů vám navrhneme rozsah baru a připravíme cenovou nabídku.',
                  'A few details are enough. Your date, venue and guest count help us plan the bar and prepare a tailored quote.')),
}

# Hero image, display heading and selected service IDs for each event.
EVENTS = {
    'znacky': ('media/brands.webp', ('Bar pro vaši|značku', 'A bar for|your brand'), ('print', 'welcome', 'bar')),
    'firmy': ('media/pour.webp', ('Firemní|akce', 'Corporate|events'), ('welcome', 'bar', 'workshop')),
    'svatby': ('media/wedding.webp', ('Svatební|bar', 'Wedding|bar'), ('welcome', 'print', 'zero')),
    'oslavy': ('flavourb2', ('Soukromé|oslavy', 'Private|parties'), ('bar', 'bubble', 'workshop')),
}

SERVICES = {
    'bar': (('Koktejlový bar na klíč', 'Full-service cocktail bar'), 'BAR MAIN BLACK',
            ('Přivezeme barovou stanici, led, suroviny a sklo. Naši barmani připraví místo před příchodem hostů a po akci vše odvezou.',
             'We bring the bar, ice, ingredients and glassware. Our bartenders set up before guests arrive and pack everything away afterwards.')),
    'welcome': (('Přípitek na uvítanou', 'Welcome drinks'), 'wz3',
                ('Při příchodu hostům nabídneme sklenku prosecca nebo nealkoholický přípitek. Servis načasujeme podle příchodu hostů či konce obřadu.',
                 'Greet guests with a glass of prosecco or an alcohol-free toast. We time service to arrivals or the end of the ceremony.')),
    'print': (('Potisk koktejlů', 'Cocktail printing'), 'printp2',
              ('Pomocí Print Pen přeneseme logo, iniciály nebo krátký vzkaz na pěnu koktejlu. Předem spolu vybereme motiv i vhodný drink.',
               'We use a Print Pen to place a logo, initials or a short message on cocktail foam. We’ll choose the design and a suitable drink together.')),
    'bubble': (('Aromatická bublina', 'Aroma bubble'), 'flavourb3',
               ('Na sklenici vytvoříme pomocí Flavour Blasteru bublinu. Když praskne, uvolní vůni, kterou jsme vybrali ke koktejlu.',
                'A Flavour Blaster creates a bubble on the rim of the glass. When it bursts, it releases an aroma chosen to complement the drink.')),
    'workshop': (('Koktejlový workshop', 'Cocktail workshop'), 'mc1',
                 ('Hosté si za barem vyzkoušejí práci se šejkrem a pod vedením barmana si namíchají vlastní koktejl.',
                  'Guests step behind the bar, learn how to handle a shaker and mix their own cocktails with a bartender.')),
    'zero': (('Nealkoholický bar', 'Zero-proof bar'), 'mc2',
             ('Sestavíme celé menu bez alkoholu nebo zařadíme několik nealkoholických koktejlů vedle vašich oblíbených klasik.',
              'We can build a fully alcohol-free menu or serve a few zero-proof cocktails alongside your favourite classics.')),
}

WORK = [
    ('Jimmy Choo', 'Pařížská', 40,
     ('V pražském butiku jsme pro 40 hostů připravili Dry Martini. Dva číšníci roznášeli koktejly na sladěných podnosech a průběžně doplňovali vodu.',
      'We prepared Dry Martinis for 40 guests at the Prague boutique. Two waiters circulated with matching trays and kept water glasses topped up.')),
    ('H&amp;M', 'Masaryčka', 150,
     ('Na uvítanou jsme podávali prosecco. Pro 150 hostů jsme pak za barem míchali šest druhů koktejlů a na pěnu tiskli motiv značky.',
      'We welcomed guests with prosecco. At the bar, we served six different cocktails for 150 guests and printed the brand’s design on the foam.')),
]

DRINKS = [
    ('Lana’s Kiss', 'LANA s KISS', ('vodka · brusinka · růže · citron', 'vodka · cranberry · rose · lemon')),
    ('Tropics', 'TROPICS', ('gin · marakuja · citron · Sprite', 'gin · passion fruit · lemon · Sprite')),
    ('Galaxy', 'GALAXY', ('vodka · broskev · marakuja · liči · citron', 'vodka · peach · passion fruit · lychee · lemon')),
    ('Cloud', 'CLOUD', ('gin · marakuja · bílek · skořice · citron', 'gin · passion fruit · egg white · cinnamon · lemon')),
    ('Vice &amp; Ice', 'VICE & ICE', ('Passoã · vanilka · citron · prosecco · soda', 'Passoã · vanilla · lemon · prosecco · soda')),
    ('La Prima Notte', 'LA PRIMA NOTTE', ('tequila · agáve · liči · citron', 'tequila · agave · lychee · lemon')),
]

FAQ = [
    (('Přijedete i mimo Prahu?', 'Do you travel outside Prague?'),
     ('Ano, jezdíme po celé České republice. Napište nám obec nebo název místa, ať můžeme do nabídky započítat dopravu.',
      'Yes, we travel across Czechia. Tell us the town or venue so we can include travel in your quote.')),
    (('Co potřebujete na místě?', 'What do you need at the venue?'),
     ('Předem si ověříme přístup pro vykládku, prostor pro bar a možnosti připojení vody a elektřiny. Pomůže nám i fotografie prostoru.',
      'We’ll check unloading access, the space for the bar and the availability of water and power. A photo of the space helps.')),
    (('Jak se určuje cena?', 'How do you calculate the price?'),
     ('Záleží na počtu koktejlů, délce servisu, velikosti týmu, dopravě a vybraných doplňcích. Pokud zatím znáte jen počet hostů, doporučíme vám množství nápojů.',
      'Our quote covers drink quantities, service time, staffing, travel and extras. If you only know your guest count, we can suggest how many drinks to plan for.')),
    (('Můžeme mít menu bez alkoholu?', 'Can we have an alcohol-free menu?'),
     ('Ano. Připravíme nealkoholické menu pro celou akci nebo doplníme jednotlivé drinky bez alkoholu.',
      'Yes. We can make every drink alcohol-free or add zero-proof choices to a mixed menu.')),
]
