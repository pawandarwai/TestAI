"""
Script to build backend/app/data/foods.json with 100 popular Indian packaged products.
Categories:
- Biscuits & Cookies
- Chips, Crisps & Namkeen
- Noodles & Instant Meals
- Beverages & Juices
- Dairy Products
- Breakfast & Cereals
- Chocolates & Sweets
"""

import json
from pathlib import Path

FOODS = [
    # ------------------ Biscuits & Cookies (1-18) ------------------
    {
        "id": "ind_bisc_001",
        "name": "Parle-G Glucose Biscuits",
        "brand": "Parle",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 454.0,
            "sugar_g": 26.5,
            "saturated_fat_g": 6.5,
            "sodium_mg": 280.0,
            "fibre_g": 1.8,
            "protein_g": 6.8
        },
        "ingredients": ["Wheat Flour (Atta)", "Sugar", "RBD Palm Oil", "Invert Sugar Syrup", "Leavening Agents (E503ii, E500ii)", "Salt", "Milk Solids", "Artificial Vanilla Flavour"],
        "additives": ["E503(ii)", "E500(ii)"],
        "estimated": False
    },
    {
        "id": "ind_bisc_002",
        "name": "Britannia Good Day Butter Biscuits",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 490.0,
            "sugar_g": 22.0,
            "saturated_fat_g": 11.0,
            "sodium_mg": 320.0,
            "fibre_g": 1.5,
            "protein_g": 7.0
        },
        "ingredients": ["Refined Wheat Flour (Maida)", "Sugar", "Edible Vegetable Oil (Palm)", "Butter (2%)", "Invert Sugar Syrup", "Milk Solids", "Raising Agents (E503ii, E500ii)", "Emulsifier (E322)", "Iodised Salt"],
        "additives": ["E503(ii)", "E500(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_003",
        "name": "Britannia Marie Gold",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 444.0,
            "sugar_g": 21.0,
            "saturated_fat_g": 4.5,
            "sodium_mg": 290.0,
            "fibre_g": 2.2,
            "protein_g": 8.1
        },
        "ingredients": ["Refined Wheat Flour (Maida)", "Sugar", "Refined Palm Oil", "Invert Sugar Syrup", "Milk Solids", "Raising Agents (E500ii, E503ii)", "Emulsifiers (E471, E472e)", "Dough Conditioner (E223)"],
        "additives": ["E500(ii)", "E503(ii)", "E471", "E472e", "E223"],
        "estimated": False
    },
    {
        "id": "ind_bisc_004",
        "name": "Oreo Vanilla Creme Biscuits",
        "brand": "Cadbury",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 483.0,
            "sugar_g": 38.0,
            "saturated_fat_g": 9.8,
            "sodium_mg": 460.0,
            "fibre_g": 2.0,
            "protein_g": 5.1
        },
        "ingredients": ["Refined Wheat Flour (Maida)", "Sugar", "Fractionated Palm Oil", "Cocoa Solids (2.3%)", "Invert Sugar", "Leavening Agents (E500ii, E503ii)", "Iodised Salt", "Emulsifier (E322)"],
        "additives": ["E500(ii)", "E503(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_005",
        "name": "Britannia Bourbon Chocolate Cream Biscuits",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 487.0,
            "sugar_g": 36.5,
            "saturated_fat_g": 10.2,
            "sodium_mg": 310.0,
            "fibre_g": 2.1,
            "protein_g": 6.2
        },
        "ingredients": ["Refined Wheat Flour", "Sugar", "Edible Vegetable Oil (Palm)", "Cocoa Solids (2.5%)", "Invert Sugar Syrup", "Raising Agents (E500ii, E503ii)", "Caramel Colour (E150c)", "Emulsifier (E322)"],
        "additives": ["E500(ii)", "E503(ii)", "E150c", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_006",
        "name": "Sunfeast Dark Fantasy Choco Fills",
        "brand": "Sunfeast",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 514.0,
            "sugar_g": 37.0,
            "saturated_fat_g": 14.5,
            "sodium_mg": 240.0,
            "fibre_g": 2.5,
            "protein_g": 5.5
        },
        "ingredients": ["Choco Creme (Sugar, Edible Vegetable Oil, Cocoa Solids, Emulsifier E322)", "Refined Wheat Flour (Maida)", "Hydrogenated Vegetable Oil", "Sugar", "Invert Sugar", "Cocoa Solids", "Raising Agents (E500ii, E503ii)"],
        "additives": ["E322", "E500(ii)", "E503(ii)"],
        "estimated": False
    },
    {
        "id": "ind_bisc_007",
        "name": "Parle Monaco Salted Crackers",
        "brand": "Parle",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 491.0,
            "sugar_g": 7.5,
            "saturated_fat_g": 11.2,
            "sodium_mg": 920.0,
            "fibre_g": 1.4,
            "protein_g": 7.8
        },
        "ingredients": ["Refined Wheat Flour (Maida)", "Refined Palm Oil", "Sugar", "Leavening Agents (E503ii, E500ii)", "Invert Sugar Syrup", "Iodised Salt (2.1%)", "Yeast", "Emulsifiers (E471, E472e)", "Dough Conditioner (E223)"],
        "additives": ["E503(ii)", "E500(ii)", "E471", "E472e", "E223"],
        "estimated": False
    },
    {
        "id": "ind_bisc_008",
        "name": "Parle Krackjack Sweet & Salty",
        "brand": "Parle",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 484.0,
            "sugar_g": 14.8,
            "saturated_fat_g": 9.5,
            "sodium_mg": 680.0,
            "fibre_g": 1.6,
            "protein_g": 7.5
        },
        "ingredients": ["Refined Wheat Flour", "Refined Palm Oil", "Sugar", "Invert Sugar Syrup", "Leavening Agents (E503ii, E500ii)", "Salt", "Yeast", "Emulsifier (E322)"],
        "additives": ["E503(ii)", "E500(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_009",
        "name": "Parle Hide & Seek Chocolate Chip",
        "brand": "Parle",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 490.0,
            "sugar_g": 31.8,
            "saturated_fat_g": 10.1,
            "sodium_mg": 310.0,
            "fibre_g": 2.4,
            "protein_g": 5.9
        },
        "ingredients": ["Wheat Flour", "Chocolate Chips (Sugar, Cocoa Mass, Cocoa Butter, Dextrose, Emulsifier E322)", "Sugar", "RBD Palm Oil", "Invert Sugar Syrup", "Cocoa Solids", "Leavening Agents (E503ii, E500ii)", "Salt"],
        "additives": ["E322", "E503(ii)", "E500(ii)"],
        "estimated": False
    },
    {
        "id": "ind_bisc_010",
        "name": "Britannia 50-50 Maska Chaska",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 495.0,
            "sugar_g": 10.5,
            "saturated_fat_g": 10.8,
            "sodium_mg": 740.0,
            "fibre_g": 1.7,
            "protein_g": 8.0
        },
        "ingredients": ["Refined Wheat Flour", "Refined Palm Oil", "Sugar", "Butter", "Invert Sugar Syrup", "Raising Agents (E503ii, E500ii)", "Salt", "Dry Mint Leaves", "Acidity Regulator (E330)"],
        "additives": ["E503(ii)", "E500(ii)", "E330"],
        "estimated": False
    },
    {
        "id": "ind_bisc_011",
        "name": "Sunfeast Mom's Magic Cashew & Almond",
        "brand": "Sunfeast",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 502.0,
            "sugar_g": 25.5,
            "saturated_fat_g": 11.5,
            "sodium_mg": 280.0,
            "fibre_g": 2.1,
            "protein_g": 7.2
        },
        "ingredients": ["Refined Wheat Flour", "Sugar", "Refined Palm Oil", "Cashew Bits (2.5%)", "Almond Flakes (1.5%)", "Butter", "Milk Solids", "Raising Agents (E503ii, E500ii)", "Emulsifier (E322)"],
        "additives": ["E503(ii)", "E500(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_012",
        "name": "Britannia NutriChoice Digestive",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 465.0,
            "sugar_g": 14.5,
            "saturated_fat_g": 8.2,
            "sodium_mg": 480.0,
            "fibre_g": 6.0,
            "protein_g": 8.5
        },
        "ingredients": ["Whole Wheat Flour (Atta 50%)", "Refined Palm Oil", "Sugar", "Wheat Bran", "Invert Sugar", "Raising Agents (E500ii, E503ii)", "Malt Extract", "Salt", "Emulsifiers (E322, E471)"],
        "additives": ["E500(ii)", "E503(ii)", "E322", "E471"],
        "estimated": False
    },
    {
        "id": "ind_bisc_013",
        "name": "Britannia Milk Bikis",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 462.0,
            "sugar_g": 24.0,
            "saturated_fat_g": 7.5,
            "sodium_mg": 310.0,
            "fibre_g": 1.5,
            "protein_g": 7.6
        },
        "ingredients": ["Refined Wheat Flour", "Sugar", "Edible Vegetable Oil (Palm)", "Condensed Milk (1.5%)", "Invert Sugar Syrup", "Raising Agents (E500ii, E503ii)", "Milk Solids", "Emulsifier (E322)"],
        "additives": ["E500(ii)", "E503(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_014",
        "name": "Patanjali Doodh Biscuits",
        "brand": "Patanjali",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 448.0,
            "sugar_g": 23.0,
            "saturated_fat_g": 6.8,
            "sodium_mg": 290.0,
            "fibre_g": 2.0,
            "protein_g": 7.4
        },
        "ingredients": ["Whole Wheat Flour", "Sugar", "Edible Vegetable Oil", "Milk Solids", "Invert Syrup", "Raising Agents (E500ii, E503ii)", "Salt"],
        "additives": ["E500(ii)", "E503(ii)"],
        "estimated": False
    },
    {
        "id": "ind_bisc_015",
        "name": "Patanjali Aarogya Whole Wheat Biscuit",
        "brand": "Patanjali",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 435.0,
            "sugar_g": 18.0,
            "saturated_fat_g": 5.5,
            "sodium_mg": 310.0,
            "fibre_g": 5.2,
            "protein_g": 8.0
        },
        "ingredients": ["Whole Wheat Flour (68%)", "Sugar", "Edible Vegetable Oil", "Wheat Bran", "Raising Agents (E500ii, E503ii)", "Iodised Salt"],
        "additives": ["E500(ii)", "E503(ii)"],
        "estimated": True
    },
    {
        "id": "ind_bisc_016",
        "name": "Unibic Choco Chip Cookies",
        "brand": "Unibic",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 506.0,
            "sugar_g": 31.0,
            "saturated_fat_g": 11.8,
            "sodium_mg": 280.0,
            "fibre_g": 3.0,
            "protein_g": 6.1
        },
        "ingredients": ["Wheat Flour", "Chocolate Chips (21%)", "Sugar", "Edible Vegetable Oil (Palm)", "Desiccated Coconut", "Butter", "Raising Agents (E500ii, E503ii)", "Emulsifier (E322)"],
        "additives": ["E500(ii)", "E503(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_017",
        "name": "Unibic Oatmeal Digestive Cookies",
        "brand": "Unibic",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 472.0,
            "sugar_g": 19.5,
            "saturated_fat_g": 8.4,
            "sodium_mg": 350.0,
            "fibre_g": 7.5,
            "protein_g": 8.2
        },
        "ingredients": ["Wheat Flour", "Rolled Oats (26%)", "Sugar", "Edible Vegetable Oil", "Invert Sugar", "Wheat Bran", "Raising Agents (E500ii, E503ii)", "Emulsifier (E322)"],
        "additives": ["E500(ii)", "E503(ii)", "E322"],
        "estimated": False
    },
    {
        "id": "ind_bisc_018",
        "name": "Britannia Little Hearts",
        "brand": "Britannia",
        "category": "biscuits",
        "per_100g": {
            "energy_kcal": 498.0,
            "sugar_g": 28.5,
            "saturated_fat_g": 10.9,
            "sodium_mg": 210.0,
            "fibre_g": 1.2,
            "protein_g": 6.0
        },
        "ingredients": ["Refined Wheat Flour", "Sugar", "Edible Vegetable Oil (Palm)", "Sugar Crystals", "Raising Agents (E503ii, E500ii)", "Yeast", "Emulsifier (E322)"],
        "additives": ["E503(ii)", "E500(ii)", "E322"],
        "estimated": False
    },

    # ------------------ Chips, Crisps & Namkeen (19-38) ------------------
    {
        "id": "ind_snk_019",
        "name": "Lay's India's Magic Masala Potato Chips",
        "brand": "Lay's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 555.0,
            "sugar_g": 4.1,
            "saturated_fat_g": 14.8,
            "sodium_mg": 790.0,
            "fibre_g": 3.8,
            "protein_g": 7.0
        },
        "ingredients": ["Potato", "Edible Vegetable Oil (Palmolein)", "Seasoning (Spices, Salt, Black Salt, Sugar, Mango Powder, Onion Powder, Garlic Powder)", "Flavour Enhancers (E627, E631)", "Acidity Regulator (E330)"],
        "additives": ["E627", "E631", "E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_020",
        "name": "Lay's Classic Salted Potato Chips",
        "brand": "Lay's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 542.0,
            "sugar_g": 0.5,
            "saturated_fat_g": 15.2,
            "sodium_mg": 560.0,
            "fibre_g": 3.5,
            "protein_g": 6.8
        },
        "ingredients": ["Potato", "Edible Vegetable Oil (Palmolein)", "Iodised Salt (1.5%)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_snk_021",
        "name": "Kurkure Masala Munch",
        "brand": "Kurkure",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 561.0,
            "sugar_g": 2.2,
            "saturated_fat_g": 15.6,
            "sodium_mg": 860.0,
            "fibre_g": 2.4,
            "protein_g": 6.1
        },
        "ingredients": ["Rice Meal (43.5%)", "Edible Vegetable Oil (Palmolein)", "Corn Meal (20.0%)", "Gram Meal (3.0%)", "Spices and Condiments (Onion Powder, Chilli Powder, Amchur, Coriander, Black Pepper)", "Salt", "Flavour Enhancers (E627, E631)", "Acidity Regulator (E330)"],
        "additives": ["E627", "E631", "E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_022",
        "name": "Kurkure Green Chutney Style",
        "brand": "Kurkure",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 558.0,
            "sugar_g": 3.8,
            "saturated_fat_g": 15.2,
            "sodium_mg": 910.0,
            "fibre_g": 2.2,
            "protein_g": 5.9
        },
        "ingredients": ["Rice Meal", "Palmolein Oil", "Corn Meal", "Gram Meal", "Seasoning (Sugar, Salt, Spices, Mint, Coriander, Garlic Powder)", "Acidity Regulator (E330)", "Flavour Enhancers (E627, E631)"],
        "additives": ["E330", "E627", "E631"],
        "estimated": False
    },
    {
        "id": "ind_snk_023",
        "name": "Bingo! Mad Angles Achaari Masti",
        "brand": "Bingo!",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 528.0,
            "sugar_g": 5.0,
            "saturated_fat_g": 13.0,
            "sodium_mg": 840.0,
            "fibre_g": 4.1,
            "protein_g": 6.8
        },
        "ingredients": ["Rice Grits (39.5%)", "Seasoning (Spices, Mango Powder, Fenugreek, Cumin)", "Refined Palmolein", "Corn Grits", "Gram Grits", "Acidity Regulators (E296, E330)", "Flavour Enhancers (E627, E631)", "Anticaking Agent (E551)"],
        "additives": ["E296", "E330", "E627", "E631", "E551"],
        "estimated": False
    },
    {
        "id": "ind_snk_024",
        "name": "Bingo! Tedhe Medhe Masala Tadka",
        "brand": "Bingo!",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 552.0,
            "sugar_g": 2.5,
            "saturated_fat_g": 15.0,
            "sodium_mg": 890.0,
            "fibre_g": 2.6,
            "protein_g": 6.0
        },
        "ingredients": ["Rice Grits", "Edible Vegetable Oil (Palmolein)", "Seasoning (Spices, Black Salt, Tomato Powder, Onion Powder)", "Corn Grits", "Gram Grits", "Flavour Enhancers (E627, E631)", "Acidity Regulator (E330)"],
        "additives": ["E627", "E631", "E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_025",
        "name": "Haldiram's Nagpur Bhujia Sev",
        "brand": "Haldiram's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 588.0,
            "sugar_g": 0.8,
            "saturated_fat_g": 18.5,
            "sodium_mg": 710.0,
            "fibre_g": 4.5,
            "protein_g": 13.2
        },
        "ingredients": ["Tepary Bean Flour (Moth Flour 43%)", "Bengal Gram Flour (12%)", "Edible Vegetable Oil (Cottonseed/Palmolein)", "Iodised Salt", "Red Chilli", "Black Pepper", "Ginger Powder", "Clove", "Cardamom"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_snk_026",
        "name": "Haldiram's Aloo Bhujia",
        "brand": "Haldiram's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 574.0,
            "sugar_g": 1.5,
            "saturated_fat_g": 17.2,
            "sodium_mg": 780.0,
            "fibre_g": 3.8,
            "protein_g": 9.5
        },
        "ingredients": ["Potatoes (22%)", "Edible Vegetable Oil", "Bengal Gram Flour", "Tepary Beans Flour", "Rice Flour", "Starch", "Spices and Condiments (Mint, Amchur, Red Chilli, Cumin)", "Iodised Salt", "Acidity Regulator (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_027",
        "name": "Haldiram's Khatta Meetha Mixture",
        "brand": "Haldiram's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 535.0,
            "sugar_g": 14.0,
            "saturated_fat_g": 12.5,
            "sodium_mg": 620.0,
            "fibre_g": 4.2,
            "protein_g": 8.0
        },
        "ingredients": ["Gram Pulse Flour", "Edible Vegetable Oil", "Puffed Rice", "Noodles", "Sugar (12%)", "Peanuts", "Lentils", "Green Peas", "Salt", "Spices", "Turmeric", "Citric Acid (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_028",
        "name": "Balaji Wafers Masala",
        "brand": "Balaji",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 546.0,
            "sugar_g": 3.5,
            "saturated_fat_g": 14.1,
            "sodium_mg": 810.0,
            "fibre_g": 3.2,
            "protein_g": 6.5
        },
        "ingredients": ["Potato (85%)", "Edible Vegetable Oil (Palmolein)", "Spices & Condiments (Chilli, Mango Powder, Coriander, Black Pepper)", "Salt", "Black Salt", "Acidity Regulator (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_029",
        "name": "Balaji Crunchex Peri Peri",
        "brand": "Balaji",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 538.0,
            "sugar_g": 4.2,
            "saturated_fat_g": 13.5,
            "sodium_mg": 850.0,
            "fibre_g": 3.0,
            "protein_g": 6.2
        },
        "ingredients": ["Potato", "Palmolein Oil", "Peri Peri Seasoning (Garlic Powder, Onion Powder, Red Chilli, Sugar, Salt)", "Acidity Regulator (E330)", "Flavour Enhancer (E635)"],
        "additives": ["E330", "E635"],
        "estimated": True
    },
    {
        "id": "ind_snk_030",
        "name": "Too Yumm! Karare Munchy Masala",
        "brand": "Too Yumm!",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 468.0,
            "sugar_g": 3.8,
            "saturated_fat_g": 6.5,
            "sodium_mg": 820.0,
            "fibre_g": 4.8,
            "protein_g": 6.5
        },
        "ingredients": ["Rice Flour", "Edible Vegetable Oil (Sunflower/Palmolein)", "Corn Flour", "Gram Flour", "Spices (Chilli, Onion, Garlic)", "Iodised Salt", "Acidity Regulator (E330)", "Anticaking Agent (E551)"],
        "additives": ["E330", "E551"],
        "estimated": False
    },
    {
        "id": "ind_snk_031",
        "name": "Too Yumm! Veggie Stix Sour Cream & Onion",
        "brand": "Too Yumm!",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 455.0,
            "sugar_g": 4.5,
            "saturated_fat_g": 5.8,
            "sodium_mg": 710.0,
            "fibre_g": 5.1,
            "protein_g": 6.0
        },
        "ingredients": ["Rice Flour", "Corn Flour", "Edible Oil", "Vegetable Powders (Spinach, Tomato)", "Seasoning (Milk Solids, Onion Powder, Sugar, Salt)", "Acidity Regulator (E270, E330)"],
        "additives": ["E270", "E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_032",
        "name": "Doritos Cheese Supreme Nacho Chips",
        "brand": "Doritos",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 512.0,
            "sugar_g": 2.8,
            "saturated_fat_g": 11.5,
            "sodium_mg": 760.0,
            "fibre_g": 4.5,
            "protein_g": 7.2
        },
        "ingredients": ["Corn (68%)", "Edible Vegetable Oil (Palmolein)", "Cheese Seasoning (Milk Solids, Cheese Powder 1.4%, Salt, Onion, Garlic)", "Colour (E160c)", "Flavour Enhancers (E627, E631)"],
        "additives": ["E160c", "E627", "E631"],
        "estimated": False
    },
    {
        "id": "ind_snk_033",
        "name": "Cornitos Nacho Chips Peri Peri",
        "brand": "Cornitos",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 505.0,
            "sugar_g": 3.0,
            "saturated_fat_g": 9.2,
            "sodium_mg": 680.0,
            "fibre_g": 5.2,
            "protein_g": 7.5
        },
        "ingredients": ["Corn (70%)", "Corn Oil", "Spices and Condiments (Chilli, Garlic, Onion)", "Salt", "Sugar", "Acidity Regulator (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_034",
        "name": "Pringles Sour Cream & Onion (India)",
        "brand": "Pringles",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 530.0,
            "sugar_g": 3.0,
            "saturated_fat_g": 13.8,
            "sodium_mg": 520.0,
            "fibre_g": 2.8,
            "protein_g": 4.5
        },
        "ingredients": ["Dried Potatoes (45%)", "Vegetable Oil (Palm)", "Wheat Starch", "Rice Flour", "Sour Cream Seasoning (Onion Powder, Whey, Dextrose, Salt, Sour Cream Powder)", "Emulsifier (E471)", "Acidity Regulators (E270, E330)"],
        "additives": ["E471", "E270", "E330"],
        "estimated": False
    },
    {
        "id": "ind_snk_035",
        "name": "Haldiram's Moong Dal",
        "brand": "Haldiram's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 490.0,
            "sugar_g": 0.5,
            "saturated_fat_g": 8.0,
            "sodium_mg": 480.0,
            "fibre_g": 6.8,
            "protein_g": 22.0
        },
        "ingredients": ["Moong Dal (Yellow Lentil 80%)", "Edible Vegetable Oil (Cottonseed/Palmolein)", "Iodised Salt"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_snk_036",
        "name": "Haldiram's Salted Peanuts",
        "brand": "Haldiram's",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 612.0,
            "sugar_g": 3.2,
            "saturated_fat_g": 9.5,
            "sodium_mg": 380.0,
            "fibre_g": 8.5,
            "protein_g": 24.5
        },
        "ingredients": ["Peanuts (95%)", "Edible Vegetable Oil", "Iodised Salt"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_snk_037",
        "name": "Bikaji Bikaneri Bhujia",
        "brand": "Bikaji",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 579.0,
            "sugar_g": 0.6,
            "saturated_fat_g": 17.8,
            "sodium_mg": 740.0,
            "fibre_g": 4.2,
            "protein_g": 12.8
        },
        "ingredients": ["Moth Dal Flour (42%)", "Besan (Bengal Gram Flour 10%)", "Edible Vegetable Oil", "Iodised Salt", "Red Chilli", "Black Pepper", "Cardamom", "Clove"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_snk_038",
        "name": "Act II Golden Sizzle Butter Popcorn",
        "brand": "Act II",
        "category": "chips_snacks",
        "per_100g": {
            "energy_kcal": 510.0,
            "sugar_g": 0.4,
            "saturated_fat_g": 14.5,
            "sodium_mg": 890.0,
            "fibre_g": 9.2,
            "protein_g": 8.5
        },
        "ingredients": ["Popping Corn", "Edible Vegetable Fat (Hydrogenated Palm Oil)", "Iodised Salt", "Beta Carotene (E160a)", "Butter Flavour"],
        "additives": ["E160a"],
        "estimated": False
    },

    # ------------------ Instant Noodles & Ready Meals (39-53) ------------------
    {
        "id": "ind_ndl_039",
        "name": "Maggi 2-Minute Masala Instant Noodles",
        "brand": "Nestlé",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 427.0,
            "sugar_g": 2.2,
            "saturated_fat_g": 6.8,
            "sodium_mg": 1020.0,
            "fibre_g": 3.6,
            "protein_g": 8.0
        },
        "ingredients": ["Noodles (Refined Wheat Flour, Palm Oil, Salt, Wheat Gluten, Mineral E170i, Thickeners E508/E412, Acidity Regulators E501i/E500i)", "Tastemaker (Hydrolysed Groundnut Protein, Mixed Spices 23.6%, Onion Powder, Sugar, Salt, Palm Oil, Flavour Enhancer E635, Acidity Regulator E330)"],
        "additives": ["E170(i)", "E508", "E412", "E501(i)", "E500(i)", "E635", "E330"],
        "estimated": False
    },
    {
        "id": "ind_ndl_040",
        "name": "Maggi Special Masala Noodles",
        "brand": "Nestlé",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 435.0,
            "sugar_g": 2.5,
            "saturated_fat_g": 7.1,
            "sodium_mg": 1100.0,
            "fibre_g": 3.8,
            "protein_g": 8.2
        },
        "ingredients": ["Wheat Flour (Maida)", "Palm Oil", "Salt", "Spices (20 Spices & Herbs)", "Mineral (E170i)", "Thickeners (E508, E412)", "Flavour Enhancer (E635)", "Acidity Regulator (E330)"],
        "additives": ["E170(i)", "E508", "E412", "E635", "E330"],
        "estimated": False
    },
    {
        "id": "ind_ndl_041",
        "name": "Maggi Nutri-Licious Atta Masala Noodles",
        "brand": "Nestlé",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 415.0,
            "sugar_g": 2.0,
            "saturated_fat_g": 5.8,
            "sodium_mg": 890.0,
            "fibre_g": 6.5,
            "protein_g": 9.4
        },
        "ingredients": ["Atta (Whole Wheat Flour 85%)", "Palm Oil", "Wheat Gluten", "Salt", "Spices & Condiments", "Flavour Enhancer (E635)", "Colour (E150d)"],
        "additives": ["E635", "E150d"],
        "estimated": False
    },
    {
        "id": "ind_ndl_042",
        "name": "Sunfeast YiPPee! Magic Masala Noodles",
        "brand": "Sunfeast",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 468.0,
            "sugar_g": 3.1,
            "saturated_fat_g": 9.2,
            "sodium_mg": 1150.0,
            "fibre_g": 3.2,
            "protein_g": 8.5
        },
        "ingredients": ["Refined Wheat Flour (Maida)", "Refined Palm Oil", "Iodised Salt", "Wheat Gluten", "Mineral (E170i)", "Thickeners (E412)", "Acidity Regulators (E500ii, E450i)", "Seasoning (Spices, Dehydrated Vegetables, Hydrolysed Vegetable Protein, Flavour Enhancers E627, E631)"],
        "additives": ["E170(i)", "E412", "E500(ii)", "E450(i)", "E627", "E631"],
        "estimated": False
    },
    {
        "id": "ind_ndl_043",
        "name": "Top Ramen Curry Veg Noodles",
        "brand": "Nissin",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 450.0,
            "sugar_g": 2.8,
            "saturated_fat_g": 8.5,
            "sodium_mg": 1220.0,
            "fibre_g": 3.0,
            "protein_g": 8.8
        },
        "ingredients": ["Wheat Flour", "Edible Vegetable Oil (Palm)", "Salt", "Acidity Regulators (E500, E451)", "Thickener (E412)", "Curry Seasoning (Curry Powder, Salt, Sugar, Hydrolysed Protein, Flavour Enhancers E627, E631, MSG E621)"],
        "additives": ["E500", "E451", "E412", "E627", "E631", "E621"],
        "estimated": False
    },
    {
        "id": "ind_ndl_044",
        "name": "Ching's Secret Schezwan Instant Noodles",
        "brand": "Ching's Secret",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 460.0,
            "sugar_g": 3.5,
            "saturated_fat_g": 9.0,
            "sodium_mg": 1340.0,
            "fibre_g": 2.8,
            "protein_g": 8.0
        },
        "ingredients": ["Wheat Flour", "Palm Oil", "Salt", "Schezwan Seasoning (Garlic, Chilli, Sichuan Pepper, Soy Sauce Powder, Sugar)", "Flavour Enhancers (E621, E635)", "Acidity Regulator (E330)", "Colour (E150d, E160c)"],
        "additives": ["E621", "E635", "E330", "E150d", "E160c"],
        "estimated": False
    },
    {
        "id": "ind_ndl_045",
        "name": "Wai Wai Ready to Eat Spiced Noodles",
        "brand": "Wai Wai",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 475.0,
            "sugar_g": 1.8,
            "saturated_fat_g": 10.1,
            "sodium_mg": 1280.0,
            "fibre_g": 3.1,
            "protein_g": 9.2
        },
        "ingredients": ["Refined Wheat Flour", "Edible Vegetable Oil (Palm)", "Wheat Gluten", "Iodised Salt", "Mineral (E170i)", "Seasoning (Chilli, Garlic, Onion, Black Pepper, Flavour Enhancer E621, E627, E631)", "Onion Flavoured Oil"],
        "additives": ["E170(i)", "E621", "E627", "E631"],
        "estimated": False
    },
    {
        "id": "ind_ndl_046",
        "name": "Knorr Mast Masala Soupy Noodles",
        "brand": "Knorr",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 420.0,
            "sugar_g": 4.1,
            "saturated_fat_g": 6.9,
            "sodium_mg": 1180.0,
            "fibre_g": 3.4,
            "protein_g": 7.8
        },
        "ingredients": ["Noodles (Wheat Flour, Edible Vegetable Oil, Salt)", "Soup Base (Spices, Sugar, Salt, Hydrolysed Protein, Flavour Enhancer E627, E631, Acidity Regulator E330)"],
        "additives": ["E627", "E631", "E330"],
        "estimated": True
    },
    {
        "id": "ind_ndl_047",
        "name": "MTR Khatta Meetha Poha (Ready to Eat)",
        "brand": "MTR",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 410.0,
            "sugar_g": 8.5,
            "saturated_fat_g": 4.2,
            "sodium_mg": 680.0,
            "fibre_g": 4.5,
            "protein_g": 7.2
        },
        "ingredients": ["Rice Flakes (Poha 65%)", "Edible Vegetable Fat", "Peanuts", "Sugar", "Raisins", "Salt", "Green Chilli", "Curry Leaves", "Turmeric", "Citric Acid (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_ndl_048",
        "name": "MTR Minute Upma",
        "brand": "MTR",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 405.0,
            "sugar_g": 2.2,
            "saturated_fat_g": 4.8,
            "sodium_mg": 790.0,
            "fibre_g": 3.8,
            "protein_g": 9.5
        },
        "ingredients": ["Semolina (Suji 75%)", "Edible Vegetable Fat (Palmolein)", "Bengal Gram Dal", "Cashewnut", "Salt", "Curry Leaves", "Ginger", "Mustard", "Citric Acid (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_ndl_049",
        "name": "Tata Sampann Yumside Butter Chicken Rice Bowl",
        "brand": "Tata Sampann",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 185.0,
            "sugar_g": 2.5,
            "saturated_fat_g": 3.2,
            "sodium_mg": 460.0,
            "fibre_g": 1.8,
            "protein_g": 6.8
        },
        "ingredients": ["Cooked Basmati Rice (55%)", "Chicken Meat (20%)", "Tomato Puree", "Butter (4%)", "Cream", "Cashew Paste", "Spices", "Ginger-Garlic", "Salt"],
        "additives": [],
        "estimated": True
    },
    {
        "id": "ind_ndl_050",
        "name": "Haldiram's Minute Khana Dal Makhani",
        "brand": "Haldiram's",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 142.0,
            "sugar_g": 1.2,
            "saturated_fat_g": 4.1,
            "sodium_mg": 410.0,
            "fibre_g": 3.8,
            "protein_g": 4.8
        },
        "ingredients": ["Water", "Black Urad Beans (18%)", "Butter (6%)", "Fresh Cream (5%)", "Tomato Paste", "Red Kidney Beans", "Ginger", "Garlic", "Refined Sunflower Oil", "Iodised Salt", "Spices"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_ndl_051",
        "name": "Haldiram's Minute Khana Paneer Makhani",
        "brand": "Haldiram's",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 178.0,
            "sugar_g": 3.5,
            "saturated_fat_g": 6.2,
            "sodium_mg": 440.0,
            "fibre_g": 1.5,
            "protein_g": 6.2
        },
        "ingredients": ["Water", "Paneer (Indian Cottage Cheese 25%)", "Tomato Puree", "Cream", "Butter", "Melon Seeds", "Cashew", "Spices", "Salt"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_ndl_052",
        "name": "Bambino Vermicelli Payasam Mix",
        "brand": "Bambino",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 382.0,
            "sugar_g": 52.0,
            "saturated_fat_g": 2.1,
            "sodium_mg": 65.0,
            "fibre_g": 1.8,
            "protein_g": 6.0
        },
        "ingredients": ["Sugar (52%)", "Roasted Vermicelli (Hard Wheat Semolina 38%)", "Milk Solids", "Raisins", "Cashew Bits", "Cardamom"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_ndl_053",
        "name": "Ching's Secret Hot & Sour Veg Soup",
        "brand": "Ching's Secret",
        "category": "instant_noodles",
        "per_100g": {
            "energy_kcal": 315.0,
            "sugar_g": 28.0,
            "saturated_fat_g": 1.1,
            "sodium_mg": 3850.0,
            "fibre_g": 3.2,
            "protein_g": 5.2
        },
        "ingredients": ["Corn Starch", "Sugar", "Dehydrated Vegetables (Cabbage, Carrot)", "Salt", "Soy Sauce Powder", "Flavour Enhancers (E621, E635)", "Acidity Regulator (E296)", "Colour (E150d)"],
        "additives": ["E621", "E635", "E296", "E150d"],
        "estimated": False
    },

    # ------------------ Beverages & Juices (54-73) ------------------
    {
        "id": "ind_bev_054",
        "name": "Thums Up Carbonated Beverage",
        "brand": "Coca-Cola",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 40.0,
            "sugar_g": 10.0,
            "saturated_fat_g": 0.0,
            "sodium_mg": 12.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Carbonated Water", "Sugar", "Acidity Regulator (E338)", "Colour (E150d)", "Natural Flavours", "Caffeine"],
        "additives": ["E338", "E150d"],
        "estimated": False
    },
    {
        "id": "ind_bev_055",
        "name": "Frooti Mango Drink",
        "brand": "Parle Agro",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 65.0,
            "sugar_g": 15.2,
            "saturated_fat_g": 0.0,
            "sodium_mg": 28.0,
            "fibre_g": 0.3,
            "protein_g": 0.1
        },
        "ingredients": ["Water", "Mango Pulp (19.5%)", "Sugar", "Acidity Regulator (E330)", "Antioxidant (E300)", "Natural Colour (E160a)"],
        "additives": ["E330", "E300", "E160a"],
        "estimated": False
    },
    {
        "id": "ind_bev_056",
        "name": "Maaza Mango Drink",
        "brand": "Coca-Cola",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 60.0,
            "sugar_g": 13.8,
            "saturated_fat_g": 0.0,
            "sodium_mg": 22.0,
            "fibre_g": 0.4,
            "protein_g": 0.1
        },
        "ingredients": ["Water", "Mango Pulp (19.5%)", "Sugar", "Acidity Regulator (E330)", "Antioxidant (E300)", "Permitted Class II Preservative (E211)"],
        "additives": ["E330", "E300", "E211"],
        "estimated": False
    },
    {
        "id": "ind_bev_057",
        "name": "Real Activ 100% Orange Juice",
        "brand": "Dabur",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 46.0,
            "sugar_g": 10.5,
            "saturated_fat_g": 0.0,
            "sodium_mg": 18.0,
            "fibre_g": 0.5,
            "protein_g": 0.7
        },
        "ingredients": ["Reconstituted Orange Juice from Orange Juice Concentrate (99.8%)", "Vitamin C (E300)"],
        "additives": ["E300"],
        "estimated": False
    },
    {
        "id": "ind_bev_058",
        "name": "Real Mixed Fruit Juice",
        "brand": "Dabur",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 56.0,
            "sugar_g": 13.0,
            "saturated_fat_g": 0.0,
            "sodium_mg": 25.0,
            "fibre_g": 0.3,
            "protein_g": 0.4
        },
        "ingredients": ["Water", "Mixed Fruit Concentrate (Apple, Orange, Guava, Banana, Mango, Peach 17.5%)", "Sugar", "Acidity Regulator (E330)", "Antioxidant (E300)"],
        "additives": ["E330", "E300"],
        "estimated": False
    },
    {
        "id": "ind_bev_059",
        "name": "Paper Boat Aamras",
        "brand": "Paper Boat",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 72.0,
            "sugar_g": 16.5,
            "saturated_fat_g": 0.0,
            "sodium_mg": 15.0,
            "fibre_g": 0.8,
            "protein_g": 0.4
        },
        "ingredients": ["Mango Puree (45%)", "Water", "Sugar", "Acidity Regulator (E330)", "Antioxidant (E300)"],
        "additives": ["E330", "E300"],
        "estimated": False
    },
    {
        "id": "ind_bev_060",
        "name": "Paper Boat Jaljeera",
        "brand": "Paper Boat",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 36.0,
            "sugar_g": 8.5,
            "saturated_fat_g": 0.0,
            "sodium_mg": 480.0,
            "fibre_g": 0.2,
            "protein_g": 0.2
        },
        "ingredients": ["Water", "Sugar", "Lemon Juice Concentrate", "Spices (Cumin, Black Salt, Mint, Ginger)", "Acidity Regulator (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_bev_061",
        "name": "Amul Kool Elaichi Flavoured Milk",
        "brand": "Amul",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 78.0,
            "sugar_g": 9.5,
            "saturated_fat_g": 1.8,
            "sodium_mg": 52.0,
            "fibre_g": 0.0,
            "protein_g": 3.1
        },
        "ingredients": ["Toned Milk", "Sugar", "Cardamom (Elaichi) Extract", "Stabilizer (E407)", "Colour (E102, E133)"],
        "additives": ["E407", "E102", "E133"],
        "estimated": False
    },
    {
        "id": "ind_bev_062",
        "name": "Amul Lassi (Tetra Pak)",
        "brand": "Amul",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 74.0,
            "sugar_g": 11.0,
            "saturated_fat_g": 1.2,
            "sodium_mg": 45.0,
            "fibre_g": 0.0,
            "protein_g": 2.2
        },
        "ingredients": ["Pasteurized Toned Milk", "Sugar", "Active Lactic Culture"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_bev_063",
        "name": "Sting Energy Drink (India)",
        "brand": "PepsiCo",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 58.0,
            "sugar_g": 14.2,
            "saturated_fat_g": 0.0,
            "sodium_mg": 42.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Carbonated Water", "Sugar", "Acidity Regulators (E330, E331iii)", "Sequesterants (E452i)", "Taurine", "Caffeine (72mg/serving)", "Preservatives (E211, E202)", "Colour (E129)"],
        "additives": ["E330", "E331(iii)", "E452(i)", "E211", "E202", "E129"],
        "estimated": False
    },
    {
        "id": "ind_bev_064",
        "name": "Red Bull Energy Drink",
        "brand": "Red Bull",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 45.0,
            "sugar_g": 11.0,
            "saturated_fat_g": 0.0,
            "sodium_mg": 40.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Carbonated Water", "Sucrose", "Glucose", "Acid (E330)", "Taurine", "Acidity Regulator (E331)", "Caffeine (32mg/100ml)", "Vitamins (B3, B5, B6, B12)", "Caramel Colour (E150a)"],
        "additives": ["E330", "E331", "E150a"],
        "estimated": False
    },
    {
        "id": "ind_bev_065",
        "name": "Sprite (India)",
        "brand": "Coca-Cola",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 48.0,
            "sugar_g": 11.8,
            "saturated_fat_g": 0.0,
            "sodium_mg": 14.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Carbonated Water", "Sugar", "Acidity Regulators (E330, E331)", "Preservative (E211)", "Natural Lemon-Lime Flavours"],
        "additives": ["E330", "E331", "E211"],
        "estimated": False
    },
    {
        "id": "ind_bev_066",
        "name": "Diet Coke (India)",
        "brand": "Coca-Cola",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 0.3,
            "sugar_g": 0.0,
            "saturated_fat_g": 0.0,
            "sodium_mg": 15.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Carbonated Water", "Colour (E150d)", "Acid (E338)", "Sweeteners (E951 Aspartame, E950 Acesulfame K)", "Preservative (E211)", "Caffeine"],
        "additives": ["E150d", "E338", "E951", "E950", "E211"],
        "estimated": False
    },
    {
        "id": "ind_bev_067",
        "name": "Cadbury Bournvita Health Drink",
        "brand": "Cadbury",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 388.0,
            "sugar_g": 49.8,
            "saturated_fat_g": 1.2,
            "sodium_mg": 180.0,
            "fibre_g": 3.8,
            "protein_g": 7.0
        },
        "ingredients": ["Cereal Extract (51%)", "Sugar (32%)", "Cocoa Solids", "Milk Solids", "Caramel Colour (E150c)", "Liquid Glucose", "Emulsifiers (E322, E471)", "Raising Agent (E500ii)", "Vitamins and Minerals"],
        "additives": ["E150c", "E322", "E471", "E500(ii)"],
        "estimated": False
    },
    {
        "id": "ind_bev_068",
        "name": "Horlicks Classic Malt",
        "brand": "Hindustan Unilever",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 377.0,
            "sugar_g": 24.5,
            "saturated_fat_g": 1.1,
            "sodium_mg": 410.0,
            "fibre_g": 5.0,
            "protein_g": 11.0
        },
        "ingredients": ["Malted Barley (39%)", "Wheat Flour (27%)", "Milk Solids (14%)", "Sugar", "Minerals", "Emulsifier (E471)", "Acidity Regulator (E501ii, E500ii)", "Vitamins"],
        "additives": ["E471", "E501(ii)", "E500(ii)"],
        "estimated": False
    },
    {
        "id": "ind_bev_069",
        "name": "Complan Royal Chocolate",
        "brand": "Zydus Wellness",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 419.0,
            "sugar_g": 38.0,
            "saturated_fat_g": 5.2,
            "sodium_mg": 280.0,
            "fibre_g": 4.1,
            "protein_g": 18.0
        },
        "ingredients": ["Milk Solids (51.9%)", "Sugar", "Peanut Oil", "Cocoa Solids", "Caramel (E150c)", "Minerals", "Vitamins", "Emulsifier (E471)"],
        "additives": ["E150c", "E471"],
        "estimated": False
    },
    {
        "id": "ind_bev_070",
        "name": "Tata Tea Gold",
        "brand": "Tata Tea",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 100.0,
            "sugar_g": 0.0,
            "saturated_fat_g": 0.0,
            "sodium_mg": 10.0,
            "fibre_g": 0.0,
            "protein_g": 18.0
        },
        "ingredients": ["Black CTC Tea with Gently Rolled Long Leaves (15%)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_bev_071",
        "name": "Nescafe Classic Instant Coffee",
        "brand": "Nestlé",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 120.0,
            "sugar_g": 0.0,
            "saturated_fat_g": 0.1,
            "sodium_mg": 40.0,
            "fibre_g": 28.0,
            "protein_g": 12.0
        },
        "ingredients": ["100% Pure Soluble Coffee Beans (Robusta and Arabica)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_bev_072",
        "name": "Bru Instant Coffee Chicory Mix",
        "brand": "Hindustan Unilever",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 135.0,
            "sugar_g": 0.0,
            "saturated_fat_g": 0.1,
            "sodium_mg": 45.0,
            "fibre_g": 24.0,
            "protein_g": 11.5
        },
        "ingredients": ["Coffee (70%)", "Chicory (30%)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_bev_073",
        "name": "Paper Boat Tender Coconut Water",
        "brand": "Paper Boat",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 21.0,
            "sugar_g": 4.8,
            "saturated_fat_g": 0.0,
            "sodium_mg": 25.0,
            "fibre_g": 0.0,
            "protein_g": 0.2
        },
        "ingredients": ["Natural Tender Coconut Water (99.8%)", "Bio-Preservative Nisin (E234)"],
        "additives": ["E234"],
        "estimated": False
    },

    # ------------------ Dairy Products (74-88) ------------------
    {
        "id": "ind_dry_074",
        "name": "Amul Taaza Toned Milk",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 58.0,
            "sugar_g": 4.7,
            "saturated_fat_g": 1.9,
            "sodium_mg": 50.0,
            "fibre_g": 0.0,
            "protein_g": 3.1
        },
        "ingredients": ["Pasteurized Toned Milk (3.0% Fat, 8.5% SNF)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_075",
        "name": "Amul Gold Full Cream Milk",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 87.0,
            "sugar_g": 4.8,
            "saturated_fat_g": 3.8,
            "sodium_mg": 52.0,
            "fibre_g": 0.0,
            "protein_g": 3.4
        },
        "ingredients": ["Pasteurized Full Cream Milk (6.0% Fat, 9.0% SNF)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_076",
        "name": "Mother Dairy Full Cream Milk",
        "brand": "Mother Dairy",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 88.0,
            "sugar_g": 4.9,
            "saturated_fat_g": 3.9,
            "sodium_mg": 50.0,
            "fibre_g": 0.0,
            "protein_g": 3.3
        },
        "ingredients": ["Standardized Milk (6.0% Fat, 9.0% SNF)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_077",
        "name": "Amul Pasteurised Butter",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 722.0,
            "sugar_g": 0.0,
            "saturated_fat_g": 52.0,
            "sodium_mg": 830.0,
            "fibre_g": 0.0,
            "protein_g": 0.6
        },
        "ingredients": ["Butter (Milk Fat 80%)", "Iodised Salt (2.5%)", "Permitted Natural Colour (E160a Beta Carotene)"],
        "additives": ["E160a"],
        "estimated": False
    },
    {
        "id": "ind_dry_078",
        "name": "Britannia Processed Cheese Slices",
        "brand": "Britannia",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 310.0,
            "sugar_g": 2.5,
            "saturated_fat_g": 16.5,
            "sodium_mg": 1280.0,
            "fibre_g": 0.0,
            "protein_g": 18.0
        },
        "ingredients": ["Cheddar Cheese (Milk, Microbial Rennet, Salt)", "Water", "Milk Solids", "Emulsifying Salts (E331, E339, E452)", "Preservative (E200)"],
        "additives": ["E331", "E339", "E452", "E200"],
        "estimated": False
    },
    {
        "id": "ind_dry_079",
        "name": "Amul Processed Cheese Block",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 320.0,
            "sugar_g": 2.2,
            "saturated_fat_g": 17.0,
            "sodium_mg": 1220.0,
            "fibre_g": 0.0,
            "protein_g": 20.0
        },
        "ingredients": ["Cheese", "Sodium Citrate (E331)", "Disodium Phosphate (E339)", "Common Salt", "Sorbic Acid (E200)"],
        "additives": ["E331", "E339", "E200"],
        "estimated": False
    },
    {
        "id": "ind_dry_080",
        "name": "Epigamia Natural Greek Yogurt",
        "brand": "Epigamia",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 73.0,
            "sugar_g": 4.5,
            "saturated_fat_g": 1.9,
            "sodium_mg": 45.0,
            "fibre_g": 0.0,
            "protein_g": 6.8
        },
        "ingredients": ["Pasteurized Double Toned Milk", "Active Live Cultures (S. thermophilus, L. bulgaricus)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_081",
        "name": "Nestle A+ Dahi",
        "brand": "Nestlé",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 61.0,
            "sugar_g": 4.6,
            "saturated_fat_g": 2.0,
            "sodium_mg": 48.0,
            "fibre_g": 0.0,
            "protein_g": 3.7
        },
        "ingredients": ["Toned Milk", "Milk Solids", "Active Cultures"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_082",
        "name": "Amul Fresh Paneer",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 289.0,
            "sugar_g": 2.5,
            "saturated_fat_g": 14.5,
            "sodium_mg": 28.0,
            "fibre_g": 0.0,
            "protein_g": 18.5
        },
        "ingredients": ["Pasteurized Milk", "Citric Acid (E330)"],
        "additives": ["E330"],
        "estimated": False
    },
    {
        "id": "ind_dry_083",
        "name": "Mother Dairy Classic Dahi",
        "brand": "Mother Dairy",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 62.0,
            "sugar_g": 4.8,
            "saturated_fat_g": 2.1,
            "sodium_mg": 46.0,
            "fibre_g": 0.0,
            "protein_g": 3.6
        },
        "ingredients": ["Pasteurized Standardized Milk", "Active Starter Culture"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_084",
        "name": "Amul Mithai Mate Sweetened Condensed Milk",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 321.0,
            "sugar_g": 55.5,
            "saturated_fat_g": 5.4,
            "sodium_mg": 110.0,
            "fibre_g": 0.0,
            "protein_g": 8.0
        },
        "ingredients": ["Concentrated Whole Milk", "Cane Sugar"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_085",
        "name": "Gowardhan Pure Cow Ghee",
        "brand": "Gowardhan",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 898.0,
            "sugar_g": 0.0,
            "saturated_fat_g": 62.0,
            "sodium_mg": 0.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Clarified Cow Milk Fat (99.7%)"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_086",
        "name": "Amul Cow Ghee",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 900.0,
            "sugar_g": 0.0,
            "saturated_fat_g": 63.0,
            "sodium_mg": 0.0,
            "fibre_g": 0.0,
            "protein_g": 0.0
        },
        "ingredients": ["Milk Fat from Cow Milk"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_087",
        "name": "Milky Mist Plain Curd",
        "brand": "Milky Mist",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 65.0,
            "sugar_g": 4.5,
            "saturated_fat_g": 2.2,
            "sodium_mg": 45.0,
            "fibre_g": 0.0,
            "protein_g": 3.8
        },
        "ingredients": ["Pasteurized Toned Milk", "Active Lactic Cultures"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_dry_088",
        "name": "Amul Malai Paneer Block",
        "brand": "Amul",
        "category": "dairy",
        "per_100g": {
            "energy_kcal": 312.0,
            "sugar_g": 2.0,
            "saturated_fat_g": 16.8,
            "sodium_mg": 30.0,
            "fibre_g": 0.0,
            "protein_g": 19.2
        },
        "ingredients": ["Full Cream Milk", "Acid Regulator (E330)"],
        "additives": ["E330"],
        "estimated": False
    },

    # ------------------ Breakfast, Cereals & Chocolates (89-100) ------------------
    {
        "id": "ind_brk_089",
        "name": "Kellogg's Corn Flakes Original",
        "brand": "Kellogg's",
        "category": "breakfast_cereals",
        "per_100g": {
            "energy_kcal": 381.0,
            "sugar_g": 8.0,
            "saturated_fat_g": 0.2,
            "sodium_mg": 710.0,
            "fibre_g": 2.7,
            "protein_g": 7.5
        },
        "ingredients": ["Milled Corn (89%)", "Sugar", "Barley Malt Extract", "Iodised Salt", "Vitamins and Iron"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_brk_090",
        "name": "Kellogg's Chocos Fills",
        "brand": "Kellogg's",
        "category": "breakfast_cereals",
        "per_100g": {
            "energy_kcal": 465.0,
            "sugar_g": 32.5,
            "saturated_fat_g": 6.8,
            "sodium_mg": 280.0,
            "fibre_g": 4.2,
            "protein_g": 6.8
        },
        "ingredients": ["Multigrain Flour (Wheat, Rice, Oats 45%)", "Choco Centre Fill (Sugar, Palm Oil, Cocoa Solids, Emulsifier E322)", "Sugar", "Cocoa Solids", "Vitamins & Minerals"],
        "additives": ["E322"],
        "estimated": False
    },
    {
        "id": "ind_brk_091",
        "name": "Quaker Rolled Oats 100% Whole Grain",
        "brand": "Quaker",
        "category": "breakfast_cereals",
        "per_100g": {
            "energy_kcal": 389.0,
            "sugar_g": 1.2,
            "saturated_fat_g": 1.8,
            "sodium_mg": 4.0,
            "fibre_g": 10.5,
            "protein_g": 13.5
        },
        "ingredients": ["100% Rolled Whole Grain Oats"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_brk_092",
        "name": "Saffola Masala Oats Classic Masala",
        "brand": "Saffola",
        "category": "breakfast_cereals",
        "per_100g": {
            "energy_kcal": 395.0,
            "sugar_g": 4.5,
            "saturated_fat_g": 2.5,
            "sodium_mg": 920.0,
            "fibre_g": 8.0,
            "protein_g": 9.5
        },
        "ingredients": ["Rolled Oats (74%)", "Spices and Condiments (Onion, Turmeric, Chilli, Coriander)", "Carrots", "Green Peas", "Salt", "Hydrolysed Vegetable Protein", "Flavour Enhancers (E627, E631)"],
        "additives": ["E627", "E631"],
        "estimated": False
    },
    {
        "id": "ind_brk_093",
        "name": "Harvest Gold White Bread",
        "brand": "Harvest Gold",
        "category": "breakfast_cereals",
        "per_100g": {
            "energy_kcal": 258.0,
            "sugar_g": 4.8,
            "saturated_fat_g": 0.8,
            "sodium_mg": 480.0,
            "fibre_g": 2.0,
            "protein_g": 7.8
        },
        "ingredients": ["Refined Wheat Flour (Maida 65%)", "Water", "Sugar", "Yeast", "Iodised Salt", "Soya Flour", "Preservative (E282)", "Emulsifier (E481i)", "Acidity Regulator (E260)"],
        "additives": ["E282", "E481(i)", "E260"],
        "estimated": False
    },
    {
        "id": "ind_brk_094",
        "name": "Britannia 100% Whole Wheat Bread",
        "brand": "Britannia",
        "category": "breakfast_cereals",
        "per_100g": {
            "energy_kcal": 242.0,
            "sugar_g": 3.5,
            "saturated_fat_g": 0.6,
            "sodium_mg": 440.0,
            "fibre_g": 6.8,
            "protein_g": 8.5
        },
        "ingredients": ["Whole Wheat Flour (Atta 55%)", "Water", "Yeast", "Sugar", "Wheat Bran", "Salt", "Preservative (E282)", "Emulsifier (E472e)", "Flour Treatment Agent (E1100)"],
        "additives": ["E282", "E472e", "E1100"],
        "estimated": False
    },
    {
        "id": "ind_cnf_095",
        "name": "Cadbury Dairy Milk Chocolate",
        "brand": "Cadbury",
        "category": "confectionery",
        "per_100g": {
            "energy_kcal": 534.0,
            "sugar_g": 57.0,
            "saturated_fat_g": 18.2,
            "sodium_mg": 140.0,
            "fibre_g": 2.1,
            "protein_g": 7.8
        },
        "ingredients": ["Sugar", "Milk Solids (16%)", "Cocoa Butter", "Cocoa Solids", "Emulsifiers (E442, E476)", "Flavours"],
        "additives": ["E442", "E476"],
        "estimated": False
    },
    {
        "id": "ind_cnf_096",
        "name": "Nestle KitKat 4 Finger",
        "brand": "Nestlé",
        "category": "confectionery",
        "per_100g": {
            "energy_kcal": 515.0,
            "sugar_g": 48.0,
            "saturated_fat_g": 15.2,
            "sodium_mg": 110.0,
            "fibre_g": 2.5,
            "protein_g": 6.5
        },
        "ingredients": ["Milk Chocolate (Sugar, Milk Solids, Cocoa Butter, Cocoa Solids, Emulsifier E322)", "Wafer (Wheat Flour, Sugar, Hydrogenated Palm Oil, Salt, Raising Agent E500ii)"],
        "additives": ["E322", "E500(ii)"],
        "estimated": False
    },
    {
        "id": "ind_cnf_097",
        "name": "Cadbury 5 Star Chocolate Bar",
        "brand": "Cadbury",
        "category": "confectionery",
        "per_100g": {
            "energy_kcal": 448.0,
            "sugar_g": 52.0,
            "saturated_fat_g": 10.5,
            "sodium_mg": 160.0,
            "fibre_g": 1.5,
            "protein_g": 3.8
        },
        "ingredients": ["Sugar", "Liquid Glucose", "Milk Solids", "Invert Sugar", "Hydrogenated Palm Oil", "Cocoa Solids", "Emulsifiers (E442, E471)", "Iodised Salt"],
        "additives": ["E442", "E471"],
        "estimated": False
    },
    {
        "id": "ind_cnf_098",
        "name": "Cadbury Perk Glucose Wafer",
        "brand": "Cadbury",
        "category": "confectionery",
        "per_100g": {
            "energy_kcal": 510.0,
            "sugar_g": 44.5,
            "saturated_fat_g": 14.8,
            "sodium_mg": 170.0,
            "fibre_g": 1.8,
            "protein_g": 5.2
        },
        "ingredients": ["Sugar", "Wheat Flour", "Hydrogenated Palm Kernel Oil", "Milk Solids", "Cocoa Solids", "Glucose", "Emulsifier (E322)", "Raising Agent (E500ii)"],
        "additives": ["E322", "E500(ii)"],
        "estimated": False
    },
    {
        "id": "ind_cnf_099",
        "name": "Haldiram's Gulab Jamun (Canned)",
        "brand": "Haldiram's",
        "category": "confectionery",
        "per_100g": {
            "energy_kcal": 380.0,
            "sugar_g": 48.0,
            "saturated_fat_g": 5.5,
            "sodium_mg": 60.0,
            "fibre_g": 0.5,
            "protein_g": 5.2
        },
        "ingredients": ["Sugar Syrup (Sugar, Water)", "Milk Solids (Khoya)", "Refined Wheat Flour", "Ghee", "Cardamom", "Rose Water"],
        "additives": [],
        "estimated": False
    },
    {
        "id": "ind_cnf_100",
        "name": "Haldiram's Soan Papdi",
        "brand": "Haldiram's",
        "category": "confectionery",
        "per_100g": {
            "energy_kcal": 498.0,
            "sugar_g": 45.0,
            "saturated_fat_g": 12.0,
            "sodium_mg": 35.0,
            "fibre_g": 2.2,
            "protein_g": 5.8
        },
        "ingredients": ["Sugar", "Clarified Butter (Desi Ghee 25%)", "Refined Wheat Flour", "Gram Flour", "Almond", "Pistachio", "Cardamom"],
        "additives": [],
        "estimated": False
    }
]

def main():
    dest = Path("backend/app/data/foods.json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(FOODS, f, indent=2, ensure_ascii=False)
    print(f"Successfully generated {len(FOODS)} foods in {dest}")

if __name__ == "__main__":
    main()
