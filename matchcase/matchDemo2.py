season = input("enter season")

match season:
    case "summer" | "s" | "SUMMER":
        print("drink more water...")
    case "winter" | "w":
        print("dont drink chilled water")    
    case "monsoon" | "m":
        print("dont drink outside water...")    
    case _:
        print("invalid choice ")    