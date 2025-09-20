# medicine_knowledge_base.py
# This file contains the comprehensive medicine knowledge base for the medical AI assistant.

medicine_knowledge_base = {
    # Pain, Fever & Inflammation
    'paracetamol': {
        'use': [
            '- Reduces fever',
            '- Relieves mild to moderate pain',
            '- Used for headaches',
            '- Used for muscle aches',
            '- Used for arthritis',
            '- Used for backache',
            '- Used for toothaches',
        ],
        'summary': 'Paracetamol (acetaminophen) is a common painkiller and antipyretic. It is used to treat fever and mild to moderate pain, including headaches, muscle aches, arthritis, backache, and toothaches. It works by blocking the production of prostaglandins, chemicals in the body that cause inflammation and swelling. Paracetamol is generally safe when used as directed, but overdosing can cause serious harm to the liver.'
    },
    'ibuprofen': {
        'use': [
            '- Reduces inflammation',
            '- Relieves pain',
            '- Reduces fever',
            '- Used for arthritis',
            '- Used for menstrual cramps',
            '- Used for muscle aches',
            '- Used for minor injuries',
        ],
        'summary': 'Ibuprofen is a nonsteroidal anti-inflammatory drug (NSAID) used to reduce fever and treat pain or inflammation caused by many conditions such as headache, toothache, back pain, arthritis, menstrual cramps, or minor injury. It works by blocking the body’s production of substances that cause inflammation. Ibuprofen should be taken with food to reduce stomach upset. Overuse can cause stomach ulcers or kidney problems.'
    },
    'naproxen': {
        'use': [
            '- Longer-lasting pain relief',
            '- Used for arthritis',
            '- Used for menstrual cramps',
            '- Used for muscle pain',
            '- Used for back pain',
        ],
        'summary': 'Naproxen is a nonsteroidal anti-inflammatory drug (NSAID) that provides longer-lasting pain relief compared to ibuprofen. It is commonly used for arthritis, menstrual cramps, muscle pain, and back pain. It should be taken with food to minimize stomach upset.'
    },
    'diclofenac': {
        'use': [
            '- Strong anti-inflammatory',
            '- Used for joint pain',
            '- Used for muscle pain',
            '- Used for arthritis',
            '- Used for sprains and strains',
        ],
        'summary': 'Diclofenac is a potent NSAID used to treat joint and muscle pain, arthritis, and injuries such as sprains and strains. It is available in oral and topical forms. Prolonged use can increase the risk of gastrointestinal and cardiovascular side effects.'
    },
    'mefenamic acid': {
        'use': [
            '- Menstrual cramps',
            '- Pain relief',
            '- Used for muscle pain',
            '- Used for dental pain',
        ],
        'summary': 'Mefenamic acid is an NSAID mainly used for the relief of menstrual pain (dysmenorrhea) and other mild to moderate pain such as muscle or dental pain. It should be used for short periods and with caution in people with stomach or kidney problems.'
    },
    'aspirin': {
        'use': [
            'Pain relief',
            'Fever reduction',
            'Anti-inflammatory',
            'Blood thinner for heart attack/stroke prevention'
        ],
        'summary': 'Aspirin is used to reduce pain, fever, or inflammation. It is also used as an antiplatelet agent to reduce the risk of heart attack and stroke.'
    },
    # Cold, Allergy & Sinus Relief
    'cetirizine': {
        'use': [
            '- Relieves allergy symptoms',
            '- Used for hay fever',
            '- Used for runny nose',
            '- Used for sneezing',
            '- Used for itchy or watery eyes',
            '- Used for hives',
            '- Used for itching',
        ],
        'summary': 'Cetirizine is a non-drowsy antihistamine used to relieve allergy symptoms such as watery eyes, runny nose, sneezing, hives, and itching. It is effective for seasonal allergies and hay fever.'
    },
    'loratadine': {
        'use': [
            '- Long-lasting allergy relief',
            '- Used for hay fever',
            '- Used for runny nose',
            '- Used for sneezing',
            '- Used for itchy or watery eyes',
        ],
        'summary': 'Loratadine is a long-acting, non-drowsy antihistamine used to relieve symptoms of seasonal allergies, including runny nose, sneezing, and itchy or watery eyes.'
    },
    'diphenhydramine': {
        'use': [
            '- Allergy relief',
            '- Motion sickness',
            '- Sleep aid',
            '- Used for itching',
            '- Used for cough suppression',
        ],
        'summary': 'Diphenhydramine is a first-generation antihistamine used for allergy relief, motion sickness, and as a short-term sleep aid. It can cause drowsiness and is sometimes used in cough and cold preparations.'
    },
    'chlorpheniramine': {
        'use': [
            '- Runny nose',
            '- Sneezing',
            '- Allergy relief',
            '- Used for cold symptoms',
        ],
        'summary': 'Chlorpheniramine is an antihistamine used to relieve symptoms of allergy, hay fever, and the common cold, such as runny nose and sneezing. It may cause drowsiness.'
    },
    'pseudoephedrine': {
        'use': [
            '- Nasal decongestion',
            '- Used for sinus congestion',
            '- Used for cold symptoms',
        ],
        'summary': 'Pseudoephedrine is a decongestant that shrinks blood vessels in the nasal passages. It is used to relieve nasal or sinus congestion caused by the common cold, sinusitis, or allergies. Use with caution in people with high blood pressure.'
    },
    'montelukast': {
        'use': [
            '- Allergic rhinitis',
            '- Asthma prevention',
            '- Used for seasonal allergies',
        ],
        'summary': 'Montelukast is a leukotriene receptor antagonist used for the maintenance treatment of asthma and to relieve symptoms of seasonal allergies. It is not a rescue medication for acute asthma attacks.'
    },
    'amoxicillin': {
        'use': [
            '- Common antibiotic for infections',
            '- Used for throat infections',
            '- Used for ear infections',
            '- Used for sinusitis',
            '- Used for pneumonia',
            '- Used for urinary tract infections',
            '- Used for skin infections',
        ],
        'summary': 'Amoxicillin is a penicillin-type antibiotic used to treat a wide variety of bacterial infections, including throat, ear, sinus, urinary tract, and skin infections. Complete the full course as prescribed.'
    },
    'azithromycin': {
        'use': [
            '- Respiratory infections',
            '- Skin infections',
            '- Ear infections',
            '- Sexually transmitted infections',
            '- Sinusitis',
            '- Pneumonia',
        ],
        'summary': 'Azithromycin is a macrolide antibiotic used to treat respiratory, skin, ear, and some sexually transmitted infections. It is usually taken once daily for a short course.'
    },
    'ciprofloxacin': {
        'use': [
            '- Urinary tract infections',
            '- Gastrointestinal infections',
            '- Used for traveler’s diarrhea',
            '- Used for bone and joint infections',
        ],
        'summary': 'Ciprofloxacin is a broad-spectrum fluoroquinolone antibiotic used to treat urinary tract, gastrointestinal, bone, and joint infections. It should be used only when prescribed and not for viral infections.'
    },
    'clotrimazole': {
        'use': [
            '- Antifungal',
            '- Used for skin infections',
            '- Used for vaginal yeast infections',
            '- Used for athlete’s foot',
        ],
        'summary': 'Clotrimazole is an antifungal medication used to treat skin and vaginal yeast infections, including athlete’s foot and ringworm. It is available as a cream, lotion, or tablet.'
    },
    'fluconazole': {
        'use': [
            '- Fungal infections',
            '- Used for yeast infections',
            '- Used for oral thrush',
            '- Used for systemic fungal infections',
        ],
        'summary': 'Fluconazole is an antifungal medication used to treat and prevent a variety of fungal and yeast infections, including vaginal yeast infections and oral thrush.'
    },
    'neomycin/polymyxin b': {
        'use': [
            '- Topical antibiotic',
            '- Used for eye infections',
            '- Used for skin infections',
        ],
        'summary': 'Neomycin and polymyxin B are antibiotics used together in topical preparations to treat eye and skin infections. They are not for oral use.'
    },
    # Stomach & Gut Issues
    'loperamide': {
        'use': [
            '- Diarrhea',
            '- Reduces bowel movements',
            '- Used for traveler’s diarrhea',
        ],
        'summary': 'Loperamide is an anti-diarrheal medication used to reduce the frequency of diarrhea. It works by slowing the movement of the gut. It is not for use in children under 2 years old.'
    },
    'domperidone': {
        'use': [
            '- Nausea',
            '- Vomiting',
            '- Improves stomach emptying',
        ],
        'summary': 'Domperidone is used to relieve nausea and vomiting and to improve stomach emptying in certain digestive disorders. It should be used under medical supervision.'
    },
    'ondansetron': {
        'use': [
            '- Nausea',
            '- Vomiting',
            '- Used for chemotherapy-induced nausea',
        ],
        'summary': 'Ondansetron is an antiemetic used to prevent nausea and vomiting caused by cancer chemotherapy, radiation therapy, or surgery.'
    },
    'ranitidine': {
        'use': [
            '- Heartburn',
            '- Gastritis',
            '- Reduces stomach acid',
        ],
        'summary': 'Ranitidine is a histamine-2 blocker that reduces the amount of acid your stomach produces. It is used to treat and prevent ulcers, heartburn, and gastritis. (Note: Ranitidine has been withdrawn in some countries due to safety concerns.)'
    },
    'famotidine': {
        'use': [
            '- Heartburn',
            '- Gastritis',
            '- Reduces stomach acid',
        ],
        'summary': 'Famotidine is a histamine-2 blocker used to treat and prevent ulcers, heartburn, and gastritis by reducing stomach acid production.'
    },
    'pantoprazole': {
        'use': [
            '- Acid reflux',
            '- GERD',
            '- Stomach ulcers',
            '- Reduces stomach acid',
        ],
        'summary': 'Pantoprazole is a proton pump inhibitor (PPI) used to treat acid reflux, GERD, and stomach ulcers by reducing the amount of acid produced in the stomach.'
    },
    'omeprazole': {
        'use': [
            '- Reduces stomach acid',
            '- Used for acid reflux',
            '- Used for heartburn',
            '- Used for stomach ulcers',
            '- Used for gastroesophageal reflux disease (GERD)',
            '- Used for Zollinger-Ellison syndrome',
            '- Promotes healing of esophagus',
        ],
        'summary': 'Omeprazole is a proton pump inhibitor (PPI) that decreases the amount of acid produced in the stomach. It is used to treat symptoms of gastroesophageal reflux disease (GERD), ulcers, and other conditions caused by excess stomach acid.'
    },
    'simethicone': {
        'use': [
            '- Gas relief',
            '- Bloating',
            '- Used for infant colic',
        ],
        'summary': 'Simethicone is an anti-foaming agent used to relieve painful pressure caused by excess gas in the stomach and intestines.'
    },
    'activated charcoal': {
        'use': [
            '- Mild poisoning',
            '- Gas',
            '- Bloating',
        ],
        'summary': 'Activated charcoal is used to treat mild poisoning and to relieve gas and bloating. It works by binding to toxins and gases in the gut.'
    },
    'probiotics': {
        'use': [
            '- Gut health',
            '- Used during or after antibiotics',
            '- Restores healthy gut bacteria',
        ],
        'summary': 'Probiotics are live bacteria and yeasts that are beneficial for digestive health. They are often used during or after antibiotic treatment to restore healthy gut flora.'
    },
    # Skin and Wound Care
    'hydrocortisone cream': {
        'use': [
            '- Mild eczema',
            '- Allergies',
            '- Rashes',
            '- Itching',
        ],
        'summary': 'Hydrocortisone cream is a mild corticosteroid used to reduce inflammation, itching, and redness caused by eczema, allergies, and rashes.'
    },
    'mupirocin': {
        'use': [
            '- Bacterial skin infections',
            '- Impetigo',
            '- Minor wounds',
        ],
        'summary': 'Mupirocin is a topical antibiotic used to treat bacterial skin infections such as impetigo and minor wounds.'
    },
    'betadine': {
        'use': [
            '- Wound antiseptic',
            '- Used for minor cuts',
            '- Used for scrapes',
        ],
        'summary': 'Betadine (povidone-iodine) is an antiseptic used for cleaning wounds, minor cuts, and scrapes to prevent infection.'
    },
    'calamine lotion': {
        'use': [
            '- Itching',
            '- Sunburn',
            '- Skin irritation',
        ],
        'summary': 'Calamine lotion is used to relieve itching, sunburn, and minor skin irritations. It has a soothing and cooling effect.'
    },
    'ketoconazole': {
        'use': [
            '- Antifungal cream',
            '- Used for ringworm',
            '- Used for athlete’s foot',
            '- Used for jock itch',
        ],
        'summary': 'Ketoconazole is an antifungal cream used to treat skin infections such as ringworm, athlete’s foot, and jock itch.'
    },
    'terbinafine': {
        'use': [
            '- Antifungal cream',
            '- Used for ringworm',
            '- Used for athlete’s foot',
            '- Used for jock itch',
        ],
        'summary': 'Terbinafine is an antifungal cream used to treat fungal skin infections including ringworm, athlete’s foot, and jock itch.'
    },
    'aloe vera gel': {
        'use': [
            '- Burns',
            '- Skin soothing',
            '- Sunburn',
        ],
        'summary': 'Aloe vera gel is used to soothe burns, sunburn, and minor skin irritations. It has cooling and moisturizing properties.'
    },
    # Miscellaneous
    'ors': {
        'use': [
            '- Rehydration during diarrhea',
            '- Prevents dehydration',
            '- Used for vomiting',
        ],
        'summary': 'ORS (Oral Rehydration Salts) is a mixture of salts and sugar used to prevent and treat dehydration, especially during diarrhea and vomiting. It helps replace lost fluids and electrolytes.'
    },
    'multivitamins': {
        'use': [
            '- Nutritional support',
            '- Used for vitamin deficiencies',
            '- General health maintenance',
        ],
        'summary': 'Multivitamins are supplements containing a combination of vitamins and minerals used to support overall health and treat vitamin deficiencies.'
    },
    'iron': {
        'use': [
            '- Treats iron deficiency anemia',
            '- Used for fatigue',
            '- Used for pregnancy',
        ],
        'summary': 'Iron supplements are used to treat or prevent iron deficiency anemia, which can cause fatigue and weakness. They are often recommended during pregnancy.'
    },
    'b-complex': {
        'use': [
            '- Nutritional support',
            '- Used for nerve health',
            '- Used for energy metabolism',
        ],
        'summary': 'B-complex vitamins are a group of B vitamins that support nerve health, energy metabolism, and overall well-being.'
    },
    'electrolyte powder': {
        'use': [
            '- Dehydration',
            '- Fatigue',
            '- Used for sports recovery',
        ],
        'summary': 'Electrolyte powders are used to replenish lost electrolytes and fluids during dehydration, fatigue, or after intense physical activity.'
    },
    'permethrin': {
        'use': [
            '- Lice treatment',
            '- Used for scabies',
        ],
        'summary': 'Permethrin is an anti-parasitic medication used as a topical treatment for lice and scabies.'
    },
    'zinc': {
        'use': [
            '- Immunity',
            '- Diarrhea in children',
            '- Wound healing',
        ],
        'summary': 'Zinc supplements are used to support immune function, treat diarrhea in children, and promote wound healing.'
    },
    "betaloc": {
        "use": [
            "Treatment of high blood pressure (hypertension)",
            "Management of angina pectoris (chest pain)",
            "Control of heart rhythm disorders (arrhythmias)",
            "Prevention of heart attacks"
        ],
        "summary": "Betaloc (metoprolol) is a beta-blocker used to treat high blood pressure, angina, and certain heart rhythm disorders. It works by slowing the heart rate and reducing the heart's workload, helping to prevent strokes, heart attacks, and kidney problems."
    },
    "dorzolamidum": {
        "use": [
            "Treatment of increased intraocular pressure in glaucoma",
            "Management of ocular hypertension"
        ],
        "summary": "Dorzolamidum (dorzolamide) is a carbonic anhydrase inhibitor used as an eye drop to lower high pressure inside the eye, commonly in glaucoma or ocular hypertension. It helps prevent vision loss by reducing fluid production in the eye."
    },
    "cimetidine": {
        "use": [
            "Treatment of stomach ulcers",
            "Management of gastroesophageal reflux disease (GERD)",
            "Relief of heartburn and indigestion"
        ],
        "summary": "Cimetidibe (cimetidine) is a histamine H2-receptor antagonist that reduces stomach acid production. It is used to treat and prevent ulcers, manage GERD, and relieve symptoms of heartburn and indigestion."
    },
    "oxprelol": {
        "use": [
            "Treatment of high blood pressure (hypertension)",
            "Management of angina pectoris (chest pain)",
            "Control of certain heart rhythm disorders"
        ],
        "summary": "Oxprelol (oxprenolol) is a non-selective beta-blocker used to treat high blood pressure, angina, and some heart rhythm disorders. It works by blocking the effects of adrenaline on the heart and blood vessels, helping to lower blood pressure and reduce chest pain."
    },
    'dolo 650': {
        'use': [
            '- Reduces fever',
            '- Relieves mild to moderate pain',
            '- Used for headaches',
            '- Used for muscle aches',
            '- Used for cold and flu symptoms',
        ],
        'summary': 'Dolo 650 is a brand of paracetamol (acetaminophen) used to reduce fever and relieve mild to moderate pain, including headaches, muscle aches, and symptoms of cold and flu. It is generally safe when used as directed, but overdosing can cause serious liver damage.'
    },
    'cetirizine': {
        'use': [
            '- Relieves allergy symptoms',
            '- Used for hay fever',
            '- Used for runny nose',
            '- Used for sneezing',
            '- Used for itchy or watery eyes',
            '- Used for hives',
            '- Used for itching',
        ],
        'summary': 'Cetirizine is a non-drowsy antihistamine used to relieve allergy symptoms such as watery eyes, runny nose, sneezing, hives, and itching. It is effective for seasonal allergies and hay fever.'
    },
}
