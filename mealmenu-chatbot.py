import random
import requests

# --- 설정 ---
OPENWEATHERMAP_API_KEY = "4015f0b004fb1563bc0a33aa38bb4b0c"

# --- 메뉴 데이터 ---
MENU_DATA = {
    "점심": {
        "한식": ["비빔밥", "김치찌개", "제육덮밥", "냉면", "칼국수"],
        "중식": ["짜장면", "짬뽕", "볶음밥", "마파두부"],
        "일식": ["돈까스", "초밥", "우동", "소바", "회덮밥"],
        "양식": ["파스타", "샐러드", "샌드위치", "햄버거"]
    },
    "저녁": {
        "한식": ["삼겹살", "불고기", "된장찌개와 밥", "감자탕", "닭갈비"],
        "중식": ["양꼬치", "탕수육", "깐풍기", "고추잡채"],
        "일식": ["라멘", "이자카야 안주", "모듬회", "야키니쿠"],
        "양식": ["스테이크", "피자", "리조또", "감바스"]
    }
}

WEATHER_MENU_DATA = {
    "점심": {
        "rain": ["칼국수", "수제비", "김치전"],
        "clear": ["냉면", "비빔밥", "샐러드"],
        "hot": ["초계국수", "콩국수", "물회"],
        "cold": ["순대국", "뼈해장국", "만둣국"],
        "clouds": ["제육덮밥", "돈까스", "샌드위치"],
    },
    "저녁": {
        "rain": ["파전", "짬뽕", "감자탕"],
        "clear": ["삼겹살", "회", "치킨"],
        "hot": ["장어구이", "보쌈", "맥주와 나초"],
        "cold": ["김치찌개", "어묵탕", "불닭"],
        "clouds": ["찜닭", "고추잡채", "피자"],
    }
}

def get_weather(city):
    """지정된 도시의 현재 날씨 정보를 가져옵니다."""
    if not OPENWEATHERMAP_API_KEY or OPENWEATHERMAP_API_KEY == "YOUR_API_KEY":
        return None, "API 키가 설정되지 않았습니다."

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHERMAP_API_KEY}&units=metric&lang=kr"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        weather_main = data['weather'][0]['main'].lower()
        temp = data['main']['temp']
        
        if "rain" in weather_main:
            return "rain", temp
        elif temp > 28:
            return "hot", temp
        elif temp < 5:
            return "cold", temp
        elif "clouds" in weather_main:
            return "clouds", temp
        else:
            return "clear", temp
            
    except requests.exceptions.RequestException as e:
        return None, f"날씨 정보를 가져오는 데 실패했습니다: {e}"
    except (KeyError, IndexError):
        return None, "날씨 정보 형식이 잘못되었습니다."


def recommend_menu(meal_type, category=None, weather=None):
    """
    주어진 조건에 따라 메뉴를 추천합니다.
    """
    if weather:
        menu_list = WEATHER_MENU_DATA.get(meal_type, {}).get(weather)
        if menu_list:
            return random.choice(menu_list)
        return "날씨에 맞는 메뉴를 찾지 못했어요. 다른 추천을 시도해 보세요."

    if category:
        all_menus_for_meal = []
        for cat_menus in MENU_DATA.get(meal_type, {}).values():
            all_menus_for_meal.extend(cat_menus)

        if category == "아무거나":
            if not all_menus_for_meal:
                return None
            return random.choice(all_menus_for_meal)
        
        menu_list = MENU_DATA.get(meal_type, {}).get(category)
        if not menu_list:
            return None
        
        return random.choice(menu_list)
    
    return None

def main():
    """챗봇의 메인 루프를 실행합니다."""
    print("안녕하세요! 식사 메뉴 추천 챗봇입니다.")
    print("종료하려면 '종료'를 입력하세요.")

    while True:
        recommend_type = input("\n어떤 추천을 원하세요? (1: 일반 추천, 2: 날씨 기반 추천): ")

        if recommend_type.lower() == '종료':
            print("챗봇을 종료합니다. 맛있게 식사하세요!")
            break

        if recommend_type == "1":
            meal_type_input = input("어떤 식사 메뉴를 추천해 드릴까요? (점심, 저녁): ")
            if meal_type_input not in ["점심", "저녁"]:
                print("-> '점심' 또는 '저녁' 중에서 선택해주세요.")
                continue

            category_input = input(f"어떤 종류의 음식을 원하세요? (한식, 중식, 일식, 양식, 아무거나): ")
            recommended_menu = recommend_menu(meal_type_input, category=category_input)
            
            if recommended_menu:
                print(f"-> 좋습니다! 오늘 {meal_type_input} 메뉴로 '{recommended_menu}' 어떠세요?")
            else:
                print("-> 죄송합니다. 유효한 음식 종류를 입력해주세요.")

        elif recommend_type == "2":
            meal_type_input = input("어떤 식사 메뉴를 추천해 드릴까요? (점심, 저녁): ")
            if meal_type_input not in ["점심", "저녁"]:
                print("-> '점심' 또는 '저녁' 중에서 선택해주세요.")
                continue

            city = input("현재 계신 도시를 입력해주세요 (예: Seoul): ")
            weather, temp = get_weather(city)
            
            if weather:
                print(f"-> 현재 {city}의 날씨는 {weather}, 온도는 {temp}°C 입니다.")
                recommended_menu = recommend_menu(meal_type_input, weather=weather)
                print(f"-> 이런 날씨에는 '{recommended_menu}' ({meal_type_input}) 어떠세요?")
            else:
                print(f"-> {temp}") # temp 변수에 오류 메시지가 담겨 있음

        else:
            print("-> '1' 또는 '2' 중에서 선택해주세요.")
            continue

if __name__ == "__main__":
    main()
