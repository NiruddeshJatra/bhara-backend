"""
Demo review and rental-note copy for `seed_demo`. (rating, comment) pairs.
"""

# Renter → owner, specific to what was rented.
CATEGORY_REVIEWS = {
    'photography_videography': [
        (5, 'Cousin er biyer jonno niyechilam. Battery full charge chilo, card o khali kore diyeche. Great experience.'),
        (4, 'Good condition. One battery drains a bit fast, but the second one covered the whole day.'),
        (5, 'ছবির কোয়ালিটি দারুণ। ব্যাগ থেকে শুরু করে সব কিছু গোছানো ছিল।'),
        (5, 'Used it for a two day shoot in Bandarban. No issues at all.'),
        (4, 'Description er sathe mil ache. Lens ta ektu dust chilo, muche nile thik.'),
        (5, 'Owner explained the settings before handover, which really helped a beginner like me.'),
        (3, 'Works fine but the strap was torn. Had to buy one outside.'),
    ],
    'sports_outdoor': [
        (5, 'Brake, gear sob perfect. 3 din chalaisi, kono problem hoy nai.'),
        (4, 'Good for the price. Seat was a little hard for long rides.'),
        (5, 'টুর্নামেন্টের জন্য নিয়েছিলাম, সবাই প্রশংসা করেছে।'),
        (4, 'As described. Delivery was one hour late, but they called ahead.'),
        (5, 'Better than buying a new one for a single weekend.'),
    ],
    'camping_hiking': [
        (5, 'Sajek e 2 raat chilam, brishti hoise kintu bhitore pani dhuke nai!'),
        (5, 'Clean and dry, no bad smell. All parts were there.'),
        (4, 'জিনিস ভালো, তবে ওজন একটু বেশি লেগেছে ট্রেকিংয়ের জন্য।'),
        (4, 'Good quality. An instruction paper would help first timers.'),
        (5, 'Nijhum Dwip trip er jonno niyechilam. Abar nibo inshaAllah.'),
    ],
    'travel_luggage': [
        (5, 'আব্বু-আম্মুর ওমরাহ যাত্রার জন্য নিয়েছিলাম। চাকা, লক সব ঠিক ছিল।'),
        (4, 'Few scratches outside, as mentioned. Very spacious.'),
        (5, 'Saved me around 8 thousand taka. Used for 2 weeks in Malaysia.'),
        (5, 'Clean inside, no smell. Will rent again for the next trip.'),
    ],
    'event_party': [
        (5, 'Holud er program e sobai jiggesh korse kothay theke nisi. Excellent.'),
        (4, 'সব ঠিক ছিল, একটা তার একটু লুজ ছিল, পরে পাল্টে দিয়েছে।'),
        (5, 'On time delivery and they helped with the setup. Lifesaver for our rooftop event.'),
        (3, 'Product is okay, but pickup after the event was late at night.'),
        (5, 'Decorator er cheye onek kom khoroche program namay felsi.'),
        (4, 'Sound was enough for around 120 guests. Good value.'),
    ],
    'fashion_accessories': [
        (5, 'ছবিতে যেমন, বাস্তবে আরও সুন্দর। একদম পরিষ্কার ছিল।'),
        (5, 'Perfect fitting, dry cleaned and ironed. Nobody guessed it was rented!'),
        (4, 'Beautiful work. The blouse needed a little fitting.'),
        (4, 'Size ta ektu boro chilo, kintu pin diye manage korsi.'),
    ],
    'electronics': [
        (5, 'Eid er chuti ta jome gese. Controller duita e notun er moto.'),
        (5, 'Fast machine, charger and everything included. Finished my project on time.'),
        (4, 'ভালো কাজ করেছে। চার্জার তারটা একটু ছোট।'),
        (4, 'Good condition overall. It heats up a little on long use.'),
        (5, 'Presentation er jonno niyechilam, 10 minute e setup hoye gese.'),
        (3, 'Works, but the battery backup was less than I expected.'),
    ],
    'tools_equipment': [
        (5, 'পর্দার রড আর ৩টা শেলফ লাগিয়েছি। একদিনের জন্য কেনার মানে হয় না।'),
        (4, 'Powerful. One of the bits was blunt, the others were fine.'),
        (5, 'Mistri er khoroch beche gese. Clean obosthay peyechi.'),
        (4, 'Does the job. A bit noisy but that is normal.'),
    ],
    'musical_instruments': [
        (5, 'Well maintained, stayed in tune through the whole show.'),
        (5, 'সুর চমৎকার। অনুষ্ঠানে সবাই জিজ্ঞেস করেছে কোথা থেকে নেওয়া।'),
        (4, 'Good sound. The bag zipper needs fixing.'),
        (5, 'Campus er program e bajaisi. Bhai khub helpful.'),
    ],
    'other': [
        (5, 'হঠাৎ দরকার হয়েছিল, সেদিনই পেয়ে গেছি। অনেক ধন্যবাদ।'),
        (5, 'Very clean and exactly as described. The family was really helpful.'),
        (4, 'Good. Delivery guy could not find the address at first.'),
        (5, 'Kinle 10 hajar lagto, 2 saptaher kaj olpo takay hoye gelo.'),
    ],
}

# Renter → owner, works for anything.
GENERAL_REVIEWS = [
    (5, 'Smooth process from start to end. Deposit was settled the same day.'),
    (5, 'যেমন বলা ছিল ঠিক তেমনই। আবার নিব।'),
    (4, 'Overall bhalo experience. Recommended.'),
    (5, 'Polite owner, flexible with timing.'),
    (4, 'Good product, fair price.'),
    (5, 'First time renting something online. Was a bit worried, but it went really well.'),
    (4, 'ভালো। সময়মতো পেয়েছি।'),
    (5, 'Obostha onek bhalo, notun er motoi.'),
    (5, 'Bhara team checked everything in front of me. Felt safe.'),
    (4, 'Everything worked. Packaging could be better.'),
]

# Owner → renter.
OWNER_REVIEWS = [
    (5, 'সময়মতো ফেরত দিয়েছে, খুব যত্ন করে ব্যবহার করেছে।'),
    (5, 'Returned clean and on time. Would happily rent to them again.'),
    (5, 'Khub bhodro manush. Jinish ekdom thik obosthay peyechi.'),
    (4, 'Returned a few hours late but informed me before.'),
    (5, 'Responsible renter. No damage, no drama.'),
    (4, 'All good. Please keep the box next time.'),
    (5, 'আবার ভাড়া দিতে কোনো আপত্তি নেই।'),
    (5, 'Handled it carefully. Recommended for other owners.'),
    (4, 'Bhalo. Ektu dhula chilo, baki sob thik.'),
    (5, 'Clear about the dates and the purpose. Easy to deal with.'),
]

# (purpose, note) on the rental request.
RENTAL_NOTES = [
    ('event', 'বড় ভাইয়ের বিয়ের জন্য লাগবে। আগের দিন বিকালে পেলে ভালো হয়।'),
    ('personal', 'Family trip to Sylhet. Will return the next morning.'),
    ('event', 'Rooftop birthday party, around 30 guests.'),
    ('professional', 'Client shoot in Banani. Please include all the accessories.'),
    ('personal', 'Prothombar nicchi, ektu use dekhiye dile bhalo hoy.'),
    ('personal', ''),
    ('event', 'University er annual program. 2 diner jonno.'),
    ('professional', 'Office event. Need an invoice if possible.'),
    ('other', 'বাসার কাজের জন্য, একদিনেই শেষ হবে।'),
    ('personal', 'Cox\'s Bazar tour with friends. Shabdhane rakhbo.'),
    ('personal', 'Kinar age try kore dekhte chai.'),
    ('event', 'Gaye holud on Friday. Morning delivery please.'),
]
