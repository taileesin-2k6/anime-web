import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "chitose-kun-wa-ramune-bin-no-naka_22.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "chitose-kun-wa-ramune-bin-no-naka_22.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Chitose Ep 22.
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("And just like that,", "just like that", "idiom", "cứ như thế / thoắt cái đã"),
    ("get into the zone, genius", "get into the zone", "idiom", "bước vào trạng thái nhập tâm đỉnh cao"),
    ("got tired halfway through", "halfway through", "idiom", "giữa chừng"),
    ("thanks from the start.", "from the start", "idiom", "ngay từ ban đầu"),
    ("don't deliver results,", "deliver results", "collocation", "mang lại kết quả thực tế"),
    ("send them flying.", "send them flying", "idiom", "đánh cho bóng bay vút lên xa"),
    ("I'm a genius, after all.", "after all", "idiom", "dù sao đi nữa"),
    ("You've got guts,", "got guts", "idiom", "to gan / bản lĩnh gớm"),
    ("went three-for-three", "three-for-three", "collocation", "đánh 3 lượt trúng cả 3 (tỉ lệ 100%)"),
    ("was an intentional walk.", "intentional walk", "collocation", "cố ý cho đối thủ đi bộ lên gôn"),
    ("I'll leave it to you.", "leave it to", "phrasal", "giao phó hết cho ai"),
    ("I shut down famous", "shut down", "phrasal", "khóa chặt / vô hiệu hóa hoàn toàn"),
    ("famous powerhouse schools", "powerhouse schools", "collocation", "những ngôi trường thể thao sừng sỏ hùng mạnh"),
    ("made it all the way to the finals", "made it", "phrasal", "tiến tới được"),
    ("all the way to the finals", "all the way", "idiom", "một mạch suốt chặng đường"),
    ("for the first time in my life", "for the first time", "idiom", "lần đầu tiên"),
    ("mean a comeback win.", "comeback win", "collocation", "chiến thắng lội ngược dòng"),
    ("running away from you,", "running away", "phrasal", "trốn chạy khỏi"),
    ("lost my resolve and", "lost my resolve", "collocation", "đánh mất ý chí quyết tâm"),
    ("easily gave up a walk-off hit", "gave up", "phrasal", "để mất / để đối thủ ghi điểm"),
    ("a walk-off hit", "walk-off hit", "collocation", "cú đánh kết thúc ấn định trận đấu"),
    ("That's why I gave up.", "gave up", "phrasal", "bỏ cuộc / từ bỏ"),
    ("Then let's settle this.", "settle this", "collocation", "phân thắng bại dứt điểm chuyện này"),
    ("Good grief.", "Good grief", "idiom", "trời đất ơi / chịu thua thật"),
    ("went by in the blink of an eye.", "went by", "phrasal", "trôi qua"),
    ("in the blink of an eye.", "in the blink of an eye", "idiom", "chỉ trong nháy mắt"),
    ("Instead of running away, you're", "running away", "phrasal", "chạy trốn"),
    ("facing it head-on.", "facing it head-on", "idiom", "đối mặt trực diện"),
    ("made me cry my heart out,", "cry my heart out", "idiom", "khóc cạn nước mắt / khóc nức nở"),
    ("give you a good luck charm,", "good luck charm", "collocation", "lá bùa cầu may"),
    ("feel me all the time?", "all the time", "idiom", "mọi lúc mọi nơi"),
    ("Stop right there!", "Stop right there", "idiom", "đứng yên ngay đó"),
    ("want a pep talk that badly,", "pep talk", "collocation", "lời cổ vũ khích lệ tinh thần"),
    ("let's get fired up.", "fired up", "phrasal", "lên dây cót / sục sôi khí thế"),
    ("whole body is already fired up.", "fired up", "phrasal", "hừng hực nhiệt huyết"),
    ("always reeks of sweat", "reeks of", "phrasal", "nồng nặc mùi"),
    ("can't make it because", "make it", "phrasal", "thu xếp tới được"),
    ("has a family matter.", "family matter", "collocation", "việc riêng gia đình"),
    ("That's a shame.", "That's a shame", "idiom", "tiếc thật đấy"),
    ("Fielding doesn't rely on", "rely on", "phrasal", "phụ thuộc vào"),
    ("a big, show-off idiot?", "show-off", "collocation", "kẻ thích phô trương làm màu"),
    ("who were stiff with nerves", "stiff with nerves", "idiom", "cứng đờ vì căng thẳng"),
    ("suddenly became full of life.", "full of life", "idiom", "tràn đầy sức sống / phấn chấn hẳn lên"),
    ("Saku, go for it!", "go for it", "phrasal", "tiến lên đi / cố hết sức đi"),
    ("little fan service.", "fan service", "collocation", "chiêu trò chiều lòng người hâm mộ"),
    ("Break down! The walls!", "Break down", "phrasal", "đập tan / phá vỡ"),
    ("Line up!", "Line up", "phrasal", "xếp thành hàng"),
    ("turning into a pitcher's duel.", "pitcher's duel", "collocation", "màn đấu trí tay đôi giữa hai tay ném"),
    ("Saku, knock it out!", "knock it out", "phrasal", "đánh bóng bay vọt ra ngoài"),
    ("Please go easy on me.", "go easy on", "idiom", "nương tay / nhẹ tay với ai"),
    ("just taking it easy against", "taking it easy", "idiom", "nương tay / chưa bung hết sức"),
    ("clean three-up, three-down", "three-up, three-down", "collocation", "hạ gục gọn 3 tay đập liên tiếp"),
    ("to show off their strength.", "show off", "phrasal", "phô diễn / ra oai"),
    ("make sure that doesn't happen.", "make sure", "phrasal", "đảm bảo chắc chắn"),
    ("nowhere near enough.", "nowhere near", "idiom", "còn lâu mới đủ / chẳng thấm vào đâu"),
    ("at a disadvantage with", "at a disadvantage", "collocation", "rơi vào thế bất lợi"),
    ("ball out of the park.", "out of the park", "idiom", "vượt ra khỏi sân vận động / cú đánh xuất thần"),
    ("heart won't calm down.", "calm down", "phrasal", "bình tĩnh dịu lại"),
    ("I'll just charge forward.", "charge forward", "phrasal", "lao thẳng tiến về phía trước"),
    ("created a scoring chance,", "scoring chance", "collocation", "cơ hội ghi điểm"),
    ("couldn't capitalize on it.", "capitalize on", "phrasal", "tận dụng triệt để cơ hội"),
    ("In contrast, Echizen", "In contrast", "collocation", "trái lại"),
    ("strung together hits", "strung together", "phrasal", "chắp nối liên tiếp"),
    ("giving up more hittable pitches", "giving up", "phrasal", "ném lỗi / để lộ nhiều đường bóng dễ đánh"),
    ("step up our game,", "step up our game", "idiom", "nâng tầm phong độ / thi đấu tập trung hơn"),
    ("could pull ahead in no time.", "pull ahead", "phrasal", "vươn lên dẫn trước"),
    ("pull ahead in no time.", "in no time", "idiom", "chỉ trong tích tắc"),
    ("on the verge of shouting", "on the verge of", "idiom", "suýt chút nữa / ngay bên bờ vực"),
    ("lead by example.", "lead by example", "idiom", "dẫn dắt bằng chính hành động làm gương"),
    ("you're getting shelled out there!", "getting shelled", "idiom", "bị đối thủ dập đánh tơi tả"),
    ("won't make it in time.", "make it in time", "idiom", "kịp lúc"),
    ("Are you kidding me?", "kidding me", "idiom", "đùa nhau đấy à"),
    ("our key player, is in", "key player", "collocation", "cầu thủ trụ cột chủ chốt"),
    ("through the lens of \"talent\".", "through the lens of", "idiom", "nhìn qua lăng kính của"),
    ("putting in as much effort", "putting in", "phrasal", "dốc bỏ công sức vào"),
    ("Giving up a run now", "Giving up", "phrasal", "để mất điểm"),
    ("go after the ball!", "go after", "phrasal", "đuổi theo / bám theo"),
    ("we won't make it!", "make it", "phrasal", "kịp chạm tới / làm được"),
    ("can still make it!", "make it", "phrasal", "vẫn còn kịp"),
    ("Hold them off, even", "Hold them off", "phrasal", "cầm chân / ngăn chặn họ lại"),
    ("even if it kills you!", "even if it kills you", "idiom", "dù có phải liều mạng / bằng mọi giá"),
    ("Let's start over.", "start over", "phrasal", "bắt đầu lại từ đầu"),
    ("or a torn ligament.", "torn ligament", "collocation", "rách dây chằng"),
    ("You're coming out.", "coming out", "phrasal", "phải rời sân / rút khỏi trận"),
    ("Good work out there.", "Good work", "collocation", "làm tốt lắm"),
    ("No way. It's just a jammed finger.", "No way", "idiom", "không đời nào"),
    ("just a jammed finger.", "jammed finger", "collocation", "trẹo khớp ngón tay"),
    ("Hey, give me a break.", "give me a break", "idiom", "thôi đi nào / tha cho tôi đi"),
    ("be complacent with their talent", "complacent with", "collocation", "tự mãn hài lòng với"),
    ("could pick themselves up", "pick themselves up", "phrasal", "tự vực dậy sau vấp ngã"),
    ("after facing setbacks.", "facing setbacks", "collocation", "đối mặt với thất bại trở ngại"),
    ("someone who works hard to", "works hard", "collocation", "nỗ lực khổ luyện hết mình"),
    ("overcome it and stand tall again.", "stand tall", "idiom", "hiên ngang đứng vững"),
    ("leave something behind on this field", "leave something behind", "phrasal", "bỏ lại điều gì dang dở"),
    ("and walk away again", "walk away", "phrasal", "quay lưng rời bỏ đi"),
]


def make_pattern(phrase):
    words = phrase.strip().split()
    return r'\b' + r'\s+'.join(re.escape(w) for w in words) + r'\b'


def tokenize_sentence(sentence, target_phrases, words_idx):
    sorted_phrases = sorted(target_phrases, key=lambda p: len(p['phrase']), reverse=True)
    occupied_spans = []

    for p_info in sorted_phrases:
        p_text = p_info['phrase']
        pattern = make_pattern(p_text)
        for m in re.finditer(pattern, sentence, re.IGNORECASE):
            s, e = m.span()
            if not any(s < oe and e > os for os, oe, _ in occupied_spans):
                occupied_spans.append((s, e, p_info))

    occupied_spans.sort(key=lambda x: x[0])
    tokens = []
    curr = 0

    for s, e, p_info in occupied_spans:
        if s > curr:
            pre_text = sentence[curr:s]
            pre_raw = re.findall(r"[A-Za-z0-9']+|[^\s\w]", pre_text)
            for r in pre_raw:
                is_w = bool(re.match(r'^[A-Za-z0-9]', r))
                cl = r.lower().strip("'") if is_w else ''
                w_data = words_idx.get(cl, {}) if is_w else {}
                tokens.append({
                    'text': r,
                    'clean': cl,
                    'isPhrase': False,
                    'phraseType': 'single' if is_w else 'punct',
                    'meaning': w_data.get('m', '') if is_w else '',
                    'ipa': w_data.get('i', '') if is_w else '',
                    'pos': w_data.get('p', '') if is_w else ''
                })

        tokens.append({
            'text': re.sub(r'\s+', ' ', sentence[s:e]),
            'clean': p_info['phrase'].lower(),
            'isPhrase': True,
            'phraseType': p_info.get('type', 'idiom'),
            'meaning': p_info.get('meaning', '')
        })
        curr = e

    if curr < len(sentence):
        rem_text = sentence[curr:]
        rem_raw = re.findall(r"[A-Za-z0-9']+|[^\s\w]", rem_text)
        for r in rem_raw:
            is_w = bool(re.match(r'^[A-Za-z0-9]', r))
            cl = r.lower().strip("'") if is_w else ''
            w_data = words_idx.get(cl, {}) if is_w else {}
            tokens.append({
                'text': r,
                'clean': cl,
                'isPhrase': False,
                'phraseType': 'single' if is_w else 'punct',
                'meaning': w_data.get('m', '') if is_w else '',
                'ipa': w_data.get('i', '') if is_w else '',
                'pos': w_data.get('p', '') if is_w else ''
            })

    return tokens


def main():
    print("[*] Đang tải từ điển đơn quick_words.json...")
    with open(DICT_PATH, "r", encoding="utf-8") as f:
        words_idx = json.load(f)

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Chitose Tập 22...")
    with open(PUBLIC_SUB, "r", encoding="utf-8") as f:
        sub_data = json.load(f)

    total_phrases = 0
    for idx, cue in enumerate(sub_data['en']):
        norm_text = re.sub(r'\s+', ' ', cue['text']).strip().lower()
        target_phrases = []
        for ctx, phrase, ptype, meaning in CURATED_RULES:
            if ctx.lower() in norm_text:
                target_phrases.append({"phrase": phrase, "type": ptype, "meaning": meaning})
        cue['tokens'] = tokenize_sentence(cue['text'], target_phrases, words_idx)
        total_phrases += sum(1 for t in cue['tokens'] if t.get('isPhrase'))

    for p in [PUBLIC_SUB, DATA_SUB]:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(sub_data, f, ensure_ascii=False, indent=2)

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 22!")


if __name__ == "__main__":
    main()
