import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "the-apothecary-diaries-season-3_12.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "the-apothecary-diaries-season-3_12.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Kusuriya S03E12 (Ep 60).
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("worried for a moment.", "for a moment", "idiom", "trong giây lát"),
    ("Did she run away?", "run away", "phrasal", "bỏ chạy trốn đi"),
    ("lion's nose? No way.", "No way", "idiom", "không đời nào / còn lâu nhé"),
    ("go ahead and ignore him.", "go ahead", "phrasal", "cứ tự nhiên làm đi"),
    ("me to work to death?", "work to death", "idiom", "làm việc đến kiệt sức / bán mạng"),
    ("telling me to go away?", "go away", "phrasal", "biến đi / đi chỗ khác"),
    ("Don't mention it.", "Don't mention it", "idiom", "đừng nhắc tới nữa / không có gì đâu"),
    ("make things just right.", "just right", "idiom", "vừa vặn hoàn hảo"),
    ("Being on the road to", "on the road", "idiom", "trên hành trình / trên đường đi"),
    ("told me to choose wisely.", "choose wisely", "collocation", "chọn lựa thật khôn ngoan"),
    ("Deepen ties with a", "Deepen ties", "collocation", "thắt chặt quan hệ ngoại giao"),
    ("none of my business.", "none of my business", "idiom", "chẳng phải chuyện của tôi"),
    ("Can you let go?", "let go", "phrasal", "buông tay ra"),
    ("run off if I let go,", "run off", "phrasal", "bỏ chạy biến mất"),
    ("put me in a choke hold", "choke hold", "collocation", "đòn kẹp siết cổ"),
    ("and force out the contents", "force out", "phrasal", "ép tống hết ra ngoài"),
    ("experience is the best teacher.", "experience is the best teacher", "idiom", "trải nghiệm thực tế là người thầy tốt nhất"),
    ("have the basics down,", "have the basics down", "idiom", "nắm vững những điều cơ bản"),
    ("Once you get a taste of it,", "get a taste of", "idiom", "nếm trải thử một lần"),
    ("before we took off.", "took off", "phrasal", "lên đường khởi hành"),
    ("Please back away.", "back away", "phrasal", "lùi lại phía sau"),
    ("He knows full well what", "knows full well", "collocation", "biết rõ mồn một / hiểu quá rõ"),
    ("going to play dumb, but", "play dumb", "idiom", "giả ngơ / vờ như không biết"),
    ("A safe pick, in a sense.", "in a sense", "idiom", "theo một nghĩa nào đó"),
    ("make an enemy of a certain man.", "make an enemy of", "idiom", "kết thù / biến ai thành kẻ địch"),
    ("continue this some other time.", "some other time", "idiom", "để dịp khác nói tiếp"),
    ("let them totally take control.", "take control", "collocation", "nắm hoàn toàn thế chủ động"),
    ("doesn't take a hint,", "take a hint", "idiom", "hiểu ẩn ý / tinh ý nhận ra"),
    ("successful at mind games?", "mind games", "collocation", "trò đấu trí tâm lý"),
    ("Um, mind games... I think", "mind games", "collocation", "đấu trí tâm lý"),
    ("he stays away from women.", "stays away from", "phrasal", "tránh xa / giữ khoảng cách"),
    ("multiple people at once.", "at once", "idiom", "cùng một lúc"),
    ("I can fend for myself", "fend for myself", "idiom", "tự mình xoay xở lo liệu được"),
    ("Fend for himself...", "Fend for himself", "idiom", "tự mình xoay xở được"),
    ("type to step up when", "step up", "phrasal", "đứng ra gánh vác thể hiện"),
    ("understanding of my childhood friend.", "childhood friend", "collocation", "người bạn thuở nhỏ"),
    ("More importantly, about you,", "More importantly", "collocation", "quan trọng hơn là"),
    ("When it came down to it,", "came down to it", "idiom", "đến lúc quyết định / xét cho cùng"),
    ("I would take the upper hand.", "take the upper hand", "idiom", "nắm giữ thế thượng phong"),
    ("We got into an argument", "got into an argument", "collocation", "vướng vào cuộc cãi vã"),
    ("make Master Jinshi admit defeat.", "admit defeat", "collocation", "nhận thua / thừa nhận thất bại"),
    ("I can be of service?", "of service", "collocation", "giúp ích được gì"),
    ("You're doing good. Keep at it.", "Keep at it", "phrasal", "cứ tiếp tục phát huy đi"),
    ("was the opponent empty-handed?", "empty-handed", "collocation", "tay không tấc sắt"),
    ("we were both empty-handed.", "empty-handed", "collocation", "đều dùng tay không"),
    ("never makes the first move.", "first move", "collocation", "chủ động ra đòn / mở lời trước"),
    ("intention of breaking my promise.", "breaking my promise", "collocation", "phá bỏ lời hứa"),
    ("can't bear children anymore.", "bear children", "collocation", "sinh con nối dõi"),
    ("to commit infidelity.", "commit infidelity", "collocation", "ngoại tình / phản bội"),
    ("hated the late emperor's son.", "late emperor", "collocation", "Tiên đế quá cố"),
    ("both just given birth.", "given birth", "collocation", "vừa mới sinh nở"),
    ("sad when he passed away,", "passed away", "phrasal", "qua đời"),
    ("but at the same time,", "at the same time", "collocation", "cùng lúc đó"),
    ("how he found out.", "found out", "phrasal", "phát hiện ra sự thật"),
    ("It ended up going to", "ended up", "phrasal", "rốt cuộc lại dẫn đến"),
    ("why he was thrown out.", "thrown out", "phrasal", "bị đuổi khỏi cung"),
    ("When Yue grew up,", "grew up", "phrasal", "trưởng thành"),
    ("Come to think of it, there", "Come to think of it", "idiom", "nghĩ kỹ lại thì"),
    ("dowager while you're at it?", "while you're at it", "idiom", "nhân tiện làm luôn một thể"),
    ("He ended up making the", "ended up", "phrasal", "cuối cùng lại"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Dược Sư SS3 Tập 12...")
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

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 12!")


if __name__ == "__main__":
    main()
