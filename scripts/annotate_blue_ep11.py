import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "blue-box-season-2_11.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "blue-box-season-2_11.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Blue Box S02E11.
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("I'm so over him.", "over him", "idiom", "hoàn toàn hết thích / vượt qua tình cảm rồi"),
    ("For a while there, it was", "For a while", "idiom", "có một dạo / một khoảng thời gian"),
    ("carry this while you're at it.", "while you're at it", "idiom", "nhân tiện làm luôn một thể"),
    ("I feel all grown up.", "grown up", "phrasal", "trưởng thành / khôn lớn rồi"),
    ("Pretty soon we'll be in", "Pretty soon", "idiom", "chẳng mấy chốc nữa"),
    ("You got a problem with that?", "got a problem with", "idiom", "cậu có vấn đề hay bất mãn gì à"),
    ("You better get it together, too.", "get it together", "idiom", "xốc lại tinh thần / chấn chỉnh bản thân đi"),
    ("don't ask out Chinatsu Senpai", "ask out", "phrasal", "ngỏ lời mời hẹn hò"),
    ("might beat you to it.", "beat you to it", "idiom", "hớt tay trên / làm trước mất"),
    ("I'll get through this pain.", "get through", "phrasal", "vượt qua nỗi đau / giai đoạn khó khăn"),
    ("completely give up on him now.", "give up on", "phrasal", "từ bỏ hy vọng với ai"),
    ("That's my line.", "That's my line", "idiom", "câu đó tớ mới là người phải nói chứ"),
    ("My heart's pounding.", "heart's pounding", "collocation", "tim đập thình thịch"),
    ("Would you go out with me?", "go out with", "phrasal", "hẹn hò yêu đương với"),
    ("Sorry, we didn't mean to!", "didn't mean to", "idiom", "không hề cố ý đâu"),
    ("boyfriend in a while,", "in a while", "idiom", "đã lâu rồi"),
    ("don't mind going out with him.", "going out with", "phrasal", "hẹn hò với"),
    ("Where's this coming from?", "Where's this coming from", "idiom", "chuyện này ở đâu chui ra thế / sao tự dưng vậy"),
    ("what it's like to go on dates!", "go on dates", "collocation", "đi hẹn hò"),
    ("gets your heart racing.", "heart racing", "collocation", "làm tim đập rộn ràng loạn nhịp"),
    ("you can hang out with me!", "hang out", "phrasal", "đi chơi tụ tập thư giãn"),
    ("to work on yourself!", "work on yourself", "phrasal", "tự trau dồi hoàn thiện bản thân"),
    ("I was worried for nothing.", "for nothing", "idiom", "lo lắng hão huyền / vô ích"),
    ("surpass the defending champion?", "defending champion", "collocation", "nhà đương kim vô địch"),
    ("so worked up over this?", "worked up", "phrasal", "kích động / hăng hái quá mức"),
    ("Yeah, good luck.", "good luck", "collocation", "chúc may mắn nhé"),
    ("looking out for others.", "looking out for", "phrasal", "quan tâm chăm lo cho người khác"),
    ("used to have a crush.", "have a crush", "collocation", "thầm thương trộm nhớ ai"),
    ("How did you get over her?", "get over", "phrasal", "quên đi / vượt qua tình cảm"),
    ("As time goes by,", "goes by", "phrasal", "thời gian trôi qua"),
    ("telling myself I'm over him,", "over him", "idiom", "tự nhủ mình đã quên cậu ấy rồi"),
    ("I'm doing it all wrong.", "all wrong", "idiom", "làm sai bét hết cả"),
    ("I distanced myself from you,", "distanced myself from", "collocation", "tự giữ khoảng cách với"),
    ("for as long as I can remember.", "for as long as I can remember", "idiom", "từ thuở bé tới giờ còn nhớ được"),
    ("did you get through that?", "get through", "phrasal", "vượt qua chuyện đó"),
    ("angry she got together with", "got together", "phrasal", "thành đôi / hẹn hò với nhau"),
    ("with some total stranger.", "total stranger", "collocation", "người hoàn toàn xa lạ"),
    ("to be considerate of,", "considerate of", "collocation", "ân cần chu đáo nghĩ cho ai"),
    ("once you get past that,", "get past", "phrasal", "vượt qua được rào cản đó"),
    ("to keep your distance.", "keep your distance", "collocation", "giữ khoảng cách"),
    ("to cut ties with this dummy", "cut ties with", "idiom", "cắt đứt hoàn toàn quan hệ với ai"),
    ("who goes all out for things", "goes all out", "idiom", "dốc hết sức mình / chơi hết mình"),
    ("tournament is coming up.", "coming up", "phrasal", "sắp sửa diễn ra"),
    ("why I've put up with cleaning", "put up with", "phrasal", "chịu đựng / kiên nhẫn với"),
    ("if Yusa ends up going against", "ends up", "phrasal", "rốt cuộc lại rơi vào tình huống"),
    ("ends up going against", "going against", "phrasal", "đối đầu thi đấu với"),
    ("going to root for?", "root for", "phrasal", "cổ vũ ủng hộ cho ai"),
    ("To be honest, he's probably", "To be honest", "idiom", "thành thật mà nói"),
    ("To make it to nationals,", "make it", "phrasal", "tiến vào tới giải"),
    ("painfully aware of how", "painfully aware", "collocation", "nhận thức rõ đến đau lòng"),
    ("For better or worse, he's", "For better or worse", "idiom", "dù tốt hay xấu / dầu sao đi nữa"),
    ("keeps pushing forward is his", "pushing forward", "phrasal", "tiếp tục tiến bước về phía trước"),
    ("The hare gets cocky and", "gets cocky", "idiom", "trở nên kiêu ngạo tự phụ"),
    ("world who don't slack off.", "slack off", "phrasal", "lơ là chểnh mảng"),
    ("Nope, I'm wide awake!", "wide awake", "collocation", "hoàn toàn tỉnh táo"),
    ("wanted to cheer you on.", "cheer you on", "phrasal", "cổ vũ khích lệ tinh thần cho"),
    ("hold out your hand in front", "hold out", "phrasal", "giơ tay ra"),
    ("Good luck tomorrow.", "Good luck", "collocation", "chúc may mắn nhé"),
    ("The current top prospects are", "top prospects", "collocation", "ứng cử viên sáng giá hàng đầu"),
    ("They're built different.", "built different", "idiom", "tố chất khác biệt hoàn toàn / out trình"),
    ("-Hey! -What's up?", "What's up", "idiom", "có chuyện gì thế"),
    ("Turns out, I was the only", "Turns out", "idiom", "hóa ra là"),
    ("looking forward to playing him", "looking forward to", "phrasal", "mong chờ háo hức"),
    ("really looking forward to it.", "looking forward to", "phrasal", "rất mong chờ điều đó"),
    ("On the other hand, this could", "On the other hand", "idiom", "mặt khác thì"),
    ("improve going forward.", "going forward", "idiom", "trong chặng đường sắp tới"),
    ("after you start going out.", "going out", "phrasal", "bắt đầu hẹn hò yêu đương"),
    ("have to make sure people", "make sure", "phrasal", "đảm bảo chắc chắn"),
    ("root for us without any reservations.", "root for", "phrasal", "cổ vũ ủng hộ hết mình"),
    ("without any reservations.", "without any reservations", "collocation", "không chút ngần ngại đắn đo"),
    ("going to take on Yusa", "take on", "phrasal", "đối đầu thách thức với"),
    ("someone I look up to.", "look up to", "phrasal", "ngưỡng mộ kính trọng"),
    ("always kicking my butt.", "kicking my butt", "idiom", "đánh bại tớ thảm hại"),
    ("to stand my ground.", "stand my ground", "idiom", "đứng vững lập trường / không chịu lép vế"),
    ("After all, I'm aiming to", "After all", "idiom", "rốt cuộc thì / xét cho cùng"),
    ("coming off back-to-back matches", "coming off", "phrasal", "vừa mới bước ra từ"),
    ("back-to-back matches when", "back-to-back", "idiom", "liên tiếp nối tiếp nhau"),
    ("I wouldn't dream of aiming", "wouldn't dream of", "idiom", "chẳng bao giờ dám mơ tới"),
    ("is a lucky break.", "lucky break", "idiom", "vận may bất ngờ / cơ hội trời cho"),
    ("Lucky break?", "Lucky break", "idiom", "vận may bất ngờ sao"),
    ("What good is luck like that?", "What good is", "idiom", "có ích lợi gì đâu"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Blue Box SS2 Tập 11...")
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

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 11!")


if __name__ == "__main__":
    main()
