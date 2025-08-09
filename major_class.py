# ==============================================================================
# --- COMPREHENSIVE & REFINED MAJOR CLASS MAP ---
# ==============================================================================
MAJOR_CLASS_MAP = {
    # --- Scenery & Geography ---
    'lake': 'Lake 🏞️', 'lakeside': 'Lake 🏞️', 'beach': 'Beach 🏖️',
    'seashore': 'Beach 🏖️', 'coast': 'Beach 🏖️', 'ocean': 'Ocean 🌊',
    'sea': 'Sea 🌊', 'river': 'River 🏞️', 'waterfall': 'Waterfall 🏞️',
    'geyser': 'Geyser 🏞️', 'mountain': 'Mountain 🏔️', 'volcano': 'Volcano 🌋', 
    'valley': 'Valley 🏞️', 'cliff': 'Cliff 🏞️', 'dune': 'Dune 🏜️', 
    'island': 'Island 🏝️', 'forest': 'Forest 🌳', 'rain_forest': 'Forest 🌳', 
    'meadow': 'Meadow 🏞️', 'prairie': 'Prairie 🏞️', 'landscape': 'Landscape 🏞️',

    # --- Buildings & Structures ---
    'castle': 'Castle 🏰', 'church': 'Church ⛪', 'mosque': 'Mosque 🕌',
    'monastery': 'Monastery 🏛️', 'palace': 'Palace 🏛️', 'bridge': 'Bridge 🌉',
    'tower': 'Tower 🗼', 'lighthouse': 'Lighthouse', 'dome': 'Dome 🏛️',
    'house': 'House 🏠', 'barn': 'Barn 🏠', 'dam': 'Dam 🏗️',

    # --- Food & Drink (Placed before Insects to prevent 'bee' in 'beer' bug) ---
    'pizza': 'Pizza 🍕', 'hamburger': 'Hamburger 🍔', 'hotdog': 'Hotdog 🌭',
    'ice_cream': 'Ice Cream 🍦', 'cake': 'Cake 🎂', 'chocolate': 'Chocolate 🍫',
    'banana': 'Banana 🍌', 'apple': 'Apple 🍎', 'orange': 'Orange 🍊',
    'coffee': 'Coffee ☕', 'wine': 'Wine 🍷', 'beer': 'Beer 🍺', 'bottle': 'Bottle',

    # --- Mammals (Domestic & Wild) ---
    'dog': 'Dog 🐕', 'retriever': 'Dog 🐕', 'terrier': 'Dog 🐕', 'poodle': 'Dog 🐕',
    'dalmatian': 'Dog 🐕', 'bulldog': 'Dog 🐕', 'beagle': 'Dog 🐕', 'pug': 'Dog 🐕',
    'pyrenees': 'Dog 🐕', 'sheepdog': 'Dog 🐕', 'collie': 'Dog 🐕', 'hound': 'Dog 🐕',
    'corgi': 'Dog 🐕', 'rottweiler': 'Dog 🐕', 'boxer': 'Dog 🐕', 'spaniel': 'Dog 🐕',
    'cat': 'Cat 🐈', 'lion': 'Lion 🦁', 'tiger': 'Tiger 🐅', 'leopard': 'Leopard 🐆',
    'cheetah': 'Cheetah 🐆', 'jaguar': 'Jaguar 🐆', 'cougar': 'Cougar 🐆', 'lynx': 'Lynx 🐆',
    'bear': 'Bear 🐻', 'horse': 'Horse 🐎', 'zebra': 'Zebra 🐎', 'monkey': 'Monkey 🐒',
    'gorilla': 'Gorilla 🐒', 'chimpanzee': 'Chimpanzee 🐒', 'elephant': 'Elephant 🐘',
    'fox': 'Fox 🦊', 'wolf': 'Wolf 🐺', 'deer': 'Deer 🦌', 'panda': 'Panda 🐼',
    'koala': 'Koala 🐨', 'bat': 'Bat 🦇', 'rabbit': 'Rabbit 🐇',
    
    # --- Birds ---
    'bird': 'Bird 🐦', 'eagle': 'Eagle 🦅', 'owl': 'Owl 🦉', 'macaw': 'Macaw 🦜',
    'cockatoo': 'Cockatoo 🦜', 'parrot': 'Parrot 🦜', 'chickadee': 'Chickadee 🐦',
    'peacock': 'Peacock 🦚', 'swan': 'Swan 🦢', 'duck': 'Duck 🦆', 'goose': 'Goose 🦢',
    'penguin': 'Penguin 🐧', 'flamingo': 'Flamingo 🦩', 'ostrich': 'Ostrich 🐦',

    # --- Aquatic Life ---
    'fish': 'Fish 🐠', 'shark': 'Shark 🦈', 'ray': 'Stingray', 'jellyfish': 'Jellyfish', 
    'starfish': 'Starfish ⭐', 'lobster': 'Lobster 🦞', 'crab': 'Crab 🦀', 'snail': 'Snail 🐌',

    # --- Reptiles & Amphibians ---
    'snake': 'Snake 🐍', 'lizard': 'Lizard 🦎', 'turtle': 'Turtle 🐢',
    'crocodile': 'Crocodile 🐊', 'dinosaur': 'Dinosaur 🦖', 'frog': 'Frog 🐸',

    # --- Insects & Arachnids ---
    'insect': 'Insect 🦋', 'bee': 'Bee 🐝', 'ant': 'Ant 🐜', 'fly': 'Fly 🪰',
    'butterfly': 'Butterfly 🦋', 'spider': 'Spider 🕷️', 'scorpion': 'Scorpion 🦂',

    # --- Plants ---
    'flower': 'Flower 🌸', 'fungus': 'Fungus 🍄', 'mushroom': 'Mushroom 🍄', 'tree': 'Tree 🌳',

    # --- Vehicles ---
    'car': 'Car 🚗', 'truck': 'Truck 🚚', 'bus': 'Bus 🚌', 'motorcycle': 'Motorcycle 🏍️',
    'bicycle': 'Bicycle 🚲', 'boat': 'Boat 🚢', 'airliner': 'Airplane ✈️',
    'plane': 'Airplane ✈️', 'train': 'Train 🚆', 'ambulance': 'Ambulance 🚑',
    'police_van': 'Police Van 🚓',

    # --- Electronics & Instruments ---
    'keyboard': 'Keyboard ⌨️', 'monitor': 'Monitor 🖥️', 'laptop': 'Laptop 💻',
    'mouse': 'Mouse 🖱️', 'remote_control': 'Remote Control 📺', 'cellphone': 'Phone 📱',
    'camera': 'Camera 📷', 'guitar': 'Guitar 🎸', 'piano': 'Piano 🎹',
    'violin': 'Violin 🎻', 'drum': 'Drum 🥁', 'microphone': 'Microphone 🎤',

    # --- Clothing & Accessories ---
    'suit': 'Suit 👔', 'jean': 'Jeans 👖', 'shirt': 'Shirt 👕', 'sock': 'Socks 🧦', 
    'shoe': 'Shoes 👟', 'sandal': 'Sandals 👡', 'boot': 'Boots 👢', 'hat': 'Hat 👒',
    'sunglasses': 'Sunglasses 😎', 'sunglass': 'Sunglasses 😎', 'handbag': 'Handbag 👜',

    # --- Household & Furniture ---
    'chair': 'Chair 🪑', 'table': 'Table', 'couch': 'Couch 🛋️', 'bed': 'Bed 🛏️',
    'desk': 'Desk', 'lamp': 'Lamp 💡', 'vase': 'Vase', 'plate': 'Plate',
    'cup': 'Cup ☕', 'pot': 'Pot 🍳',

    # --- Sports Equipment ---
    'ball': 'Ball ⚽', 'racket': 'Racket 🎾', 'ski': 'Skis 🎿',
    'surfboard': 'Surfboard 🏄', 'skateboard': 'Skateboard 🛹', 'helmet': 'Helmet ⛑️',
}