import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "blue-box-season-2_8.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "blue-box-season-2_8.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Systematic, line-by-line curated idioms, phrasal verbs, and collocations for Blue Box Season 2 Episode 8
AI_PHRASES_MAP = {
    2: [{"phrase": "early riser", "type": "collocation", "meaning": "người có thói quen dậy sớm"}],
    3: [{"phrase": "got up", "type": "phrasal", "meaning": "thức dậy / rời giường"}],
    5: [{"phrase": "in the best condition", "type": "collocation", "meaning": "với thể trạng / phong độ tốt nhất"}],
    8: [{"phrase": "heading to", "type": "phrasal", "meaning": "hướng về phía / đi về"}],
    12: [{"phrase": "two hours away", "type": "collocation", "meaning": "cách đây hai tiếng đường"}],
    13: [{"phrase": "run into", "type": "phrasal", "meaning": "tình cờ chạm mặt / tình cờ bắt gặp"}],
    14: [
        {"phrase": "looked it up", "type": "phrasal", "meaning": "tra cứu / tìm kiếm thông tin"},
        {"phrase": "just in case", "type": "idiom", "meaning": "để phòng hờ / phòng khi cần"}
    ],
    15: [{"phrase": "Get on", "type": "phrasal", "meaning": "bước lên xe / lên xe"}],
    17: [{"phrase": "up early", "type": "collocation", "meaning": "dậy sớm"}],
    18: [
        {"phrase": "get off", "type": "phrasal", "meaning": "thoát khỏi / bỏ dần thói quen"},
        {"phrase": "holiday mode", "type": "idiom", "meaning": "tâm lý xả hơi kỳ nghỉ"}
    ],
    20: [{"phrase": "heading back", "type": "phrasal", "meaning": "quay trở về / lên đường về"}],
    23: [{"phrase": "go fishing", "type": "collocation", "meaning": "đi câu cá"}],
    24: [
        {"phrase": "frozen over", "type": "phrasal", "meaning": "đóng băng hoàn toàn mặt nước"},
        {"phrase": "ice fishing", "type": "collocation", "meaning": "câu cá trên băng"}
    ],
    35: [{"phrase": "way too much", "type": "collocation", "meaning": "quá nhiều / lố quá mức"}],
    40: [{"phrase": "knock your socks off", "type": "idiom", "meaning": "khiến bạn trầm trồ / làm bạn kinh ngạc sửng sốt"}],
    42: [{"phrase": "made it", "type": "idiom", "meaning": "đã tới nơi / thành công rồi"}],
    46: [{"phrase": "bed of spikes", "type": "collocation", "meaning": "bãi chông nhọn / thảm gai sắc"}],
    48: [{"phrase": "kill the vibe", "type": "idiom", "meaning": "làm mất hứng / phá tan bầu không khí vui vẻ"}],
    52: [{"phrase": "gets back", "type": "phrasal", "meaning": "quay trở về"}],
    54: [{"phrase": "dying to", "type": "idiom", "meaning": "nôn nóng muốn / thèm muốn đến cháy lòng"}],
    57: [{"phrase": "ICE FISH", "type": "collocation", "meaning": "câu cá trên băng"}],
    58: [{"phrase": "catch some powder", "type": "idiom", "meaning": "trượt trên lớp tuyết xốp mịn mới rơi"}],
    59: [{"phrase": "side trip", "type": "collocation", "meaning": "chuyến đi tạt ngang / ghé ngang chỗ khác"}],
    60: [{"phrase": "Side trip", "type": "collocation", "meaning": "chuyến đi tạt ngang / ghé ngang chỗ khác"}],
    64: [{"phrase": "go on", "type": "phrasal", "meaning": "cứ đi đi / tiếp tục đi"}],
    67: [
        {"phrase": "make sure", "type": "idiom", "meaning": "chắc chắn rằng / cẩn thận"},
        {"phrase": "get hurt", "type": "collocation", "meaning": "bị thương"}
    ],
    68: [{"phrase": "won't be long", "type": "idiom", "meaning": "sẽ không lâu đâu / sẽ nhanh thôi"}],
    69: [
        {"phrase": "Talk about", "type": "idiom", "meaning": "đúng là / quả nhiên là nói về"},
        {"phrase": "work as a team", "type": "collocation", "meaning": "làm việc nhóm / phối hợp đồng đội"}
    ],
    70: [{"phrase": "after all", "type": "idiom", "meaning": "rốt cuộc thì / dẫu sao thì"}],
    74: [{"phrase": "not biting", "type": "idiom", "meaning": "cá không thèm cắn câu nữa"}],
    75: [{"phrase": "move in schools", "type": "collocation", "meaning": "bơi theo đàn / di chuyển theo bầy"}],
    76: [{"phrase": "the right spot", "type": "collocation", "meaning": "đúng vị trí / đúng chỗ thích hợp"}],
    77: [{"phrase": "head back", "type": "phrasal", "meaning": "quay trở về / đi về"}],
    83: [{"phrase": "Come back", "type": "phrasal", "meaning": "quay trở lại"}],
    87: [{"phrase": "right by", "type": "collocation", "meaning": "ngay sát cạnh bên"}],
    88: [{"phrase": "close by", "type": "idiom", "meaning": "ở gần đây / sát bên"}],
    93: [{"phrase": "waiting for", "type": "phrasal", "meaning": "đang chờ đợi"}],
    94: [{"phrase": "waiting for", "type": "phrasal", "meaning": "đang chờ đợi"}],
    99: [{"phrase": "What's wrong", "type": "idiom", "meaning": "có chuyện gì thế / sao vậy"}],
    100: [{"phrase": "heart is going to burst", "type": "idiom", "meaning": "lồng ngực như muốn vỡ òa / tim như nổ tung vì hạnh phúc"}],
    101: [{"phrase": "beating really fast", "type": "collocation", "meaning": "đập thình thịch / đập rất nhanh"}],
    102: [{"phrase": "went and said", "type": "idiom", "meaning": "lại buột miệng nói ra / lại nói"}],
    104: [{"phrase": "All this time", "type": "idiom", "meaning": "suốt bấy lâu nay / trong suốt thời gian qua"}],
    106: [{"phrase": "going out", "type": "phrasal", "meaning": "hẹn hò / yêu nhau chính thức"}],
    108: [
        {"phrase": "looked up to", "type": "phrasal", "meaning": "ngưỡng mộ / tôn kính kính trọng"},
        {"phrase": "for so long", "type": "idiom", "meaning": "suốt bao lâu nay"}
    ],
    113: [{"phrase": "getting back", "type": "phrasal", "meaning": "quay trở về"}],
    114: [{"phrase": "drive you", "type": "collocation", "meaning": "chở cháu đi bằng ô tô"}],
    115: [{"phrase": "At least", "type": "idiom", "meaning": "ít nhất là / tối thiểu"}],
    116: [{"phrase": "middle seat", "type": "collocation", "meaning": "ghế ngồi ở vị trí giữa"}],
    119: [{"phrase": "Get in", "type": "phrasal", "meaning": "bước vào xe / lên xe"}],
    121: [{"phrase": "friend of yours", "type": "idiom", "meaning": "người bạn của cháu"}],
    122: [{"phrase": "staying with", "type": "phrasal", "meaning": "ở nhờ / sống chung cùng gia đình"}],
    123: [{"phrase": "get the details", "type": "collocation", "meaning": "nắm rõ chi tiết / kể rõ ngọn ngành"}],
    124: [{"phrase": "feel like I'm floating", "type": "idiom", "meaning": "cảm thấy lâng lâng như đang bay bổng trên mây"}],
    125: [{"phrase": "dreamed it all", "type": "idiom", "meaning": "tất cả chỉ là một giấc mơ"}],
    127: [{"phrase": "For the first time in my life", "type": "idiom", "meaning": "lần đầu tiên trong cuộc đời"}],
    128: [{"phrase": "in love", "type": "idiom", "meaning": "chìm đắm trong tình yêu / yêu đương"}]
}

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
            'text': sentence[s:e],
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

def annotate_all():
    print("[*] Đang tải từ điển đơn quick_words.json...")
    with open(DICT_PATH, "r", encoding="utf-8") as f:
        words_idx = json.load(f)
        
    print("[*] Đang áp dụng bộ lọc toàn diện đầy đủ Idioms & Phrasal Verbs cho Blue Box S2 Tập 8...")
    with open(PUBLIC_SUB, "r", encoding="utf-8") as f:
        sub_data = json.load(f)
        
    total_phrases = 0
    for idx, cue in enumerate(sub_data['en']):
        target_phrases = AI_PHRASES_MAP.get(idx, [])
        cue['tokens'] = tokenize_sentence(cue['text'], target_phrases, words_idx)
        total_phrases += len(target_phrases)
        
    for p in [PUBLIC_SUB, DATA_SUB]:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(sub_data, f, ensure_ascii=False, indent=2)
            
    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 8!")

if __name__ == "__main__":
    annotate_all()
