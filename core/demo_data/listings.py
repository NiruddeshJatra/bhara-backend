"""
Demo listings for `seed_demo`. All copy is original and written to read like
real Bangladeshi peer-to-peer listings (English, Bangla and Banglish mixed).

Each row: (key, title, product_type, day_price, deposit, purchase_year,
           original_price, ownership, description)

`key` links the listing to its photos in photos.json. Amounts are in Taka.
"""

LISTINGS = {
    'photography_videography': [
        ('canon-700d', 'Canon 700D with 18-55 kit lens', 'camera', 700, 5000, '2019', 42000, 'secondhand',
         'Amar personal camera, ekhon khub ekta use hoy na. Shutter count around 18k. '
         'Body te halka scratch ache, picture quality te kono problem nai.\n\n'
         'Sathe paben: 2 ta battery, charger, 32GB card, bag.'),
        ('canon-200d', 'Canon 200D Mark II (touch screen) + 50mm prime', 'camera', 900, 7000, '2021', 72000, 'firsthand',
         'Flip touch screen, so good for vlogging and family programs. The 50mm gives a very nice '
         'background blur for portraits.\n\nPlease bring it back with the lens cap. Last one got lost!'),
        ('nikon-d5600', 'Nikon D5600, 18-140mm lens সহ', 'camera', 850, 6000, '2020', 68000, 'firsthand',
         'বিয়ে, জন্মদিন বা ট্যুরের জন্য ভালো ক্যামেরা। ১৮-১৪০ লেন্স থাকায় আলাদা জুম লেন্স লাগে না। '
         'ব্যাটারি ২টা, একবার চার্জে মোটামুটি ৬০০+ ছবি তোলা যায়।'),
        ('sony-a7iii', 'Sony A7 III body + 28-70mm', 'camera', 2200, 20000, '2021', 185000, 'firsthand',
         'Full frame, low light e onek bhalo. I shoot weddings with this one so it is serviced regularly. '
         'Available mostly Sunday to Wednesday because weekends are booked.\n\n'
         'Includes 3 batteries, dual charger, 64GB V30 card.'),
        ('sony-a6400', 'Sony a6400 mirrorless (vlog setup)', 'camera', 1400, 10000, '2022', 105000, 'firsthand',
         'a6400 with 16-50 lens, small rode style mic and a mini tripod. Autofocus is really fast. '
         'YouTube, reels, product video, all good.'),
        ('fujifilm-xt30', 'Fujifilm X-T30, classic look', 'camera', 1300, 10000, '2020', 98000, 'secondhand',
         'Film simulation er jonno eta kinechilam. JPEG straight out of camera looks great, no editing needed. '
         '18-55mm f/2.8-4 lens included.'),
        ('gopro-hero4', 'GoPro Hero 4 Black + accessories', 'video_camera', 350, 3000, '2016', 38000, 'firsthand',
         'Sajek, Bandarban ba Cox\'s Bazar tour er jonno perfect. Waterproof case, chest strap, helmet mount, '
         'floating handle, 3 batteries shoho.\n\nSalt water e use korle please pani diye dhuye diben.'),
        ('sony-handycam', 'Sony Handycam, অনুষ্ঠান রেকর্ডিং এর জন্য', 'video_camera', 450, 2500, '2016', 35000, 'secondhand',
         'পুরনো মডেল কিন্তু একদম ঠিকঠাক চলে। স্কুলের প্রোগ্রাম, গায়ে হলুদ, মিলাদ, যেকোনো লম্বা রেকর্ডিং এর জন্য ভালো। '
         'সাথে অ্যাডাপ্টার আছে, তাই সরাসরি কারেন্টে চালাতে পারবেন।'),
        ('canon-70-200', 'Canon 70-200mm f/2.8L zoom lens', 'lens', 1200, 12000, '2019', 130000, 'secondhand',
         'Wildlife, stage program, sports. Heavy lens, so better to take a monopod also. '
         'Glass is clean, no fungus. You can check with your own body before taking.'),
        ('canon-50mm', 'Canon 50mm f/1.8 STM', 'lens', 200, 1500, '2021', 13500, 'firsthand',
         'Nifty fifty. Portrait er jonno best budget lens. EF mount, crop and full frame dutatei cholbe.'),
        ('sigma-lens', 'Sigma 18-35mm f/1.8 Art (Canon mount)', 'lens', 700, 6000, '2020', 62000, 'secondhand',
         'One of the sharpest lenses for crop body video. UV filter lagano ache. No haze, no scratch.'),
        ('dji-mini4', 'DJI Mini 4 Pro drone, fly more combo', 'drone', 2200, 25000, '2024', 135000, 'firsthand',
         '4K video, 3 batteries, around 30 min each in real use. Under 250g.\n\n'
         'Only for people who have flown before. Please know the CAAB rules and do not fly near the airport '
         'or cantonment area. Propeller damage will be adjusted from the deposit.'),
        ('dji-mavic-air2', 'DJI Mavic Air 2, বিয়ে ও ডকুমেন্টারির জন্য', 'drone', 2500, 25000, '2021', 120000, 'firsthand',
         '৪কে ৬০ এফপিএস, ৪৮ মেগাপিক্সেল ছবি। ৩টা ব্যাটারি, এনডি ফিল্টার সেট আর কাঁধে ঝোলানোর ব্যাগ আছে। '
         'আগে ড্রোন চালানোর অভিজ্ঞতা থাকতে হবে।'),
        ('zhiyun-gimbal', 'DJI Ronin-SC gimbal', 'gimbal', 800, 5000, '2021', 45000, 'secondhand',
         'Mirrorless and light DSLR er jonno. Balance korte 5 minute lage, dorkar hole ami dekhiye dibo. '
         'Comes with hard case, quick release plate, phone holder.'),
        ('phone-gimbal', 'DJI Osmo Mobile 6 (phone gimbal)', 'stabilizer', 300, 2000, '2023', 16000, 'firsthand',
         'Phone diye smooth video korte chaile eta nen. Works with iPhone and Android. Charge lasts the full day.'),
        ('tripod', 'Heavy duty video tripod, fluid head', 'tripod', 250, 1500, '2020', 14000, 'firsthand',
         '6 feet height, fluid head so panning is smooth. DSLR, camcorder, spotting scope all fine. Carry bag ache.'),
        ('softbox', 'Softbox light set (2 pcs) with stands', 'softbox', 500, 2000, '2022', 11000, 'firsthand',
         'Product photography, online shop er chobi, interview video er jonno. 2 ta stand, 2 ta bulb, bag. '
         'Setup is easy, 10 minutes.'),
        ('wireless-mic', 'Wireless lavalier mic set (Sony)', 'microphone', 350, 2000, '2022', 14500, 'firsthand',
         '2 transmitter, 1 receiver. Camera ar phone, dui tatei cholbe. Wedding vow or interview recording '
         'er jonno onekei niyeche, sobai khushi.'),
        ('backdrop', 'Photo studio backdrop stand + 3 cloth', 'backdrop', 400, 1500, '2021', 9500, 'secondhand',
         'White, black and green cloth, 6x9 ft. Stand can go up to 8 ft. Slightly wrinkled, ekta iron korle thik.'),
    ],
    'sports_outdoor': [
        ('mtb-cycle', 'Merida mountain bike, 27.5 inch', 'bicycle', 400, 5000, '2022', 42000, 'firsthand',
         'Regular use kori, tai running condition. Brake and gear last month e servicing kora. '
         'Helmet and lock free te diye dibo.\n\nHeight 5\'4" theke 5\'10" hole comfortable.'),
        ('road-bike', 'Road bike for long ride', 'bicycle', 500, 6000, '2021', 48000, 'secondhand',
         'Light frame, thin tyre. I used it for Dhaka to Mawa morning rides. Not for broken roads please. '
         'Pump and puncture kit included.'),
        ('ladies-cycle', 'লেডিস সাইকেল, সামনে ঝুড়ি সহ', 'bicycle', 180, 1500, '2022', 11500, 'firsthand',
         'ক্যাম্পাসে বা বাসার আশেপাশে চালানোর জন্য ভালো। সিট উঁচু-নিচু করা যায়। মাস হিসেবে নিলে খরচ কম পড়বে।'),
        ('folding-cycle', 'Folding bicycle (bus/train e neya jay)', 'bicycle', 350, 3000, '2023', 24000, 'firsthand',
         'Folds in under a minute, I used to take it in the metro. 6 speed. Good for tour or office commute trial '
         'before you buy your own.'),
        ('cricket-kit', 'Full cricket kit bag (bat, pad, gloves, helmet)', 'sports_gear', 450, 3000, '2021', 19000, 'secondhand',
         'Leather ball er match er jonno complete set. English willow bat, 2 pair pad, batting gloves, '
         'keeping gloves, helmet, thigh guard.\n\nTeam tournament hole 3 diner jonno niye nen.'),
        ('cricket-bat', 'SS English willow bat, knocked in', 'cricket_bat', 200, 2500, '2023', 14000, 'firsthand',
         'Weight 1180g approx. Already knocked and oiled. Only for leather ball, tape tennis e use korben na please.'),
        ('badminton-set', 'ব্যাডমিন্টন সেট: ৪টা র‍্যাকেট, নেট, লাইট', 'badminton_racket', 350, 1500, '2022', 8500, 'firsthand',
         'শীতের রাতে ছাদে বা মাঠে খেলার পুরো সেট। ৪টা র‍্যাকেট, নেট, ২টা হ্যালোজেন লাইট আর লম্বা তার। '
         'শাটল নিজেরা কিনে নিবেন।'),
        ('football', 'Match football + 12 bibs + cones', 'football', 200, 800, '2023', 5500, 'firsthand',
         'Size 5 ball, 12 ta training bib (2 color), 20 ta cone. Turf e khelar jonno friend group er kaje lagbe.'),
        ('bike-helmet', 'Certified motorbike helmet, full face', 'helmet', 120, 1500, '2023', 6500, 'firsthand',
         'Size L. Clear visor. Inner padding washed after every rental. Long tour e extra helmet dorkar hole nen.'),
        ('cycle-helmet', 'Cycling helmet ২টা (adult + kids)', 'helmet', 80, 500, '2022', 3200, 'firsthand',
         'বাচ্চার সাথে সাইকেল চালাতে গেলে নিতে পারেন। পেছনে নব ঘুরিয়ে সাইজ ঠিক করা যায়।'),
        ('kayak', 'Inflatable kayak, 2 person', 'sports_gear', 1200, 6000, '2022', 32000, 'firsthand',
         'Paddle 2 ta, pump, 2 ta life jacket. Kaptai and Tanguar haor e use korechi. '
         'Sharp jinish theke dure rakhben. Life jacket chara namben na.'),
        ('dumbbell', 'Dumbbell set 30kg with rod', 'sports_gear', 150, 1500, '2021', 7500, 'secondhand',
         'বাসায় ব্যায়াম শুরু করতে চান কিন্তু এখনই কিনতে চান না? মাসিক ভাড়ায় নিয়ে দেখুন। প্লেট খুলে ওজন কমানো বাড়ানো যায়।'),
        ('treadmill', 'Motorized treadmill, monthly rent', 'sports_gear', 400, 8000, '2021', 52000, 'firsthand',
         'Mainly monthly diye thaki. Max user weight 110 kg. Lift na thakle 2 jon lagbe tulte. '
         'Speed up to 12 km/h, display all ok.'),
        ('skates', 'Roller skates, size adjustable 38-42', 'sports_gear', 200, 1000, '2022', 5500, 'firsthand',
         'Knee and elbow guard shoho. Hatirjheel side e onek chalaisi, wheel ekhono bhalo.'),
        ('fishing-rod', 'মাছ ধরার ছিপ ও হুইল সেট', 'sports_gear', 250, 1500, '2021', 9000, 'secondhand',
         '২টা ছিপ, ২টা হুইল, বড়শি আর ফাতনার বক্স। টিকিট কেটে পুকুরে মাছ ধরতে গেলে কাজে লাগবে।'),
    ],
    'camping_hiking': [
        ('dome-tent', 'Double layer camping tent, 3-4 person', 'tent', 400, 2000, '2022', 9500, 'firsthand',
         'Sajek, Nijhum Dwip, Sonadia, onek jaygay geche eta. Double layer so light rain is no problem. '
         'Pitching takes 10 minutes. Please dry it before folding.'),
        ('family-tent', 'Big family tent, ৮-৯ জনের', 'tent', 800, 3500, '2023', 18000, 'firsthand',
         'বড় গ্রুপের জন্য। ভেতরে দাঁড়ানো যায়, ২টা জানালা, মশারি নেট আছে। ওজন প্রায় ৯ কেজি, তাই গাড়ি বা ট্রলারে নিলে সুবিধা।'),
        ('small-tent', 'Lightweight 2 person trekking tent', 'tent', 350, 2500, '2022', 14000, 'firsthand',
         '2.1 kg only, backpack e easily dhuke jay. Keokradong trek e use korechi 2 bar. All pegs and repair '
         'sleeve ache.'),
        ('sleeping-bag', 'Sleeping bag, শীতের ট্যুরের জন্য', 'sleeping_bag', 120, 800, '2022', 4500, 'firsthand',
         'Comfort 8-10 degree. Srimangal or Panchagarh winter trip er jonno enough. Washed after every use. '
         '2 ta ache, dorkar hole notes e likhe diben.'),
        ('backpack-60l', '60L trekking backpack with rain cover', 'backpack', 200, 1500, '2021', 9800, 'firsthand',
         'Aluminium frame, waist belt, back ventilation. I am 5\'8" and it fits well. Zipper sob thik ache.'),
        ('backpack-40l', 'ডে ট্যুরের ব্যাকপ্যাক, ছাই রঙ', 'backpack', 130, 1000, '2023', 5500, 'firsthand',
         '১-২ দিনের ট্যুরের জন্য যথেষ্ট। পানির বোতলের পকেট, বৃষ্টির কভার আর ল্যাপটপ চেম্বার আছে।'),
        ('camp-stove', 'Portable gas stove + cooking pot set', 'stove', 180, 1000, '2022', 4800, 'firsthand',
         'Butane can diye chole (can nijera kinben, super shop e pawa jay). 2 pot, 1 pan, kettle. '
         '4-5 joner noodles, cha, dim sob hoye jay.'),
        ('trekking-pole', 'Trekking pole, 1 pair', 'hiking_pole', 100, 500, '2022', 3500, 'firsthand',
         'Adjustable 65-135 cm, anti shock. Bandarban er namar rastay hatu ke onek help kore.'),
        ('camp-chair', 'Folding camping chair (set of 4)', 'camping_chair', 250, 1200, '2023', 7200, 'firsthand',
         'চারটা চেয়ার, প্রতিটার আলাদা ব্যাগ আছে। হাতলে কাপ রাখার জায়গা। ছাদের বারবিকিউ বা পিকনিকেও নিতে পারেন।'),
        ('headlamp', 'Rechargeable headlamp (3 pcs)', 'headlamp', 120, 600, '2023', 3600, 'firsthand',
         'Night trek ba load shedding, dui tai. USB charge, 6-7 hours on medium.'),
        ('lantern', 'Camping lantern, ৩টা সেট', 'headlamp', 100, 500, '2022', 2800, 'secondhand',
         'তাঁবুর ভেতর ঝুলিয়ে রাখা যায়। সোলার আর ইউএসবি দুইভাবেই চার্জ হয়। এক রাত আরামে চলে।'),
        ('rain-jacket', 'Waterproof rain jacket, size L', 'jacket', 150, 1000, '2022', 6500, 'firsthand',
         'Real waterproof, not the umbrella cloth type. Meghalaya border side er jhorna trip e test kora.'),
        ('bbq-grill', 'BBQ grill with stand + tools', 'stove', 350, 1500, '2021', 6500, 'secondhand',
         'Charcoal grill, 15-20 joner chicken easily. Shik 20 ta, tong, brush ache. Koyla apnar.\n\n'
         'Please clean the net before return, or a 200 taka cleaning charge will be adjusted.'),
        ('binoculars', 'Binoculars 10x42, birdwatching', 'other_camp', 250, 2000, '2020', 12500, 'firsthand',
         'Used for bird trips at Tanguar Haor and Hakaluki. Clear glass, neck strap and cleaning cloth included.'),
    ],
    'travel_luggage': [
        ('suitcase-28', 'Samsonite 28" suitcase (ছোট টা free)', 'suitcase', 250, 2000, '2022', 8500, 'firsthand',
         'Umrah or foreign trip er jonno one time luggage kinar dorkar ki? TSA lock, 4 wheel 360. '
         'Outside e halka daag, ar sob thik.'),
        ('suitcase-cabin', 'Cabin size trolley, 20 inch', 'suitcase', 150, 1200, '2023', 5200, 'firsthand',
         '7 kg hand luggage er jonno perfect size. Biman, US-Bangla, Air Arabia sob jaygay allow korse.'),
        ('suitcase-set', 'লাগেজ সেট (২০, ২৪, ২৮ ইঞ্চি)', 'suitcase', 500, 3500, '2022', 17500, 'firsthand',
         'পুরো ফ্যামিলি নিয়ে বিদেশ যাচ্ছেন? তিনটা একসাথে নিলে আলাদা নেওয়ার চেয়ে সস্তা। নম্বর লক, চাকা নতুনের মতো।'),
        ('vintage-suitcase', 'Vintage leather suitcase (photoshoot prop)', 'suitcase', 300, 2000, '2015', 9000, 'secondhand',
         'My grandfather\'s suitcase. Wedding photoshoot, drama set or shop display er jonno. '
         'Not for actual travel, handle is old.'),
        ('duffel-bag', 'Duffel / gym bag, canvas', 'travel_bag', 150, 1000, '2023', 4500, 'firsthand',
         'Weekend trip er jonno. Shoe compartment alada. Bike er pichone badhao jay.'),
        ('leather-bag', 'Leather weekender bag', 'travel_bag', 250, 2500, '2021', 11000, 'firsthand',
         'Made in Hazaribagh, full grain leather. Office tour or wedding stay, dekhte onek classy.'),
        ('power-bank', 'Anker 20000mAh power bank, fast charging', 'power_bank', 80, 800, '2023', 5500, 'firsthand',
         'Phone 4 bar full charge hoy. 2 port. Tour e jekhane current nai, sekhane lifesaver. '
         'Flight e hand bag e rakhben.'),
        ('travel-adapter', 'Universal travel adapter (UK/EU/US)', 'travel_adapter', 60, 400, '2023', 1800, 'firsthand',
         'এক অ্যাডাপ্টারে সব দেশের প্লাগ। ৩টা ইউএসবি পোর্ট আছে। ট্রিপের পুরো সময়ের জন্য নিতে পারেন।'),
        ('hand-trolley', 'Hand trolley, 100 kg load', 'trolley', 150, 1000, '2021', 4200, 'secondhand',
         'বাসা বদল, গোডাউন বা দোকানের মাল টানার জন্য। ভাঁজ করে রাখা যায়। ফ্রিজ টানার জন্য বেল্টও দিব।'),
        ('roof-box', 'Car roof luggage carrier', 'travel_bag', 500, 3500, '2021', 19000, 'secondhand',
         'Family trip e luggage niye tension nai. Axio, Noah, Allion e fit hoyeche. '
         'Fitting e 15 minute lage, belt shoho dibo.'),
        ('baby-carrier', 'Baby carrier, newborn to 15 kg', 'travel_bag', 150, 1000, '2022', 6500, 'firsthand',
         'Ergonomic type, back pain hoy na. Washed in baby detergent. We used it for Cox\'s Bazar and Sylhet trips.'),
        ('travel-pillow', 'Neck pillow + eye mask + blanket set', 'travel_bag', 70, 300, '2023', 1900, 'firsthand',
         'রাতের বাস বা লম্বা ফ্লাইটের জন্য। কভার খুলে ধোয়া যায়, প্রতিবার ধুয়ে দেই।'),
        ('garment-bag', 'Suit / sherwani carry bag', 'travel_bag', 80, 400, '2022', 2500, 'firsthand',
         'Dhaka r baire biye te gele suit jeno bhaj na hoy. Hanger shoho, shoe pocket ache.'),
        ('camera-backpack', 'Camera backpack, DSLR + laptop', 'travel_bag', 200, 1500, '2021', 8800, 'firsthand',
         'Lowepro type bag, divider change kora jay. 2 body, 4 lens, 15" laptop. Rain cover ache.'),
    ],
    'event_party': [
        ('pa-sound', 'Sound system: 2 speaker, mixer, 2 mic', 'sound_system', 3000, 8000, '2020', 85000, 'secondhand',
         'গায়ে হলুদ, জন্মদিন, ওয়াজ, মিটিং সব প্রোগ্রামের জন্য। ১৫০-২০০ জনের জায়গা কভার করে। '
         'অপারেটর লাগলে নোটে লিখে দিবেন।\n\nস্ট্যান্ড আর সব তার সাথে থাকবে।'),
        ('party-speaker', 'JBL PartyBox, rooftop party ready', 'sound_system', 1500, 8000, '2022', 48000, 'firsthand',
         'Bluetooth, RGB light, mic input. Battery te 10+ hours. Rater beley volume ta ektu dekhe, '
         'neighbours er sathe jhamela korben na.'),
        ('dj-controller', 'DJ controller (Pioneer, 2 channel)', 'sound_system', 2000, 10000, '2021', 52000, 'firsthand',
         'Holud night e DJ korte chan nijei? Rekordbox ready. Laptop apnar, cable ami dibo.'),
        ('moving-head', 'Moving head stage light, 4 pcs', 'stage_light', 2500, 8000, '2021', 68000, 'secondhand',
         'DMX controller shoho. Concert, university fest, holud stage. Power 4 ta line lagbe.'),
        ('par-light', 'LED par light ৮টা সেট', 'stage_light', 1200, 4000, '2022', 24000, 'firsthand',
         'স্টেজ বা গেটের ডেকোরেশনের জন্য। রিমোট দিয়ে কালার পাল্টানো যায়। সাউন্ডের তালে তালেও চলে।'),
        ('fairy-light', 'Fairy lights / morich bati, 100 meter', 'decorations', 500, 1500, '2023', 6500, 'firsthand',
         'Warm white. Balcony, chad, gate sob jaygay. 10 ta roll, proti ta 10 meter. Extra 2 ta multiplug dibo.'),
        ('plastic-chair', 'প্লাস্টিক চেয়ার ৫০ পিস', 'chair', 600, 2000, '2021', 32000, 'secondhand',
         'মিলাদ, আকিকা, ছাদের প্রোগ্রাম। সব চেয়ার ভালো, ভাঙা নাই। ১০০ পিস পর্যন্ত দেওয়া যাবে, আগে জানাবেন।'),
        ('banquet-chair', 'Banquet chair with cover, 30 pcs', 'chair', 1200, 4000, '2021', 75000, 'secondhand',
         'White cover and golden ribbon. Engagement or akd at home, dekhte convention hall er moto lage.'),
        ('folding-table', 'Folding table 6 feet (5 pcs)', 'table', 700, 2500, '2022', 27000, 'firsthand',
         'Buffet, mela stall, seminar registration desk. Table cloth lagle extra 50 taka per piece.'),
        ('party-tent', 'Canopy tent 10x20 ft for outdoor event', 'tent', 2500, 6000, '2021', 45000, 'secondhand',
         'Boishakhi mela stall, outdoor food cart, garden party. Setup e 3-4 jon lagbe, 40 minute. '
         'Heavy storm e use korben na.'),
        ('event-projector', 'Projector + 100" screen, খেলা দেখার জন্য', 'projector', 1500, 6000, '2021', 48000, 'firsthand',
         'Bangladesh er match, movie night, building er program. HDMI cable 10 meter. '
         'Sondhar pore picture onek bright.'),
        ('holud-decor', 'গায়ে হলুদের স্টেজ ডেকোরেশন সেট', 'decorations', 3000, 5000, '2022', 28000, 'firsthand',
         'কৃত্রিম গাঁদা ফুলের মালা, কুলা, ডালা, রঙিন ওড়না আর ছোট টুল। বাসার ড্রয়িং রুম বা ছাদ, দুই জায়গাতেই মানায়। '
         'ছবি দেখে সাজিয়ে নিতে পারবেন।'),
        ('balloon-arch', 'Balloon arch stand + birthday backdrop', 'decorations', 400, 1000, '2023', 4500, 'firsthand',
         'Frame, pump and backdrop stand. Balloon apnara kinben. Bachchar birthday baday kore felun kom khoroche.'),
        ('chafing-dish', 'Buffet chafing dish, ৬টা', 'table', 900, 4000, '2022', 26000, 'firsthand',
         'Biryani, rezala, roast gorom thakbe. Stainless steel. Please return washed.'),
        ('cooking-deg', 'Big cooking deg + burner set', 'table', 700, 3000, '2019', 18000, 'secondhand',
         '৪০-৫০ জনের তেহারি বা খিচুড়ি রান্নার ডেগ, সাথে বড় চুলা আর খুন্তি। গ্যাস সিলিন্ডার আপনার।'),
    ],
    'fashion_accessories': [
        ('sherwani', 'Groom sherwani, off white + golden work', 'formal_wear', 2500, 6000, '2023', 28000, 'firsthand',
         'Worn once at my own wedding. Chest 42, height 5\'7" to 5\'10". Pagri and nagra (size 42) included. '
         'Dry cleaned already.'),
        ('red-lehenga', 'Bridal lehenga, লাল জারদৌসি কাজ', 'formal_wear', 4000, 12000, '2023', 65000, 'firsthand',
         'একবারই পরা হয়েছে। ব্লাউজ ৩৪-৩৮ পর্যন্ত ঠিক করা যায়। ওড়না দুইটা। ড্রাই ওয়াশ আমরা করে নিব, আপনার ধোয়ার দরকার নেই।'),
        ('katan-saree', 'Mirpur katan saree, maroon', 'formal_wear', 800, 4000, '2022', 16000, 'firsthand',
         'Asol Mirpur Benarasi palli r katan. Biyer dawat e ekbar porar jonno notun saree kinar dorkar nai. '
         'Blouse piece stitched, size 36.'),
        ('jamdani', 'ঢাকাই জামদানি, নীল', 'formal_wear', 900, 5000, '2022', 22000, 'firsthand',
         'হাতে বোনা, রূপগঞ্জের তাঁতির কাছ থেকে নেওয়া। পহেলা বৈশাখ, ফাল্গুন বা প্রোগ্রামে পরার জন্য। সাবধানে পরবেন, সুতা নরম।'),
        ('formal-suit', 'Grey suit 3 piece, slim fit (40)', 'formal_wear', 900, 4000, '2022', 18000, 'firsthand',
         'Interview, convocation, wedding reception. Coat, pant, waistcoat. Waist 32, can be opened up to 34. '
         'Tie free.'),
        ('prince-coat', 'Prince coat, maroon embroidery', 'formal_wear', 700, 3000, '2023', 12000, 'firsthand',
         'Holud or reception. Size M (38). Iron kore ready obosthay diye dibo.'),
        ('panjabi-set', 'ম্যাচিং পাঞ্জাবি ১০ পিস, প্রোগ্রামের জন্য', 'costume', 1500, 4000, '2023', 15000, 'firsthand',
         'বন্ধুদের গ্রুপের জন্য একই রঙের পাঞ্জাবি। M ৪টা, L ৪টা, XL ২টা। আকাশি রঙ। ধোয়া ও ইস্ত্রি করা।'),
        ('gold-jewelry', 'Bridal jewelry set, gold plated', 'jewelry', 1200, 6000, '2022', 14500, 'firsthand',
         'Choker, long haar, tikli, jhumka, churi, nath. Gold plated, real gold na. Photo te bojhar upay nai.'),
        ('pearl-set', 'Pearl necklace + earring set', 'jewelry', 300, 1500, '2022', 4800, 'firsthand',
         'Simple and elegant, works with saree or gown. Comes in a hard box.'),
        ('bangles', 'কাচের চুড়ি ও মেটাল চুড়ির কালেকশন', 'jewelry', 200, 600, '2023', 2800, 'firsthand',
         'প্রায় ১২ ডজন, নানা রঙের। গ্রুপ ফটোশুট বা নাচের প্রোগ্রামের জন্য। সাইজ ২.৪ আর ২.৬।'),
        ('wrist-watch', 'Classic chronograph watch, steel', 'watch', 500, 5000, '2021', 32000, 'firsthand',
         'Seiko, original with box. Wedding e suit er sathe ekta bhalo ghori dorkar hole. Please no water.'),
        ('sunglasses', 'Ray-Ban aviator (original)', 'sunglasses', 200, 2500, '2022', 14000, 'firsthand',
         'Beach trip or photoshoot. Lens e kono scratch nai, case shoho.'),
        ('dance-costume', 'Classical dance costume (Bharatanatyam)', 'costume', 800, 3000, '2021', 11000, 'secondhand',
         'For age 14-20, waist adjustable. Ghungur and head jewelry included. School and Shilpakala program e use kora.'),
        ('graduation-gown', 'Convocation gown + cap', 'costume', 300, 1000, '2022', 3800, 'firsthand',
         'Black gown for studio photo or informal batch photoshoot. Size free. University official one na, '
         'kintu chobite same lage.'),
    ],
    'electronics': [
        ('ps5', 'PS5 disc edition + 2 controller', 'other_elec', 1000, 15000, '2023', 75000, 'firsthand',
         'FC, GTA V, Spider-Man, Tekken installed. Weekend e bondhu ra mile khelben? Weekly nile onek kom pore.\n\n'
         'My account will stay logged in, please don\'t sign out.'),
        ('ps4', 'PS4 Slim 1TB, ১০+ গেমস সহ', 'other_elec', 500, 7000, '2019', 32000, 'secondhand',
         '২টা কন্ট্রোলার, HDMI তার। ঈদের ছুটিতে বাসায় খেলার জন্য ভালো। কন্ট্রোলারের অ্যানালগ ঠিক আছে, ড্রিফট নাই।'),
        ('macbook-pro', 'MacBook Pro 13" M1, 16/512', 'laptop', 1300, 20000, '2021', 155000, 'firsthand',
         'Video editing project er jonno. Final Cut and Resolve run very smooth. Battery health 91%. '
         'Sign in with your own Apple ID, wipe before returning.'),
        ('dell-laptop', 'Dell Latitude E6540, i5, 8GB RAM', 'laptop', 350, 4000, '2017', 32000, 'secondhand',
         'Office work, online exam, presentation. Windows 10, MS Office installed. Backup 3-4 hours. '
         'Charger original.'),
        ('gaming-laptop', 'Gaming laptop, RTX 3060, 144Hz', 'laptop', 1500, 20000, '2022', 135000, 'firsthand',
         'Rendering, Unreal Engine, Premiere sob chole. Ektu bhari (2.3 kg) and the fan gets loud under load, '
         'that is normal.'),
        ('ipad', 'iPad + Apple Pencil', 'tablet', 500, 7000, '2022', 48000, 'firsthand',
         'Digital drawing or note taking try korte chaile. Procreate ache. Screen protector lagano.'),
        ('samsung-tab', 'Samsung Galaxy Tab S7 FE, S Pen shoho', 'tablet', 450, 6000, '2021', 62000, 'secondhand',
         'Online class, field survey, menu display, sob kaje use hoyeche. 128GB.'),
        ('iphone', 'iPhone 13 (for shooting video)', 'smartphone', 900, 15000, '2022', 98000, 'firsthand',
         'Cinematic mode, 4K 60. Only for shooting, please do not log in to iCloud. 128GB free kore dibo.'),
        ('epson-projector', 'Full HD projector, অফিস বা ক্লাসের জন্য', 'projector', 900, 5000, '2020', 42000, 'secondhand',
         'প্রেজেন্টেশন, ট্রেনিং, খেলা দেখা, সব চলবে। HDMI আর VGA দুইটাই আছে। ল্যাম্পের ঘণ্টা এখনো অনেক বাকি।'),
        ('mini-projector', 'Optoma projector, movie night', 'projector', 600, 3000, '2019', 34000, 'firsthand',
         'Dark room e movie dekhar jonno. HDMI diye laptop ba TV stick lagaben. Din er alo te valo dekha jay na, agei bole dilam.'),
        ('bt-speaker', 'JBL Charge bluetooth speaker', 'speaker', 250, 2000, '2022', 15500, 'firsthand',
         'Picnic er bus e ba beach e. Waterproof. 15 hours er moto backup.'),
        ('smart-tv', '43" smart TV, event বা মেলার জন্য', 'tv', 800, 6000, '2022', 36000, 'firsthand',
         'Stall display, product demo, FIFA tournament. Wall mount o ache, table stand o ache. '
         'Transport e original box e diye dibo.'),
        ('printer', 'Epson ink tank printer (color)', 'printer', 350, 2500, '2021', 19500, 'firsthand',
         'Thesis submission er shomoy weekly niye jan. Ink full thakbe. 500 page er beshi print korle ink cost add hobe.'),
        ('scanner', 'Canon flatbed scanner', 'scanner', 200, 1500, '2020', 8500, 'secondhand',
         'পুরনো ছবি বা দলিল স্ক্যান করার জন্য। ইউএসবি দিয়েই চলে, আলাদা পাওয়ার লাগে না।'),
        ('router', 'TP-Link WiFi router', 'router', 70, 300, '2020', 1600, 'firsthand',
         'Event or temporary office er jonno. 10-15 device easily handle kore. Config ami kore dibo.'),
        ('vr-headset', 'Meta Quest 2 VR headset', 'other_elec', 900, 8000, '2022', 45000, 'firsthand',
         'Birthday party te bachcha boro sobai moja pay. Beat Saber installed. Glasses pore o use kora jay.'),
    ],
    'tools_equipment': [
        ('cordless-drill', 'Cordless drill 21V with 2 battery', 'drill_machine', 250, 1500, '2022', 5500, 'firsthand',
         'Curtain rod, shelf, TV mount lagate jothesto. Bit set included. Concrete e beshi chap diben na.'),
        ('hammer-drill', 'Hammer drill মেশিন, ঢালাই ছিদ্র করার জন্য', 'drill_machine', 400, 2500, '2021', 12500, 'secondhand',
         'এসি লাগানো, গ্রিল বসানো, ছাদের রড বসানোর কাজে চলবে। ৫টা বিট সাথে। মিস্ত্রিরা নিয়মিত নেয়।'),
        ('angle-grinder', 'Angle grinder 4 inch', 'power_tools', 250, 1500, '2021', 6800, 'secondhand',
         'Tiles and rod cutting. Disc nijer kinte hobe. Goggles and gloves shathe dibo, please use them.'),
        ('circular-saw', 'Circular saw for wood', 'power_tools', 400, 2500, '2021', 13500, 'firsthand',
         'Plywood, board, kath katar jonno. 7 inch blade. New blade lagano ache.'),
        ('jigsaw', 'Jigsaw মেশিন, ৫৭০ ওয়াট', 'power_tools', 250, 1200, '2022', 5200, 'firsthand',
         'বোর্ডে গোল বা বাঁকা ডিজাইন কাটার জন্য। ৫টা ব্লেড আছে। ফার্নিচার DIY করলে কাজে লাগবে।'),
        ('ladder', 'Aluminium ladder, 10 feet folding', 'ladder', 200, 1500, '2021', 9000, 'secondhand',
         'Bulb change, painting, fan cleaning. Holds 120 kg. Van e nite hobe, rickshaw te hoy na.'),
        ('extension-ladder', 'টেলিস্কোপিক মই ১২ ফুট', 'ladder', 300, 2000, '2023', 14000, 'firsthand',
         'গুটিয়ে আড়াই ফুট হয়ে যায়, গাড়ির ডিকিতে আঁটে। প্রতিটা ধাপে লক আছে।'),
        ('pressure-washer', 'High pressure washer (car/bike wash)', 'cleaning_equipment', 500, 2500, '2022', 13500, 'firsthand',
         'Gari, bike, chad, tiles sob porishkar hoy. 8 meter pipe, foam bottle ache. Normal tap er line e lagano jay.'),
        ('vacuum-cleaner', 'Vacuum cleaner, wet and dry', 'cleaning_equipment', 400, 2000, '2021', 12000, 'secondhand',
         'Sofa, carpet, notun basha clean korar jonno. 20 litre. Filter washed after each use.'),
        ('generator', 'Petrol generator 2.5 kVA', 'power_tools', 1500, 8000, '2020', 42000, 'secondhand',
         'লোডশেডিং বা বাইরের প্রোগ্রামের জন্য। লাইট, ফ্যান, সাউন্ড সিস্টেম চলবে, এসি চলবে না। তেল আপনার। '
         'ঘণ্টায় প্রায় ১ লিটার লাগে।'),
        ('welding-machine', 'Inverter welding machine 200A', 'power_tools', 600, 3500, '2021', 14500, 'secondhand',
         'Grill and gate repair. Holder, earth cable, shield ache. Must have experience.'),
        ('tool-box', 'Complete hand tool box, 100+ pcs', 'hand_tools', 200, 1200, '2022', 6500, 'firsthand',
         'Screwdriver, pliers, socket set, hammer, tape, level. Basha shift er shomoy eta thakle mistri dakte hoy na.'),
        ('paint-sprayer', 'Electric paint sprayer', 'power_tools', 300, 1500, '2022', 5800, 'firsthand',
         'Door, grill, furniture rong korte. Wall e plastic paint diteo parben jodi patla kore nen. '
         'Return er age clean kore diben.'),
        ('sewing-machine', 'সেলাই মেশিন (ইলেকট্রিক)', 'power_tools', 250, 2500, '2020', 12500, 'secondhand',
         'সেলাই শিখতে চাইলে বা ঈদের আগে কয়েকদিনের জন্য নিতে পারেন। জিগজ্যাগসহ ১২ রকম সেলাই হয়।'),
        ('lawn-mower', 'Grass cutter / lawn mower', 'power_tools', 600, 3000, '2021', 21000, 'secondhand',
         'Bagan bari or school field. Petrol engine. Chalano ektu shikhiye dite hobe, 10 minute lagbe.'),
    ],
    'musical_instruments': [
        ('yamaha-f310', 'Yamaha FG acoustic guitar', 'guitar', 250, 2000, '2020', 16500, 'firsthand',
         'Most trusted beginner guitar. New strings last month. Capo, pick and padded bag included.'),
        ('electric-guitar', 'Electric guitar (Strat style) + cable', 'guitar', 400, 3500, '2019', 28000, 'secondhand',
         'Jamming or studio recording er jonno. Action low kora. Amp lagle amar onno listing dekhte paren.'),
        ('bass-guitar', 'Bass guitar, 4 string', 'guitar', 450, 4000, '2020', 32000, 'firsthand',
         'Campus band er show er age onek request ashe, so please book early. Gig bag and strap ache.'),
        ('ukulele', 'Ukulele, concert size', 'guitar', 120, 800, '2022', 4500, 'firsthand',
         'ট্যুরে নিয়ে যাওয়ার জন্য একদম পারফেক্ট, ওজন নাই বললেই চলে। টিউনার ক্লিপ ফ্রি।'),
        ('keyboard', 'Yamaha PSR keyboard, 61 keys', 'keyboard', 500, 4000, '2021', 29000, 'firsthand',
         'Touch response ache, so practice er jonno bhalo. Stand, adapter, sustain pedal shoho.'),
        ('digital-piano', 'Digital piano 88 weighted keys', 'keyboard', 1200, 10000, '2021', 78000, 'firsthand',
         'For recital, recording or exam preparation. Heavy, needs two people and a CNG at least.'),
        ('harmonium', 'হারমোনিয়াম, জার্মান রিড, স্কেল চেঞ্জার', 'harmonium', 400, 3000, '2018', 24000, 'secondhand',
         'সুর একদম ঠিক আছে, গত বছর টিউন করানো। গানের অনুষ্ঠান বা বাচ্চার গান শেখার জন্য মাসিকও নিতে পারেন।'),
        ('tabla', 'তবলা-বায়া সেট', 'tabla', 350, 2000, '2021', 9500, 'firsthand',
         'হাতুড়ি, বিড়া আর কভার সহ। C# স্কেলে বাঁধা। রোদে বা ভেজা জায়গায় রাখবেন না।'),
        ('drum-kit', '5 piece drum kit with cymbals', 'drum', 1800, 10000, '2019', 62000, 'secondhand',
         'Show or rehearsal. Pearl shells, hi-hat, crash, ride. Sticks nijer. Setup korte ami help korte pari.'),
        ('cajon', 'Cajon box drum', 'drum', 250, 1500, '2022', 8500, 'firsthand',
         'Unplugged session er jonno best. Snare sound adjustable. Carry bag ache.'),
        ('violin', 'Violin 4/4 full size', 'violin', 300, 2000, '2021', 12500, 'firsthand',
         'Learner level. Bow, rosin, shoulder rest, hard case. 3 months learning package monthly nile bhalo hobe.'),
        ('flute', 'বাঁশি সেট, ৬টা স্কেল', 'other_music', 150, 600, '2022', 3800, 'firsthand',
         'C, D, E, F, G, A। কুষ্টিয়ার কারিগরের বানানো। কাপড়ের ব্যাগে থাকে।'),
        ('guitar-amp', 'Guitar amplifier 40W', 'amplifier', 400, 3000, '2020', 21000, 'secondhand',
         'Clean and overdrive channel. Room practice and small cafe gig er jonno enough. Reverb kaj kore.'),
        ('studio-mic', 'Condenser mic + audio interface', 'microphone', 500, 4000, '2022', 26000, 'firsthand',
         'Home studio kit: mic, shock mount, pop filter, Focusrite interface, XLR cable. '
         'Song cover, podcast, voice over.'),
        ('saxophone', 'Alto saxophone', 'other_music', 900, 8000, '2018', 55000, 'secondhand',
         'Pads changed recently. New reed ekta dibo, mouthpiece sanitize kora. For people who already play.'),
        ('dotara', 'দোতারা, হাতে বানানো', 'other_music', 250, 1500, '2021', 7000, 'firsthand',
         'বাউল গানের অনুষ্ঠান বা ফটোশুটের জন্য। আওয়াজ মিষ্টি। বাড়তি এক সেট তার দিয়ে দিব।'),
    ],
    'other': [
        ('wheelchair', 'Wheelchair, folding (patient use)', 'other', 150, 1500, '2022', 9500, 'firsthand',
         'Bought for my father after surgery, ar lagche na. Clean and sanitized. '
         'Weekly or monthly nile kom rakhbo, jar dorkar tar jonno.'),
        ('hospital-bed', 'হাসপাতাল বেড, ২ ফাংশন, মাসিক ভাড়া', 'other', 300, 5000, '2021', 38000, 'secondhand',
         'বাসায় রোগী রাখার জন্য। মাথা আর পায়ের দিক উঠানো যায়। ম্যাট্রেস আছে। লিফট না থাকলে আগে জানাবেন।'),
        ('oxygen-concentrator', 'Oxygen concentrator 5 litre', 'other', 700, 8000, '2021', 52000, 'firsthand',
         'Serviced 2 months ago. New nasal cannula diye dibo. Please use only on doctor\'s advice. '
         'Backup power er babostha rakhben.'),
        ('baby-crib', 'Baby cot, সাদা', 'other', 150, 2000, '2021', 12000, 'secondhand',
         'Bachcha boro hoye geche. 0-3 years. Mattress included. Monthly preferred.'),
        ('car-seat', 'Child car seat, 9 months to 4 years', 'other', 200, 2000, '2022', 13500, 'firsthand',
         'Long drive er jonno must. Seat belt diye lagano jay, ISOFIX lagbe na. Cover washed.'),
        ('aquarium', 'Aquarium 3 feet with stand + filter', 'other', 150, 1500, '2020', 8500, 'secondhand',
         'Office decoration or shop opening er jonno. Mach apnar. Light, filter, stone sob ache.'),
        ('pet-carrier', 'Pet carrier box (cat/small dog)', 'other', 100, 600, '2023', 3200, 'firsthand',
         'Vet e niye jawa ba bus journey er jonno. Airline approved size. Disinfect kore dei protibar.'),
        ('telescope', 'Telescope 70mm, চাঁদ দেখার জন্য', 'other', 500, 3000, '2021', 16500, 'firsthand',
         'Moon craters and Jupiter\'s moons are clearly visible from my rooftop. Bachchader science fair er jonno o bhalo. '
         'Tripod included.'),
        ('board-games', 'Board game collection (12 games)', 'other', 300, 1500, '2022', 13000, 'firsthand',
         'Catan, Monopoly, Uno, Jenga, Scrabble, Ludo, ar o koyekta. Hangout er jonno. Please count the pieces.'),
        ('carrom-board', 'ক্যারম বোর্ড, বড় সাইজ', 'other', 150, 1000, '2021', 6500, 'secondhand',
         'স্ট্যান্ড, গুটি, স্ট্রাইকার, লাইট আর এক কৌটা পাউডার। রমজান বা শীতের রাতে এলাকার ছেলেদের জমে।'),
        ('book-set', 'CSE programming বই সেট', 'other', 60, 800, '2023', 4500, 'secondhand',
         'C++, Python, Perl, data structure, university r CSE course er boi. Monthly niye poren, shesh hole ferot den. '
         'Halka pencil daag ache.'),
        ('ips-inverter', 'IPS with battery, 4 fan 6 light', 'other', 350, 5000, '2021', 32000, 'secondhand',
         'গরমের সিজনে মাসিক ভাড়া দেই। ব্যাকআপ ৩ ঘণ্টার মতো। লাইন লাগাতে ইলেকট্রিশিয়ান লাগবে।'),
        ('room-heater', 'Room heater, oil filled', 'other', 200, 1200, '2022', 9500, 'firsthand',
         'For elderly people or newborn in winter. Silent, batash shukay na. 2000W, so use a good socket.'),
        ('air-cooler', 'Portable air cooler 20L', 'other', 250, 2000, '2022', 13500, 'firsthand',
         'Small event or bedroom. Ice dile aro thanda. Wheel ache so moving is easy.'),
        ('typewriter', 'পুরনো টাইপরাইটার (শো-পিস / শুটিং প্রপ)', 'other', 400, 3000, '1998', 8000, 'secondhand',
         'নাটক, ফটোশুট বা ক্যাফে ডেকোরেশনের জন্য। কি গুলা চলে, রিবন শুকনা। খুব সাবধানে নাড়াচাড়া করবেন।'),
    ],
}

# A few shorthand types above have no exact match in PRODUCT_TYPE_CHOICES.
PRODUCT_TYPE_ALIASES = {
    'other_camp': 'other',
    'other_elec': 'other',
    'other_music': 'other',
}

# Not publicly visible: shown to their owner under "My listings".
DRAFT_KEYS = {'flute', 'lawn-mower'}
SUSPENDED_KEYS = {'road-bike'}

# Price shape per category: one-off event gear is day-only.
DAY_ONLY_CATEGORIES = {'event_party', 'fashion_accessories'}
