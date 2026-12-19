#!/usr/bin/env python3
"""Build a copy-paste prompt for one frame of an AI couple photo set."""

import argparse

SCENES = {
    "cafe": ("咖啡店约会", "窗边座位旁，桌上有两杯咖啡", "窗边自然光"),
    "seaside": ("海边旅行", "海滩和落日背景", "黄金时刻逆光"),
    "home": ("居家沙发", "沙发和暖色台灯旁", "暖色室内光"),
    "night-market": ("夜市小吃", "小吃摊和灯串虚化背景", "暖色夜景光"),
    "snow": ("雪天街头", "雪地和街道灯光背景", "冷色天光加暖路灯"),
    "amusement": ("游乐园", "摩天轮和彩灯背景", "傍晚柔光"),
    "car": ("车内自拍", "车内座椅上，车窗透光", "车窗自然光"),
    "supermarket": ("超市采购", "货架虚化背景，推着购物车", "明亮顶光"),
    "camping": ("露营", "帐篷和篝火旁，星空背景", "篝火暖光"),
    "birthday": ("生日派对", "蛋糕和气球旁", "暖色室内光"),
    "fireworks": ("跨年烟花", "江边夜空烟花背景", "夜景加烟花光"),
    "old-street": ("老街散步", "老建筑和石板路背景", "午后阳光"),
}

EMOTIONS = {
    "cafe": "轻松亲近，眼神在镜头和对方之间交替，自然微笑",
    "seaside": "温柔安静，软眼神，闭口轻笑，头靠向对方，看远方或对方",
    "home": "松弛归属感，半笑，做日常事的样子，不对镜头表演",
    "night-market": "开心打趣，抓拍中的真实笑意，看对方和食物",
    "snow": "温柔安静，软眼神，闭口轻笑，靠向对方取暖",
    "amusement": "开心玩闹，抓拍中的真实笑意，眼神活泼",
    "car": "轻松亲近，对镜头轻轻微笑",
    "supermarket": "日常打趣，边采购边逗对方的笑意",
    "camping": "安静温暖，篝火边的柔和微笑，看对方",
    "birthday": "惊喜宠溺，一人看蛋糕一人看对方",
    "fireworks": "温柔感动，软眼神，闭口轻笑，头靠向对方",
    "old-street": "轻松亲近，边走边聊的自然微笑，眼神交替",
}

MOODS = {
    "early": "暧昧期氛围：保持半步距离，眼神交流多，动作克制",
    "honeymoon": "热恋期氛围：牵手、靠肩、笑容自然，亲密但日常",
    "longterm": "老夫老妻氛围：松弛默契，日常动作，不刻意摆拍",
}

SELFIE_POSES = {
    "cheek-kiss": "亲脸颊姿势：一人亲对方脸颊，被亲的人对镜头做俏皮反应",
    "forehead-kiss": "亲额头姿势：一人亲对方额头，被亲的人闭眼轻笑",
    "foreheads-together": "额头相抵姿势：两人额头贴额头，闭眼安静微笑",
    "nose-to-nose": "鼻尖相碰姿势：脸贴近鼻尖轻触，忍笑的暧昧感",
    "cheek-squish": "捏脸姿势：两人同时捏对方脸颊，搞怪欢喜冤家感",
    "half-hearts": "半心拼图姿势：两人各比半颗心，手在画面中间拼合",
    "mirror": "镜子自拍：手机入镜，后抱或亲额头，同款穿搭",
    "phone-cover": "手机挡脸姿势：一人用手机挡脸，另一人宠溺地看她",
    "piggyback": "背后趴肩姿势：一人趴在对方背上，手臂环着脖子",
    "whisper": "耳语反应姿势：一人耳语，另一人对镜头惊讶或大笑",
    "toast": "举杯对镜头姿势：饮料举向镜头形成前景纵深",
}

CAMERAS = {
    "selfie": "手机前置自拍视角，一人手臂入镜，轻微广角感",
    "candid": "朋友他拍视角，自然抓拍，人物可以不看镜头",
    "film": "胶片机记录感，轻微颗粒和暖色调",
}


def build(scene: str, mood: str, camera: str, pose: str | None = None) -> str:
    name, background, light = SCENES[scene]
    pose_text = f"自拍姿势：{SELFIE_POSES[pose]}。手机略高于眼睛微微下倾，举手机的手臂入镜形成前景，两张脸离镜头距离接近。" if pose else ""
    return (
        f"把图一和图二的两个人合成一张情侣日常照，场景是{name}，{background}。"
        f"{MOODS[mood]}。{CAMERAS[camera]}。{pose_text}本张情感：{EMOTIONS[scene]}，眼神、嘴角、眉毛和头部倾斜都为这个情感服务。"
        "严格保留两个人的脸型、五官、发型和个人特征，必须一眼认出是同两个人。"
        "身高差、头身比例、眼线和透视一致，站在同一地面，接触阴影自然。"
        "生成前先比较两张源照片的精致程度，对光线、皮肤状态、清晰度和造型相对不精致的一方做自然级美颜精修：重塑光线和眼神光，去油光瑕疵但保留毛孔纹理，校正肤色，整理发丝和眼镜反光；不换脸、不改骨相，保留个人特征，使两人精致程度一致。"
        f"统一光线：{light}，两人光源方向、色温、清晰度和噪点一致。"
        "两人表情属于同一瞬间、情绪强度一致，眼神逻辑成立；表情强度按场景决定，整体自然克制像真实手机照片；禁止严肃抿嘴证件照表情，也禁止咧嘴大笑露满口牙、眯眼的夸张假笑。"
        "身份优先：表情封顶轻轻微笑，脸保持正面偏三分之四，不大笑不侧脸不仰头；自然感靠姿态和手部动作。平视原则：两人脸在接近高度，都站都坐或一起走，禁止一人站着俯视一人坐着仰视。情感双向：她看他，他就回望微笑，不看镜头面无表情。颜色呼应不相同：用深色版或点缀色，禁止同色成套。"
        "姿态和谐：男生肩膀打开下沉挺胸脖子拉长下巴水平，重心放一条腿身体侧向女生，手有事做牵手扶腰拿杯子，禁止双手插兜含胸驼背僵直站立，松弛自信像本来就属于这个画面。"
        "身材比例优化：男生适度收腰收腹、肩线相对腰线更宽、颈部腿部线条拉长、站姿挺拔，与女生体型更配；保持脸和身份锚点不变，头身比协调，还是同一个人只是状态更好，不做健身模特身材。"
        "服饰和谐：先读女生的衣服风格、正式度、色板和鞋，男生的衣服配到同等级同风格家族，颜色呼应不复制图案，版型合身面料有质感，鞋同场合，发型仪容用力程度匹配；不做夸张同款。牵手和遮挡关系正确，手部手指完整自然。"
        "和谐要求：两人属于同一现实等级，美颜预算一致，不一人杂志级一人日常级；保留各自身份锚点（脸宽、眼型、鼻子、嘴型、发际线、眼镜、笑的不对称），不修成通用明星脸；妆容、发型用力程度和服装正式度匹配，像一起生活的人；接触要有重量，头靠肩压出褶皱、捏脸变形、牵手有压力；微表情不对称，一人主导情绪另一人慢半拍反应；场景有生活痕迹不样板间；一张只有一个主角元素。"
        "构图有纵深三层：前景有虚化元素或伸向镜头的手，人物在中景，背景能读出地点；用街道、栏杆、窗框等引导线指向两人，适当留白。身体朝向彼此，有两到三个可信接触点，每只手都有事做。保留风吹头发、真实皮肤纹理等可信的不完美，不要过度精致对称。"
        "不多出其他人，背景不出现可读文字和假 Logo。竖版构图，高清，真实生活照片质感。"
        "这是 AI 生成的情侣写真，人物为有同意的成年人或虚构伴侣。"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=sorted(SCENES), default="cafe")
    parser.add_argument("--mood", choices=sorted(MOODS), default="honeymoon")
    parser.add_argument("--camera", choices=sorted(CAMERAS), default="selfie")
    parser.add_argument("--pose", choices=sorted(SELFIE_POSES), default=None)
    parser.add_argument("--list-scenes", action="store_true")
    args = parser.parse_args()

    if args.list_scenes:
        for key, (name, *_rest) in SCENES.items():
            print(f"{key}: {name}")
        return 0

    print(build(args.scene, args.mood, args.camera, args.pose))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
