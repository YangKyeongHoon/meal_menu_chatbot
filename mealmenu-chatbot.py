import random

# --- 메뉴 데이터 (점심/저녁 구분) ---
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

def recommend_menu(meal_type, category):
    """
    주어진 식사 시간과 카테고리에서 메뉴를 추천합니다.
    """
    all_menus_for_meal = []
    for cat_menus in MENU_DATA.get(meal_type, {}).values():
        all_menus_for_meal.extend(cat_menus)

    if category == "아무거나":
        if not all_menus_for_meal:
            return None
        return random.choice(all_menus_for_meal)
    
    # 특정 카테고리의 메뉴 리스트를 가져옴
    menu_list = MENU_DATA.get(meal_type, {}).get(category)
    if not menu_list:
        return None # 해당 카테고리가 없는 경우
    
    return random.choice(menu_list)

def main():
    """
    챗봇의 메인 루프를 실행합니다.
    """
    print("안녕하세요! 식사 메뉴 추천 챗봇입니다.")
    print("종료하려면 '종료'를 입력하세요.")

    while True:
        meal_type_input = input("\n어떤 식사 메뉴를 추천해 드릴까요? (점심, 저녁): ")

        if meal_type_input.lower() == '종료':
            print("챗봇을 종료합니다. 맛있게 식사하세요!")
            break
        
        if meal_type_input not in ["점심", "저녁"]:
            print("-> '점심' 또는 '저녁' 중에서 선택해주세요.")
            continue

        category_input = input(f"어떤 종류의 음식을 원하세요? (한식, 중식, 일식, 양식, 아무거나): ")
        
        if category_input.lower() == '종료':
            print("챗봇을 종료합니다. 맛있게 식사하세요!")
            break

        recommended_menu = recommend_menu(meal_type_input, category_input)
        
        if recommended_menu:
            print(f"-> 좋습니다! 오늘 {meal_type_input} 메뉴로 '{recommended_menu}' 어떠세요?")
        else:
            print("-> 죄송합니다. 유효한 음식 종류를 입력해주세요.")

if __name__ == "__main__":
    main()