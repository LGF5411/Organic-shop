# Данные концепта Organic Shop «Витрина десертов». Цены — из подключённого магазина (dev-копия каталога, My Store), сверить с organic-shop.com.
BASE = 'https://lgf5411.github.io/Organic-shop/'

# какой файл брать, если у товара несколько картинок (handle -> image id из имени файла)
IMG_PICK = {'ho-ho-holiday-beauty-bundle': '', 'silky-milky-coconut-beauty-set': '', 'scruboholic-full-collection-beauty-set': ''}
IMG_PICK = {k: v for k, v in IMG_PICK.items() if v}

# name, type, price, base (sugar/salt/other/?), need, claim
P = {
 'gingerbread-body-scrub': ('Gingerbread Body Scrub', 'scrub', 5.50, '?', 'season', 'Christmas edition'),
 'christmas-cookies-body-scrub': ('Christmas Cookies Body Scrub', 'scrub', 5.50, '?', 'season', 'Christmas edition'),
 'candy-cane-body-scrub': ('Candy Cane Body Scrub', 'scrub', 5.50, '?', 'season', 'Christmas edition'),
 'pumpkin-spice-latte-brown-sugar-scrub': ('Pumpkin Spice Latte Brown Sugar Scrub', 'scrub', 5.50, 'sugar', 'season', 'Autumn edition'),
 'chewy-body-scrub-salted-caramel': ('Salted Caramel Chewy Body Scrub', 'scrub', 5.50, '?', 'season', 'Chewy texture'),
 'matcha-mojito-body-scrub-refreshing': ('Matcha Mojito Body Scrub', 'scrub', 5.50, 'salt', 'dull', 'Refreshing'),
 'raspberry-body-scrub-renewing': ('Renewing Body Scrub Raspberry', 'scrub', 5.50, 'sugar', 'rough', 'Renewing'),
 'coconut-body-scrub-hydrating': ('Hydrating Body Scrub Coconut', 'scrub', 5.50, 'sugar', 'dry', 'Hydrating'),
 'blackberry-body-scrub-polishing': ('Polishing Body Scrub Blackberry', 'scrub', 5.50, 'sugar', 'rough', 'Polishing'),
 'mango-body-scrub-repairing': ('Repairing Body Scrub Mango', 'scrub', 5.50, 'sugar', 'dry', 'Repairing'),
 'silky-soft-choco-n-raspberry-shea-body-scrub': ('Choco & Raspberry Body Scrub', 'scrub', 5.50, '?', 'dry', 'Silky-soft'),
 'body-dry-scrub-delicate-exfoliating-avocado-gentle-chia': ('Avocado & Chia Body Dry Scrub', 'scrub', 5.50, '?', 'dry', 'Delicate exfoliating'),
 'pineapple-brown-sugar-body-scrub-energizing': ('Pineapple & Brown Sugar Body Scrub', 'scrub', 5.50, 'sugar', 'dull', 'Energizing'),
 'awakening-coffee-toffee-sugar-body-scrub-green-coffee-sugar': ('Coffee Toffee Body Scrub', 'scrub', 5.50, 'sugar', 'dull', 'Awakening'),
 'papaya-body-scrub-renovating': ('Renovating Body Scrub Papaya', 'scrub', 5.50, 'sugar', 'rough', 'Renovating'),
 'cinnamon-honey-body-scrub-rejuvenating': ('Rejuvenating Body Scrub Cinnamon', 'scrub', 5.50, '?', 'dull', 'Rejuvenating'),
 'melon-care-collagen-boost-shea-sugar-body-scrub': ('Melon Care Shea Sugar Body Scrub', 'scrub', 5.50, 'sugar', 'dry', 'Collagen boost'),
 'coffee-body-scrub-softening': ('Softening Body Scrub Coffee', 'scrub', 5.50, '?', 'rough', 'Softening'),
 'cherry-lime-sugar-body-scrub-softening': ('Cherry & Lime Sugar Body Scrub', 'scrub', 5.50, 'sugar', 'rough', 'Softening'),
 'ultra-smooth-pistachio-cocoa-butter-sugar-body-scrub-pistachio-fudge': ('Pistachio Fudge Body Scrub', 'scrub', 5.50, 'sugar', 'rough', 'Ultra smooth'),
 'coconut-orange-anti-cellulite-sea-salt-body-scrub': ('Coconut & Orange Sea Salt Body Scrub', 'scrub', 5.50, 'salt', 'firm', 'Anti-cellulite'),
 'firming-body-polish-rose-salt': ('Firming Body Polish Rose', 'scrub', 5.50, 'salt', 'firm', 'Firming'),
 'blackcurrant-eucalyptus-sugar-body-scrub': ('Blackcurrant & Eucalyptus Sauna Scrub', 'scrub', 5.50, 'sugar', 'firm', 'For the sauna'),
 'mint-cucumber-salt-body-scrub-exfoliating': ('Mint & Cucumber Salt Body Scrub', 'scrub', 5.50, 'salt', 'dull', 'Exfoliating'),
 'blueberry-coconut-frozen-yogurt-sugar-body-scrub': ('Blueberry Frozen Yogurt Sugar Scrub', 'scrub', 5.50, 'sugar', 'dry', 'Hydrating'),
 'orange-body-scrub-toning': ('Toning Body Scrub Orange', 'scrub', 5.50, 'sugar', 'dull', 'Toning'),
 'watermelon-peach-body-scrub-hydrating': ('Bellini, Please! Body Scrub', 'scrub', 5.50, '?', 'dry', 'Hydrating'),
 'crazy-exfoliating-slime-body-scrub-250-ml': ('Crazy Exfoliating Slime Body Scrub', 'scrub', 4.90, 'other', 'rough', 'Slime texture'),
 # ритуалы
 'hydrating-shower-gel-bellini-please-watermelon-peach': ('Bellini, Please! Shower Gel', 'gel', 3.89, '', '', 'Hydrating'),
 'antioxidant-body-cream-matcha-basil': ('Antioxidant Body Cream Matcha & Basil', 'cream', 4.90, '', '', ''),
 'sense-boosting-shower-gel-sweet-raspberry': ('Sense Boosting Shower Gel Sweet Raspberry', 'gel', 3.89, '', '', ''),
 'sense-boosting-body-mousse-sweet-raspberry': ('Sense Boosting Body Mousse Sweet Raspberry', 'cream', 4.90, '', '', ''),
 'daily-care-shower-gel-coconut-and-shea': ('Daily Care Shower Gel Coconut & Shea', 'gel', 3.89, '', '', ''),
 'hydrating-body-mist-coconut-milk': ('Hydrating Body Mist Coconut Milk', 'mist', 5.99, '', '', ''),
 'foam-body-wash-vanilla-whipped-cream': ('Foam Body Wash Vanilla Whipped Cream', 'gel', 4.39, '', '', ''),
 'moisturizing-body-mousse-vanilla-orchid': ('Moisturizing Body Mousse Vanilla', 'cream', 4.90, '', '', ''),
 'nurturing-body-cream-blueberry-blackberry': ('Nurturing Body Cream Blueberry & Blackberry', 'cream', 4.90, '', '', ''),
 # подарки
 'ho-ho-holiday-beauty-bundle': ('Ho-Ho-Holiday Beauty Bundle', 'gift', 9.35, '', '', ''),
 'silky-milky-coconut-beauty-set': ('Silky Milky Coconut Beauty Set', 'gift', 8.25, '', '', ''),
 'scruboholic-full-collection-beauty-set': ('Scruboholic Full Collection Set', 'gift', 20.90, '', '', ''),
 'natural-beauty-24day-wellness-advent-calendar': ('24-Day Wellness Advent Calendar', 'gift', 35.90, '', '', ''),
}

SLIDES = [
 dict(key='gingerbread', hero='gingerbread-body-scrub', name='Gingerbread', word='SPICE',
      title='Fresh‑baked skin', sub='Ginger & orange scrub from the Christmas edition. Smells like an opening oven door.',
      facts=[('cookie', 'Ginger & orange'), ('snowflake', 'Christmas edition'), ('badge-check', 'COSMOS Natural')],
      bg='#B93A2F', halo='#E46B43', ink='#FFF3E6', wd='#A6322A', deep='#8E2620',
      panel=('Christmas trio', 'One jar for you, two to gift.', [('gift', 'For you', 'gingerbread-body-scrub'), ('gift', 'To gift', 'christmas-cookies-body-scrub'), ('gift', 'To gift', 'candy-cane-body-scrub')]),
      more=('All gift sets', 'gift-sets.html')),
 dict(key='matcha', hero='matcha-mojito-body-scrub-refreshing', name='Matcha Mojito', word='MOJITO',
      title='Morning, in a jar', sub='A salt scrub with matcha and lime. Polishes skin before your coffee kicks in.',
      facts=[('leaf', 'Matcha & lime'), ('waves', 'Salt scrub'), ('sun', 'Made for mornings')],
      bg='#A9DBB0', halo='#E8F7D8', ink='#163C24', wd='#97CE9F', deep='#1F5A33',
      panel=('Morning ritual', 'Scrub, then a cream with the same green kick.', [('sparkles', 'Scrub', 'matcha-mojito-body-scrub-refreshing'), ('hand-heart', 'Melt', 'antioxidant-body-cream-matcha-basil')]),
      more=('Scrubs for dull skin', '#finder')),
 dict(key='raspberry', hero='raspberry-body-scrub-renewing', name='Raspberry', word='SUGAR',
      title='A berry sweet treat', sub='Raspberry extract nourishes while sugar exfoliates. Fresh, soft, revitalised skin.',
      facts=[('cherry', 'Raspberry & sugar'), ('rabbit', 'Vegan'), ('badge-check', 'COSMOS Natural')],
      bg='#F2A3B7', halo='#FFDCE5', ink='#5A1026', wd='#E890A7', deep='#A3204A',
      panel=('Shower ritual', 'Three steps, one raspberry scent.', [('droplets', 'Wash', 'sense-boosting-shower-gel-sweet-raspberry'), ('sparkles', 'Scrub', 'raspberry-body-scrub-renewing'), ('hand-heart', 'Melt', 'sense-boosting-body-mousse-sweet-raspberry')]),
      more=('Scrubs for rough skin', '#finder')),
 dict(key='coconut', hero='coconut-body-scrub-hydrating', name='Coconut', word='COCO',
      title='Coconut, cracked open', sub='Organic coconut oil hydrates, sugar gently buffs. Skin feels velvety and smooth.',
      facts=[('palmtree', 'Coconut & sugar'), ('droplets', 'Hydrating'), ('rabbit', 'Vegan')],
      bg='#9ED0EA', halo='#E4F4FC', ink='#0D3450', wd='#8CC3E0', deep='#155C86',
      panel=('Coconut ritual', 'Wash, buff, then mist for a soft finish.', [('droplets', 'Wash', 'daily-care-shower-gel-coconut-and-shea'), ('sparkles', 'Scrub', 'coconut-body-scrub-hydrating'), ('spray-can', 'Mist', 'hydrating-body-mist-coconut-milk')]),
      more=('Scrubs for dry skin', '#finder')),
 dict(key='caramel', hero='chewy-body-scrub-salted-caramel', name='Salted Caramel', word='CHEWY',
      title='Chewy. Salty. Sweet.', sub='A chewy-texture scrub with a vanilla and cocoa scent, from the autumn edition.',
      facts=[('candy', 'Vanilla & cocoa'), ('layers', 'Chewy texture'), ('badge-check', 'COSMOS Natural')],
      bg='#F1D3A8', halo='#FFF2DE', ink='#45230E', wd='#E8C493', deep='#8A4A1C',
      panel=('Dessert ritual', 'Vanilla foam, caramel scrub, vanilla mousse.', [('droplets', 'Wash', 'foam-body-wash-vanilla-whipped-cream'), ('sparkles', 'Scrub', 'chewy-body-scrub-salted-caramel'), ('hand-heart', 'Melt', 'moisturizing-body-mousse-vanilla-orchid')]),
      more=('Seasonal scrubs', '#finder')),
 dict(key='blackberry', hero='blackberry-body-scrub-polishing', name='Blackberry', word='JAM',
      title='Jam session', sub='Organic blackberry extract nourishes, sugar exfoliates. Silky, juicy, full-of-life skin.',
      facts=[('grape', 'Blackberry & sugar'), ('sparkles', 'Polishing'), ('rabbit', 'Vegan')],
      bg='#3E1E50', halo='#7E3C92', ink='#F7ECFF', wd='#4B2760', deep='#5A2A75',
      panel=('Berry ritual', 'Polish first, then a berry cream to finish.', [('sparkles', 'Scrub', 'blackberry-body-scrub-polishing'), ('hand-heart', 'Melt', 'nurturing-body-cream-blueberry-blackberry')]),
      more=('Scrubs for rough skin', '#finder')),
]

NEEDS = [
 ('dry', 'droplets', 'Dry, tight skin', 'Hydrating scrubs pair fine sugar with an oil or butter, so skin feels soft afterwards, not stripped.'),
 ('rough', 'hand', 'Rough, bumpy texture', 'Polishing and renewing scrubs buff away dry, flaky bits on elbows, knees and heels.'),
 ('dull', 'sun', 'Dull, tired skin', 'Toning and energising scrubs use citrus, coffee or matcha for a fresher, brighter-looking finish.'),
 ('firm', 'waves', 'Firmness & massage', 'Salt scrubs grip well for a brisk massage on thighs and hips. Skip them on freshly shaved skin.'),
 ('season', 'gift', 'Seasonal treats', 'Limited dessert editions for autumn and Christmas: gingerbread, cookies, candy cane, caramel.'),
]
BASES = [('any', 'layers', 'Any base'), ('sugar', 'candy', 'Sugar'), ('salt', 'waves', 'Salt')]

CATS = [
 dict(key='cat-wash', hero='hydrating-shower-gel-bellini-please-watermelon-peach', word='WASH', icon='droplets', course='First course · Wash', name='Shower gels & foams',
      desc='Start clean: a gel or a whipped foam clears the way, so the scrub works on fresh skin.',
      bg='#F8BCA6', wd='#F2AA91', ink='#541A0E', deep='#B03E27',
      picks=['hydrating-shower-gel-bellini-please-watermelon-peach', 'daily-care-shower-gel-coconut-and-shea', 'foam-body-wash-vanilla-whipped-cream'], more=('All shower gels', 'shower-gels.html')),
 dict(key='cat-scrub', hero='pineapple-brown-sugar-body-scrub-energizing', word='SCRUB', icon='sparkles', course='Main course · Scrub', name='Body scrubs',
      desc='Sugar, salt and slime in 250 ml jars. A small handful on wet skin, once or twice a week.',
      bg='#F7DE7E', wd='#F0D162', ink='#3D2C05', deep='#8A6508',
      picks=['pineapple-brown-sugar-body-scrub-energizing', 'coconut-body-scrub-hydrating', 'ultra-smooth-pistachio-cocoa-butter-sugar-body-scrub-pistachio-fudge'], more=('All body scrubs', 'body-scrubs.html')),
 dict(key='cat-melt', hero='nurturing-body-cream-blueberry-blackberry', word='MELT', icon='hand-heart', course='Dessert · Melt', name='Creams, mousses & mists',
      desc='Finish while skin is still damp: a cream, a whipped mousse or a light mist, so nothing feels tight.',
      bg='#BCC8F4', wd='#AAB8EE', ink='#16214D', deep='#30428F',
      picks=['nurturing-body-cream-blueberry-blackberry', 'moisturizing-body-mousse-vanilla-orchid', 'hydrating-body-mist-coconut-milk'], more=('All creams & mists', 'body-creams.html')),
]

GIFTS = [
 ('scruboholic-full-collection-beauty-set', 'Seven scrubs and a mousse in 100 ml jars: a tasting box for scrub fans.'),
 ('natural-beauty-24day-wellness-advent-calendar', 'A 24-day wellness advent calendar: one small treat behind every door.'),
 ('ho-ho-holiday-beauty-bundle', 'A festive duo with cosy holiday scents and an energising foam.'),
 ('silky-milky-coconut-beauty-set', 'A hydrating coconut sugar scrub and a body mousse with strawberry and milk proteins.'),
]

FACTS = [
 ('map-pin', 'Made in Tallinn', 'Produced by Eurobio Lab in Tallinn, Estonia, in a factory working to ISO 22716 cosmetics GMP.'),
 ('badge-check', 'COSMOS Natural', 'Every scrub in the showcase above carries the COSMOS Natural badge on its label.'),
 ('rabbit', 'Vegan & cruelty-free', 'Most labels show a Vegan mark; the maker describes itself as vegan and cruelty-free.'),
 ('cookie', 'Dessert you can smell', 'Gingerbread, caramel, pistachio fudge: scents named after desserts, with real extracts and oils.'),
]

GUIDES = [
 ('calendar-days', 'How often should you scrub?', [
   'For most skin, once or twice a week is plenty. Scrub on wet skin with light, circular movements for a minute or two, then rinse.',
   'Dry or sensitive skin is happier with once a week and a sugar scrub. Skip scrubbing on sunburnt, irritated or broken skin, and give freshly shaved legs a day before a salt scrub.']),
 ('scale', 'Sugar or salt: which scrub?', [
   'Sugar crystals are rounder and start dissolving as you massage, so sugar scrubs feel gentler: a good everyday choice for dry or sensitive skin.',
   'Salt grains are firmer and grippier, which suits rough areas and a brisk massage on thighs and hips. Salt can sting on fresh shaves or small cuts, so save it for another day.']),
 ('list-ordered', 'The 3-step shower ritual', [
   'Wash: a shower gel clears sweat and oil, so the scrub works on clean skin. Scrub: massage a small handful onto wet skin, focus on elbows, knees and heels, then rinse.',
   'Melt: while skin is still slightly damp, smooth on a cream, mousse or mist, so it does not feel tight afterwards. Every showcase slide above is built as one of these rituals.']),
 ('gift', 'Picking a scrub as a gift', [
   'Choose by scent rather than skin type: dessert flavours such as gingerbread, candy cane or salted caramel are safe bets.',
   'One 250 ml jar is a small gift; a scrub with a matching gel or mousse feels like a set. For scrub fans, the Scruboholic box holds seven scrubs and a mousse.']),
]

FAQ = [
 ('Which Organic Shop body scrub is best for dry skin?', 'Start with a hydrating sugar scrub such as Hydrating Body Scrub Coconut or Melon Care Shea Sugar Body Scrub, then follow with a body cream or mousse. Sugar feels gentler than salt, which matters when skin already feels tight.'),
 ('Sugar scrub or salt scrub: which should I choose?', 'Sugar is gentler and dissolves as you massage, so it suits dry or sensitive skin and more frequent use. Salt is grippier and works well on rough areas and for massage, but it can sting on freshly shaved skin.'),
 ('How often can I use a body scrub?', 'Once or twice a week suits most skin; once a week if your skin is dry or sensitive. Always scrub on wet skin with light pressure, and skip irritated or sunburnt areas.'),
 ('Can I use a body scrub on my face?', 'Better not: body scrubs are made for the thicker skin on the body. For the face, use a gentle face exfoliant or gommage instead.'),
 ('Do I need a cream after scrubbing?', 'It helps. Scrubbing lifts dry flakes; a cream, mousse or mist afterwards softens the fresh skin and stops it feeling tight. That is why every ritual on this page ends with a melt or mist step.'),
 ('Are the scrubs vegan and certified?', 'The scrubs in the showcase carry the COSMOS Natural badge, and most labels also show a Vegan mark. Certification can differ between products, so check the label of the one you choose.'),
 ('Where are Organic Shop products made?', 'In Tallinn, Estonia, at the Eurobio Lab factory, which works to ISO 22716 cosmetics GMP.'),
 ('Which scrubs smell most like dessert?', 'Gingerbread, Christmas Cookies, Candy Cane and Salted Caramel are the seasonal dessert editions; Pistachio Fudge and Coffee Toffee are dessert flavours in the everyday range.'),
]

SHORT = {
 'pineapple-brown-sugar-body-scrub-energizing': 'Pineapple & Brown Sugar Scrub', 'ultra-smooth-pistachio-cocoa-butter-sugar-body-scrub-pistachio-fudge': 'Pistachio Fudge Body Scrub',
 'sense-boosting-shower-gel-sweet-raspberry': 'Sweet Raspberry Shower Gel', 'sense-boosting-body-mousse-sweet-raspberry': 'Sweet Raspberry Body Mousse',
 'antioxidant-body-cream-matcha-basil': 'Matcha & Basil Body Cream', 'daily-care-shower-gel-coconut-and-shea': 'Coconut & Shea Shower Gel',
 'hydrating-body-mist-coconut-milk': 'Coconut Milk Body Mist', 'foam-body-wash-vanilla-whipped-cream': 'Vanilla Whipped Cream Foam',
 'moisturizing-body-mousse-vanilla-orchid': 'Vanilla Body Mousse', 'nurturing-body-cream-blueberry-blackberry': 'Blueberry & Blackberry Cream',
 'raspberry-body-scrub-renewing': 'Raspberry Body Scrub', 'coconut-body-scrub-hydrating': 'Coconut Body Scrub', 'blackberry-body-scrub-polishing': 'Blackberry Body Scrub',
 'chewy-body-scrub-salted-caramel': 'Salted Caramel Scrub',
}
ICON_TYPE = {'scrub': ('sparkles', 'Body scrub'), 'gel': ('droplets', 'Shower gel'), 'cream': ('hand-heart', 'Body cream'), 'mist': ('spray-can', 'Body mist'), 'gift': ('gift', 'Gift set')}

import os as _os
for _l in open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'catalog.txt'), encoding='utf-8'):
    if _l.strip():
        _h, _n, _t, _p, _c = _l.rstrip('\n').split('|'); P.setdefault(_h, (_n, _t, float(_p), '', '', _c))

# тип -> (иконка, название, категория каталога, как пользоваться, что это)
TYPES = {
 'scrub': ('sparkles', 'Body scrub', 'scrubs', 'Massage a small handful onto wet skin with light circular movements for a minute or two, then rinse. Once or twice a week is plenty.', 'Exfoliating particles lift dry, flaky skin while the base leaves it soft. The flavour is right there in the name.'),
 'gel': ('droplets', 'Shower gel', 'shower', 'Lather on wet skin or a sponge, then rinse. Gentle enough for every shower.', 'The first step of the ritual: it clears sweat and oil, so whatever comes next works on clean skin.'),
 'handsoap': ('hand', 'Hand wash', 'shower', 'Lather on wet hands for about 20 seconds, then rinse.', 'A liquid hand wash for the sink you use twenty times a day.'),
 'cream': ('hand-heart', 'Body cream', 'creams', 'Smooth onto clean, slightly damp skin after the shower.', 'The melt step: a cream, mousse or souffle that softens fresh skin and stops it feeling tight.'),
 'mist': ('spray-can', 'Body mist & oil', 'creams', 'Spray or smooth onto skin whenever it needs a soft, scented finish.', 'A light finishing layer for after the shower or between showers.'),
 'shampoo': ('droplets', 'Shampoo', 'hair', 'Massage into wet hair and scalp, lather, then rinse well.', 'A daily shampoo matched to one hair type, named after its two key plants.'),
 'conditioner': ('waves', 'Conditioner', 'hair', 'After shampoo, apply to lengths and ends, leave for 1–2 minutes, then rinse.', 'The partner to the shampoo of the same line: easier combing and softer lengths.'),
 'hairmask': ('layers', 'Hair mask', 'hair', 'Apply to clean, damp hair, leave for a few minutes, then rinse. Once or twice a week.', 'A richer weekly treatment from the same line as the shampoo and conditioner.'),
 'leavein': ('spray-can', 'Leave-in conditioner', 'hair', 'Apply to clean, damp hair. Do not rinse.', 'Lightweight care that stays in the hair between washes.'),
 'scalp': ('sparkles', 'Scalp scrub', 'hair', 'Massage onto wet scalp before shampoo, then rinse.', 'A scrub for the scalp: use it before shampoo when roots feel heavy.'),
 'facemask': ('sun', 'Face mask & gommage', 'face', 'Apply a thin layer to clean skin, avoiding the eye area. Rinse after a few minutes.', 'A clay mask or soft gommage for a once-or-twice-a-week reset.'),
 'facecare': ('droplets', 'Face care', 'face', 'Use on clean skin as part of your morning or evening routine.', 'An everyday step for the face: cleanse, tone, moisturise.'),
 'gift': ('gift', 'Gift set', 'gifts', 'Everything inside is made to be used together. Unbox, shower, repeat.', 'A ready-made set in a gift box.'),
}
# страницы каталога: key, файл, название, заголовок, вступление, иконка, SEO-абзацы, вопросы
SHOP = [
 ('all', 'shop.html', 'All products', 'The whole shop', 'Everything in one place: body, hair, face and gifts. Pick a shelf, or sort by price.', 'layers',
  ['Organic Shop makes natural body, hair and face care in Tallinn, Estonia. Most people start with a body scrub and build a three-step shower ritual around it: wash, scrub, melt.'], []),
 ('scrubs', 'body-scrubs.html', 'Body scrubs', 'Body scrubs', 'Sugar, salt and slime. Filter by what your skin needs: dry, rough, dull, or a firm massage.', 'sparkles',
  ['A body scrub lifts dry, flaky skin so the fresh skin underneath feels smooth and takes a cream better. Sugar scrubs feel gentler and suit dry or sensitive skin; salt scrubs are grippier and suit rough areas and massage.',
   'Use a scrub once or twice a week on wet skin, and follow with a cream or mousse. Not sure which one? The scrub finder on the home page matches a scrub to your skin in two clicks.'],
  [0, 1, 2]),
 ('shower', 'shower-gels.html', 'Shower & hand wash', 'Shower gels, foams & hand wash', 'The first course of every ritual, plus hand washes for the sink.', 'droplets',
  ['A shower gel clears sweat and oil so a scrub or a cream can work on clean skin. Pick by scent: most gels here have a matching scrub or mousse in the same flavour.'], [4]),
 ('creams', 'body-creams.html', 'Creams & mists', 'Body creams, mousses & mists', 'The melt step: put it on while skin is still slightly damp.', 'hand-heart',
  ['After a scrub, fresh skin loses moisture quickly. A cream, mousse or souffle applied on slightly damp skin keeps it soft; a mist is the lightest option for warm days.'], [4]),
 ('hair', 'hair-care.html', 'Hair care', 'Hair care', 'Shampoo, conditioner and mask lines, each named after two plants and made for one hair type.', 'waves',
  ['Each line covers one hair type from wash to mask: fig and rosehip for oily roots, avocado and olive for damaged hair, artichoke and broccoli for dry hair, water lily and amaranth for coloured hair.'], []),
 ('face', 'face-care.html', 'Face care', 'Face care', 'A short everyday routine with avocado and aloe, plus gommages for a weekly reset.', 'sun',
  ['Body scrubs are too coarse for the face. For the face, use a soft gommage or mask once or twice a week and keep the daily routine simple: cleanse, tone, moisturise.'], [3]),
 ('gifts', 'gift-sets.html', 'Gift sets', 'Gift sets', 'Boxes, duos and a 24-day advent calendar.', 'gift',
  ['When you gift body care, choose by scent rather than skin type. A scrub with a matching gel or mousse already feels like a set; the Scruboholic box holds seven scrubs and a mousse in small jars.'], [7]),
]
FLAV = ['mango', 'coconut', 'raspberry', 'pistachio', 'lemon', 'vanilla', 'matcha', 'blackberry', 'blueberry', 'strawberry', 'pumpkin', 'watermelon', 'lavender', 'pango',
        'fig', 'banana', 'avocado', 'lily', 'artichoke', 'frangipani', 'algae', 'orchid', 'aloe', 'cherry', 'orange', 'coffee', 'rose', 'lychee']

def image_handles():
    out = {}
    for h, v in P.items():
        k = [('full', 520), ('jar', 220), ('big', 920)]
        out[h] = k
    return out
