
# NutriAI Indian Food Nutrition Database
# Approximate nutrition values per 100 grams.
# Values vary with recipe, ingredients, oil and preparation.

FOOD_DATABASE = {
    # BASIC INDIAN FOODS
    "cooked rice": (130, 2.7, 28.0, 0.3),
    "brown rice": (123, 2.7, 25.6, 1.0),
    "roti": (297, 9.8, 55.0, 3.7),
    "chapati": (297, 9.8, 55.0, 3.7),
    "phulka": (280, 9.0, 55.0, 2.0),
    "naan": (310, 9.0, 50.0, 7.0),
    "butter naan": (350, 9.0, 48.0, 12.0),
    "poori": (300, 6.0, 40.0, 14.0),
    "bhatura": (330, 7.0, 45.0, 14.0),
    "plain paratha": (320, 7.0, 45.0, 13.0),
    "aloo paratha": (260, 6.0, 35.0, 11.0),
    "gobi paratha": (250, 6.0, 35.0, 10.0),
    "paneer paratha": (290, 10.0, 35.0, 12.0),
    "missi roti": (290, 11.0, 45.0, 6.0),

    # DAL AND LEGUMES
    "dal": (116, 9.0, 20.1, 0.4),
    "dal tadka": (130, 6.0, 16.0, 5.0),
    "dal fry": (140, 7.0, 17.0, 5.0),
    "dal makhani": (180, 7.0, 15.0, 10.0),
    "rajma": (125, 7.5, 20.0, 2.0),
    "rajma masala": (135, 7.0, 17.0, 5.0),
    "chole": (160, 8.0, 22.0, 5.0),
    "chana masala": (150, 7.0, 20.0, 5.0),
    "boiled chickpeas": (164, 8.9, 27.4, 2.6),
    "boiled moong": (105, 7.0, 19.0, 0.4),
    "sprouted moong": (30, 3.0, 6.0, 0.2),
    "black chana": (164, 8.9, 27.0, 2.6),
    "lobia curry": (120, 7.0, 17.0, 3.0),

    # PANEER AND VEGETABLE CURRIES
    "paneer": (265, 18.3, 1.2, 20.8),
    "paneer bhurji": (210, 14.0, 6.0, 14.0),
    "palak paneer": (150, 8.0, 7.0, 10.0),
    "matar paneer": (160, 8.0, 10.0, 10.0),
    "shahi paneer": (220, 9.0, 10.0, 16.0),
    "paneer butter masala": (230, 9.0, 12.0, 16.0),
    "paneer tikka": (220, 16.0, 8.0, 13.0),
    "aloo gobi": (110, 3.0, 14.0, 5.0),
    "bhindi masala": (100, 3.0, 10.0, 5.0),
    "baingan bharta": (100, 2.0, 12.0, 5.0),
    "mixed vegetable curry": (110, 3.0, 12.0, 6.0),
    "lauki sabzi": (60, 2.0, 8.0, 2.0),
    "palak sabzi": (75, 3.0, 7.0, 4.0),
    "cabbage sabzi": (80, 2.0, 9.0, 4.0),
    "potato curry": (120, 2.0, 17.0, 5.0),
    "kadhi": (100, 4.0, 10.0, 5.0),
    "sarson ka saag": (90, 4.0, 8.0, 5.0),

    # SOUTH INDIAN
    "idli": (146, 4.5, 30.0, 0.7),
    "plain dosa": (168, 4.0, 28.0, 4.0),
    "masala dosa": (190, 4.0, 28.0, 7.0),
    "rava dosa": (190, 4.0, 27.0, 7.0),
    "uttapam": (160, 4.0, 25.0, 5.0),
    "medu vada": (280, 8.0, 30.0, 14.0),
    "sambar": (65, 3.5, 10.0, 1.5),
    "rasam": (35, 1.5, 5.0, 1.0),
    "coconut chutney": (250, 3.0, 10.0, 22.0),
    "upma": (130, 3.5, 20.0, 4.0),
    "pongal": (150, 4.0, 24.0, 4.0),
    "lemon rice": (180, 3.0, 28.0, 6.0),
    "curd rice": (130, 4.0, 20.0, 3.0),
    "appam": (120, 2.0, 25.0, 1.0),

    # BREAKFAST AND SNACKS
    "poha": (130, 2.5, 25.0, 3.0),
    "vegetable poha": (140, 3.0, 24.0, 4.0),
    "besan chilla": (180, 8.0, 20.0, 7.0),
    "moong dal chilla": (150, 9.0, 20.0, 4.0),
    "dhokla": (160, 8.0, 22.0, 4.0),
    "khandvi": (180, 8.0, 18.0, 8.0),
    "thepla": (280, 7.0, 40.0, 10.0),
    "handvo": (200, 7.0, 25.0, 8.0),
    "samosa": (300, 6.0, 32.0, 17.0),
    "onion pakora": (280, 6.0, 30.0, 15.0),
    "bread pakora": (290, 7.0, 35.0, 14.0),
    "kachori": (350, 7.0, 40.0, 18.0),
    "vada pav": (290, 6.0, 40.0, 12.0),
    "pav bhaji": (150, 4.0, 20.0, 6.0),
    "misal pav": (180, 7.0, 22.0, 7.0),

    # RICE MEALS
    "vegetable biryani": (160, 4.0, 25.0, 5.0),
    "chicken biryani": (180, 9.0, 22.0, 6.0),
    "mutton biryani": (200, 9.0, 22.0, 8.0),
    "vegetable pulao": (150, 3.0, 25.0, 4.0),
    "jeera rice": (150, 3.0, 27.0, 3.0),
    "khichdi": (120, 4.0, 20.0, 3.0),
    "masala khichdi": (130, 4.0, 21.0, 4.0),

    # EGGS AND NON-VEGETARIAN
    "boiled egg": (155, 12.6, 1.1, 10.6),
    "egg omelette": (180, 11.0, 2.0, 14.0),
    "egg bhurji": (170, 11.0, 4.0, 12.0),
    "chicken curry": (160, 15.0, 5.0, 9.0),
    "tandoori chicken": (190, 25.0, 3.0, 9.0),
    "grilled chicken": (165, 31.0, 0.0, 3.6),
    "fish curry": (130, 15.0, 4.0, 6.0),

    # DAIRY AND FRUITS
    "milk": (61, 3.2, 4.8, 3.3),
    "curd": (61, 3.5, 4.7, 3.3),
    "buttermilk": (40, 2.0, 4.0, 1.5),
    "banana": (89, 1.1, 22.8, 0.3),
    "apple": (52, 0.3, 13.8, 0.2),
    "orange": (47, 0.9, 11.8, 0.1),
    "papaya": (43, 0.5, 11.0, 0.3),
    "watermelon": (30, 0.6, 7.6, 0.2),
    "guava": (68, 2.6, 14.3, 1.0),
    "mango": (60, 0.8, 15.0, 0.4),

    # NUTS AND OTHER COMMON FOODS
    "almonds": (579, 21.2, 21.6, 49.9),
    "peanuts": (567, 25.8, 16.1, 49.2),
    "walnuts": (654, 15.2, 13.7, 65.2),
    "oats": (389, 16.9, 66.3, 6.9),
    "boiled potato": (87, 1.9, 20.1, 0.1),
    "sweet potato": (86, 1.6, 20.1, 0.1),
    
    # ADDITIONAL PUNJABI AND NORTH INDIAN FOODS
    "chole bhature": (240, 7.0, 30.0, 10.0),
    "amritsari kulcha": (290, 8.0, 42.0, 10.0),
    "matar kulcha": (210, 7.0, 34.0, 6.0),
    "kadhi pakora": (140, 5.0, 12.0, 8.0),
    "malai kofta": (220, 6.0, 15.0, 15.0),
    "paneer lababdar": (210, 10.0, 9.0, 15.0),
    "dum aloo": (150, 3.0, 18.0, 8.0),
    "matar mushroom": (110, 5.0, 10.0, 5.0),
    "soya chaap": (200, 15.0, 8.0, 12.0),
    "dal baati": (230, 7.0, 32.0, 9.0),
    "makki roti": (300, 7.0, 45.0, 10.0),
    "boondi raita": (100, 4.0, 10.0, 5.0),
    "vegetable raita": (60, 3.0, 6.0, 2.0),

    # BENGALI AND EASTERN INDIAN
    "luchi": (330, 6.0, 45.0, 14.0),
    "aloo posto": (140, 3.0, 15.0, 8.0),
    "shukto": (90, 3.0, 10.0, 4.0),
    "cholar dal": (150, 7.0, 20.0, 5.0),
    "macher jhol": (100, 12.0, 4.0, 4.0),
    "kosha mangsho": (230, 18.0, 5.0, 15.0),
    "ghugni": (130, 7.0, 19.0, 3.0),
    "litti chokha": (220, 7.0, 30.0, 8.0),
    "sattu paratha": (290, 10.0, 38.0, 10.0),
    "pakhala bhata": (90, 2.0, 18.0, 1.0),

    # MAHARASHTRIAN FOODS
    "sabudana khichdi": (180, 2.0, 32.0, 5.0),
    "thalipeeth": (250, 8.0, 35.0, 9.0),
    "puran poli": (300, 7.0, 48.0, 9.0),
    "bharli vangi": (140, 3.0, 12.0, 9.0),
    "zunka": (160, 9.0, 14.0, 7.0),
    "bhakri": (250, 7.0, 48.0, 4.0),
    "kothimbir vadi": (230, 8.0, 25.0, 10.0),
    "modak": (260, 4.0, 40.0, 10.0),
    "shrikhand": (220, 6.0, 30.0, 9.0),

    # STREET FOOD AND CHAAT
    "pani puri": (180, 4.0, 28.0, 6.0),
    "golgappa": (180, 4.0, 28.0, 6.0),
    "bhel puri": (150, 4.0, 25.0, 4.0),
    "sev puri": (220, 5.0, 28.0, 10.0),
    "dahi puri": (190, 5.0, 25.0, 8.0),
    "papdi chaat": (220, 5.0, 27.0, 10.0),
    "dahi bhalla": (160, 6.0, 20.0, 6.0),
    "aloo tikki": (220, 4.0, 30.0, 10.0),
    "ragda pattice": (180, 5.0, 27.0, 6.0),
    "aloo chaat": (160, 3.0, 25.0, 6.0),
    "kathi roll": (230, 9.0, 28.0, 9.0),
    "vegetable frankie": (210, 6.0, 28.0, 8.0),
    "veg momos": (180, 5.0, 30.0, 4.0),
    "fried momos": (250, 6.0, 30.0, 12.0),

    # INDIAN SWEETS
    "gulab jamun": (330, 5.0, 55.0, 11.0),
    "rasmalai": (180, 6.0, 25.0, 7.0),
    "rasgulla": (180, 4.0, 40.0, 1.0),
    "jalebi": (380, 2.0, 75.0, 10.0),
    "imarti": (350, 5.0, 60.0, 10.0),
    "rice kheer": (150, 4.0, 25.0, 4.0),
    "phirni": (140, 4.0, 22.0, 4.0),
    "gajar halwa": (220, 4.0, 30.0, 10.0),
    "moong dal halwa": (400, 8.0, 45.0, 22.0),
    "besan ladoo": (450, 10.0, 48.0, 25.0),
    "motichoor ladoo": (400, 6.0, 55.0, 18.0),
    "kaju katli": (480, 10.0, 55.0, 25.0),
    "milk barfi": (350, 9.0, 45.0, 15.0),
    "peda": (350, 9.0, 45.0, 15.0),
    "soan papdi": (500, 6.0, 60.0, 27.0),
    "kulfi": (220, 5.0, 25.0, 11.0),

    # GRAINS, LENTILS AND PROTEIN FOODS
    "toor dal": (120, 7.0, 22.0, 0.5),
    "urad dal": (116, 9.0, 20.0, 0.5),
    "masoor dal": (116, 9.0, 20.0, 0.4),
    "chana dal": (164, 9.0, 27.0, 2.0),
    "besan": (387, 22.0, 58.0, 7.0),
    "sattu": (380, 22.0, 58.0, 6.0),
    "soy chunks": (345, 52.0, 33.0, 0.5),
    "tofu": (76, 8.0, 1.9, 4.8),
    "makhana": (350, 9.0, 77.0, 0.5),
    "quinoa": (120, 4.4, 21.3, 1.9),
    "ragi flour": (336, 7.3, 72.0, 1.5),
    "jowar flour": (329, 10.4, 72.6, 1.9),
    "bajra flour": (361, 11.6, 67.5, 5.0),
    "amaranth": (371, 13.6, 65.3, 7.0),
    "corn": (86, 3.3, 19.0, 1.4),
    "flax seeds": (534, 18.3, 28.9, 42.2),
    "chia seeds": (486, 16.5, 42.1, 30.7),
    "pumpkin seeds": (559, 30.2, 10.7, 49.0),
    "sunflower seeds": (584, 20.8, 20.0, 51.5),

    # MORE VEGETABLES
    "cucumber": (15, 0.7, 3.6, 0.1),
    "tomato": (18, 0.9, 3.9, 0.2),
    "onion": (40, 1.1, 9.3, 0.1),
    "carrot": (41, 0.9, 9.6, 0.2),
    "broccoli": (34, 2.8, 6.6, 0.4),
    "cauliflower": (25, 1.9, 5.0, 0.3),
    "green peas": (81, 5.4, 14.5, 0.4),
    "capsicum": (20, 0.9, 4.6, 0.2),
    "spinach": (23, 2.9, 3.6, 0.4),
    "beetroot": (43, 1.6, 9.6, 0.2),
    "mushroom": (22, 3.1, 3.3, 0.3),
    "bottle gourd": (14, 0.6, 3.4, 0.0),
    "pumpkin": (26, 1.0, 6.5, 0.1),

    # MORE FRUITS
    "pomegranate": (83, 1.7, 18.7, 1.2),
    "pineapple": (50, 0.5, 13.1, 0.1),
    "strawberry": (32, 0.7, 7.7, 0.3),
    "grapes": (69, 0.7, 18.1, 0.2),
    "kiwi": (61, 1.1, 14.7, 0.5),
    "pear": (57, 0.4, 15.2, 0.1),
    "chikoo": (83, 0.4, 19.9, 1.1),
    "custard apple": (94, 2.1, 23.6, 0.3),

}


def calculate_food_nutrition(food_name: str, quantity_grams: float):
    normalized_name = food_name.strip().lower()

    if quantity_grams <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if normalized_name not in FOOD_DATABASE:
        raise ValueError(
            "Food not found. Please select a food from our database."
        )

    calories, protein, carbs, fat = FOOD_DATABASE[normalized_name]
    multiplier = quantity_grams / 100

    return {
        "food_name": normalized_name,
        "quantity_grams": quantity_grams,
        "calories": round(calories * multiplier, 2),
        "protein": round(protein * multiplier, 2),
        "carbohydrates": round(carbs * multiplier, 2),
        "fat": round(fat * multiplier, 2),
    }



def search_foods(search_term: str):
    search_term = search_term.strip().lower()

    if not search_term:
        return []

    return [
        {
            "name": name,
            "calories_per_100g": values[0],
            "protein_per_100g": values[1],
            "carbs_per_100g": values[2],
            "fat_per_100g": values[3],
        }
        for name, values in FOOD_DATABASE.items()
        if search_term in name
    ]
