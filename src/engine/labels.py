"""
Predefined label sets for common image classification scenarios.
"""

LABELS = {
    "en": {
        "objects": [
            "person", "man", "woman", "child", "baby",
            "cat", "dog", "bird", "fish", "horse",
            "car", "truck", "bus", "bicycle", "motorcycle",
            "tree", "flower", "mountain", "ocean", "river",
            "building", "house", "bridge", "road", "street",
            "food", "fruit", "vegetable", "cake", "pizza",
            "phone", "computer", "keyboard", "screen", "camera",
            "book", "cup", "bottle", "chair", "table",
            "sky", "cloud", "sun", "moon", "star",
            "grass", "sand", "rock", "snow", "ice",
        ],
        "scenes": [
            "indoor", "outdoor", "nature", "city", "urban",
            "rural", "beach", "forest", "desert", "mountain",
            "office", "kitchen", "bedroom", "bathroom", "living room",
            "restaurant", "park", "garden", "pool", "gym",
            "sunset", "sunrise", "night", "dawn", "dusk",
        ],
        "styles": [
            "photograph", "painting", "drawing", "illustration",
            "cartoon", "anime", "watercolor", "oil painting",
            "sketch", "digital art", "3d render", "pixel art",
            "minimalist", "abstract", "realistic", "vintage",
            "black and white", "colorful", "dark", "bright",
        ],
        "moods": [
            "happy", "sad", "calm", "dramatic", "peaceful",
            "energetic", "mysterious", "romantic", "scary", "funny",
            "beautiful", "ugly", "clean", "messy", "elegant",
        ],
        "colors": [
            "red", "orange", "yellow", "green", "blue",
            "purple", "pink", "brown", "black", "white",
            "gray", "gold", "silver", "neon", "pastel",
        ],
        "all": None,  # Will be populated dynamically
    },
    "zh": {
        "objects": [
            "人物", "男人", "女人", "儿童", "婴儿",
            "猫", "狗", "鸟", "鱼", "马",
            "汽车", "卡车", "公交车", "自行车", "摩托车",
            "树", "花", "山", "海洋", "河流",
            "建筑", "房子", "桥", "道路", "街道",
            "食物", "水果", "蔬菜", "蛋糕", "披萨",
            "手机", "电脑", "键盘", "屏幕", "相机",
            "书", "杯子", "瓶子", "椅子", "桌子",
            "天空", "云", "太阳", "月亮", "星星",
            "草地", "沙子", "石头", "雪", "冰",
        ],
        "scenes": [
            "室内", "室外", "自然", "城市", "都市",
            "乡村", "海滩", "森林", "沙漠", "山脉",
            "办公室", "厨房", "卧室", "浴室", "客厅",
            "餐厅", "公园", "花园", "游泳池", "健身房",
            "日落", "日出", "夜晚", "黎明", "黄昏",
        ],
        "styles": [
            "照片", "油画", "素描", "插画",
            "卡通", "动漫", "水彩画", "国画",
            "速写", "数字艺术", "3D渲染", "像素艺术",
            "极简主义", "抽象", "写实", "复古",
            "黑白", "彩色", "暗调", "明亮",
        ],
        "moods": [
            "快乐", "悲伤", "平静", "戏剧性", "宁静",
            "活力", "神秘", "浪漫", "恐怖", "有趣",
            "美丽", "丑陋", "干净", "杂乱", "优雅",
        ],
        "colors": [
            "红色", "橙色", "黄色", "绿色", "蓝色",
            "紫色", "粉色", "棕色", "黑色", "白色",
            "灰色", "金色", "银色", "霓虹", "柔和",
        ],
        "all": None,
    },
    "ja": {
        "objects": [
            "人", "男性", "女性", "子供", "赤ちゃん",
            "猫", "犬", "鳥", "魚", "馬",
            "車", "トラック", "バス", "自転車", "バイク",
            "木", "花", "山", "海", "川",
            "建物", "家", "橋", "道路", "通り",
            "食べ物", "果物", "野菜", "ケーキ", "ピザ",
            "携帯", "パソコン", "キーボード", "画面", "カメラ",
            "本", "カップ", "ボトル", "椅子", "テーブル",
            "空", "雲", "太陽", "月", "星",
            "芝生", "砂", "岩", "雪", "氷",
        ],
        "scenes": [
            "屋内", "屋外", "自然", "都市", "都会",
            "田舎", "ビーチ", "森", "砂漠", "山脈",
            "オフィス", "キッチン", "寝室", "浴室", "リビング",
            "レストラン", "公園", "庭", "プール", "ジム",
            "夕日", "日出", "夜", "夜明け", "夕暮れ",
        ],
        "styles": [
            "写真", "絵画", "スケッチ", "イラスト",
            "カートゥーン", "アニメ", "水彩画", "油絵",
            "ドローイング", "デジタルアート", "3Dレンダリング", "ピクセルアート",
            "ミニマリズム", "抽象的", "リアル", "レトロ",
            "白黒", "カラー", "ダーク", "ブライト",
        ],
        "moods": [
            "幸せ", "悲しい", "穏やか", "ドラマチック", "平和",
            "エネルギッシュ", "神秘的", "ロマンチック", "怖い", "面白い",
            "美しい", "醜い", "きれい", "散らかっている", "エレガント",
        ],
        "colors": [
            "赤", "オレンジ", "黄色", "緑", "青",
            "紫", "ピンク", "茶色", "黒", "白",
            "灰色", "金色", "銀色", "ネオン", "パステル",
        ],
        "all": None,
    },
    "ko": {
        "objects": [
            "사람", "남자", "여자", "아이", "아기",
            "고양이", "개", "새", "물고기", "말",
            "자동차", "트럭", "버스", "자전거", "오토바이",
            "나무", "꽃", "산", "바다", "강",
            "건물", "집", "다리", "도로", "거리",
            "음식", "과일", "채소", "케이크", "피자",
            "휴대폰", "컴퓨터", "키보드", "화면", "카메라",
            "책", "컵", "병", "의자", "테이블",
            "하늘", "구름", "태양", "달", "별",
            "잔디", "모래", "바위", "눈", "얼음",
        ],
        "scenes": [
            "실내", "실외", "자연", "도시", "도심",
            "시골", "해변", "숲", "사막", "산맥",
            "사무실", "부엌", "침실", "욕실", "거실",
            "식당", "공원", "정원", "수영장", "체육관",
            "일몰", "일출", "밤", "새벽", "해질녘",
        ],
        "styles": [
            "사진", "그림", "스케치", "일러스트",
            "카툰", "애니메이션", "수채화", "유화",
            "드로잉", "디지털 아트", "3D 렌더링", "픽셀 아트",
            "미니멀", "추상", "리얼리즘", "빈티지",
            "흑백", "컬러", "어두운", "밝은",
        ],
        "moods": [
            "행복", "슬픔", "평온", "드라마틱", "평화",
            "에너지", "신비", "로맨틱", "무서운", "재미",
            "아름다운", "못생긴", "깨끗한", "지저분한", "우아한",
        ],
        "colors": [
            "빨간색", "주황색", "노란색", "초록색", "파란색",
            "보라색", "분홍색", "갈색", "검은색", "흰색",
            "회색", "금색", "은색", "네온", "파스텔",
        ],
        "all": None,
    },
}


def get_all_labels(lang: str = "en") -> list:
    """Get all labels for a given language.

    Args:
        lang: Language code (en, zh, ja, ko).

    Returns:
        Combined list of all labels.
    """
    if lang not in LABELS:
        lang = "en"

    all_labels = []
    for category, items in LABELS[lang].items():
        if category != "all" and items:
            all_labels.extend(items)

    # Remove duplicates while preserving order
    seen = set()
    unique = []
    for label in all_labels:
        if label not in seen:
            seen.add(label)
            unique.append(label)

    return unique


def get_category_labels(lang: str = "en", categories: list = None) -> list:
    """Get labels for specific categories.

    Args:
        lang: Language code.
        categories: List of category names (objects, scenes, styles, moods, colors).

    Returns:
        Combined list of labels from specified categories.
    """
    if lang not in LABELS:
        lang = "en"

    if categories is None:
        categories = ["objects", "scenes", "styles", "moods", "colors"]

    all_labels = []
    for cat in categories:
        if cat in LABELS[lang] and LABELS[lang][cat]:
            all_labels.extend(LABELS[lang][cat])

    # Remove duplicates
    seen = set()
    unique = []
    for label in all_labels:
        if label not in seen:
            seen.add(label)
            unique.append(label)

    return unique
