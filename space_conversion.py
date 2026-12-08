cosmic_distances = {
    "Moon": {
        "distance": 1.28,
        "unit": "light-seconds",
        "description": "Average distance from Earth"
    },
    "Sun": {
        "distance": 1.0,
        "unit": "astronomical units (AU)",
        "description": "Average distance from Earth (1 AU is approx. 93 million miles)"
    },
    "Voyager 1": {
        "distance": 165.0,
        "unit": "astronomical units (AU)",
        "description": "Distance from Earth as of recent space tracking"
    },
    "Proxima Centauri": {
        "distance": 4.24,
        "unit": "light-years",
        "description": "The closest star system to our Sun"
    },
    "Milky Way Core": {
        "distance": 8000.0,
        "unit": "parsecs (pc)",
        "description": "Distance from Earth to the center of our galaxy"
    },
    "Andromeda Galaxy": {
        "distance": 2.5,
        "unit": "million light-years",
        "description": "The nearest major galaxy to the Milky Way"
    },
    "International Space Station": {
        "distance": 216.0,
        "unit": "nautical miles",
        "description": "Average orbital altitude above Earth"
    }
}



def main():
    cosmos = input("Please tell: ").strip().title()
    if cosmos not in cosmic_distances:
        print(f"Sorry, '{cosmos}' is not in the database.")
        return
        
    print(f"you details for '{cosmos}'' are down below")
    NM = convert(cosmos, cosmic_distances[cosmos]["distance"])
    print(f"the distance is {NM:.4e} meters away")

def convert(cosmos,NM):
    if cosmos == "International Space Station":
        return NM * 1852
    if cosmos == "Andromeda Galaxy":
        return NM * (9460730472580800 * 1_000_000)
    if cosmos == "Milky Way Core":
        return NM * 30856775814913673
    if cosmos == "Proxima Centauri":
        return NM * 9460730472580800
    if cosmos == "Voyager 1" or  cosmos == "Sun":
        return NM * 149597870700
    if cosmos == "Moon":
        return NM * 299792458
        
main()
    