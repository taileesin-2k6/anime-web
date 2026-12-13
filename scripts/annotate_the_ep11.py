import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "the-apothecary-diaries-season-3_11.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "the-apothecary-diaries-season-3_11.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Kusuriya S03E11 (Ep 59).
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("tend to pile up.", "pile up", "phrasal", "chất chồng lên nhau / dồn tụ lại"),
    ("deal doesn't work out,", "work out", "phrasal", "thành công / diễn ra suôn sẻ"),
    ("figuring out a way", "figuring out", "phrasal", "tìm ra cách / giải quyết được"),
    ("settle the trade deal", "trade deal", "collocation", "thương vụ giao thương"),
    ("trigger a food shortage.", "food shortage", "collocation", "tình trạng thiếu hụt lương thực / nạn đói"),
    ("beyond my imagination.", "beyond my imagination", "idiom", "vượt quá sức tưởng tượng"),
    ("hate wracking my brain", "wracking my brain", "idiom", "vắt óc suy nghĩ nát óc"),
    ("want to deal with issues", "deal with", "phrasal", "xử lý / dính dáng giải quyết"),
    ("getting mixed up in things?", "mixed up in", "phrasal", "bị cuốn vào / vướng bận vào chuyện"),
    ("help scare off someone", "scare off", "phrasal", "dọa cho khiếp sợ tránh xa"),
    ("Come to think of it, what's", "Come to think of it", "idiom", "nghĩ kỹ lại thì"),
    ("what's the point in being", "what's the point", "idiom", "có ích lợi gì đâu / có nghĩa lý gì"),
    ("step on some toes.", "step on some toes", "idiom", "giẫm lên chân người khác / gây mếch lòng"),
    ("have that in common.", "in common", "collocation", "có điểm chung"),
    ("right man for the job.", "right man for the job", "idiom", "đúng người đúng việc"),
    ("be out of the question.", "out of the question", "idiom", "điều bất khả thi / ngoài tầm xét đến"),
    ("Suirei's insect repellent", "insect repellent", "collocation", "thuốc xua đuổi côn trùng"),
    ("must have worked well.", "worked well", "collocation", "phát huy hiệu quả tốt"),
    ("have a bad feeling.", "bad feeling", "collocation", "linh cảm chẳng lành"),
    ("By the way, I haven't", "By the way", "idiom", "nhân tiện đây"),
    ("get this over with.", "get this over with", "phrasal", "làm cho xong chuyện quách đi"),
    ("born and raised in", "born and raised", "idiom", "sinh ra và lớn lên"),
    ("in the pleasure district.", "pleasure district", "collocation", "phố hoa liễu / khu kỹ viện"),
    ("food that went cold.", "went cold", "collocation", "nguội lạnh đi"),
    ("My knees gave way.", "gave way", "phrasal", "khuỵu xuống / mất hết sức lực"),
    ("Calm down!", "Calm down", "phrasal", "bình tĩnh lại đi"),
    ("Hold it down!", "Hold it down", "phrasal", "giữ chặt / khống chế nó xuống"),
    ("I don't stand a chance.", "stand a chance", "idiom", "có cơ hội sống sót / thắng nổi"),
    ("be ripped in two!", "ripped in two", "idiom", "bị xé làm đôi"),
    ("No wonder.", "No wonder", "idiom", "chẳng trách / thảo nào"),
    ("him going easy.", "going easy", "idiom", "nương tay / chưa tung hết sức"),
    ("All of that makes sense now.", "makes sense", "idiom", "hợp lý / mọi chuyện sáng tỏ rồi"),
    ("the third wheel must not", "third wheel", "idiom", "kỳ đà cản mũi / kẻ thừa thãi thứ ba"),
    ("couldn't read the room,", "read the room", "idiom", "nhìn sắc mặt đoán bầu không khí xung quanh"),
    ("I'll take my leave now.", "take my leave", "idiom", "xin phép cáo lui"),
    ("a splinter broke off and", "broke off", "phrasal", "gãy văng ra"),
    ("Take responsibility!", "Take responsibility", "collocation", "chịu trách nhiệm đi"),
    ("we never found out...", "found out", "phrasal", "phát hiện / tìm ra sự thật"),
    ("Can you, by any chance,", "by any chance", "idiom", "liệu có cơ hội nào không / tình cờ"),
    ("actually blood-related?", "blood-related", "collocation", "cùng huyết thống ruột thịt"),
    ("couldn't figure it out during", "figure it out", "phrasal", "tìm ra câu trả lời / hiểu ra"),
    ("do a paternity test, but", "paternity test", "collocation", "xét nghiệm kiểm tra huyết thống cha con"),
    ("to make sure it doesn't", "make sure", "phrasal", "đảm bảo chắc chắn"),
    ("Okay, for good measure.", "for good measure", "idiom", "làm thêm cho chắc ăn"),
    ("your late wife had?", "late wife", "collocation", "người vợ quá cố"),
    ("The wisdom teeth furthest", "wisdom teeth", "collocation", "răng khôn"),
    ("one in ten grow up with", "grow up", "phrasal", "lớn lên / trưởng thành"),
    ("probably safe to assume that's", "safe to assume", "collocation", "có thể tạm chắc chắn rằng"),
    ("a trait passed on from", "passed on", "phrasal", "được truyền lại / di truyền lại"),
    ("A high-ranking official of", "high-ranking official", "collocation", "quan viên cấp cao"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Dược Sư SS3 Tập 11...")
    with open(PUBLIC_SUB, "r", encoding="utf-8") as f:
        sub_data = json.load(f)

    total_phrases = 0
    seen_rules = set()
    for idx, cue in enumerate(sub_data['en']):
        norm_text = re.sub(r'\s+', ' ', cue['text']).strip().lower()
        target_phrases = []
        for r_i, (ctx, phrase, ptype, meaning) in enumerate(CURATED_RULES):
            if ctx.lower() in norm_text:
                target_phrases.append({"phrase": phrase, "type": ptype, "meaning": meaning})
                seen_rules.add(r_i)
        cue['tokens'] = tokenize_sentence(cue['text'], target_phrases, words_idx)
        total_phrases += sum(1 for t in cue['tokens'] if t.get('isPhrase'))

    for p in [PUBLIC_SUB, DATA_SUB]:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(sub_data, f, ensure_ascii=False, indent=2)

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 11!")


if __name__ == "__main__":
    main()
