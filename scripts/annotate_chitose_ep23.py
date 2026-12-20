import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "chitose-kun-wa-ramune-bin-no-naka_23.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "chitose-kun-wa-ramune-bin-no-naka_23.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Chitose Ep 23.
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("not moved his left hand", "for a while", "idiom", "trong một lúc lâu"),
    ("stand a chance of winning", "stand a chance", "idiom", "có cơ hội giành thắng lợi"),
    ("for the team's sake.", "for the team's sake", "idiom", "vì lợi ích của cả đội"),
    ("pass the baton to Ezaki.", "pass the baton", "idiom", "trao tiếp ngọn đuốc / chuyển giao sứ mệnh"),
    ("take on his passion", "take on", "phrasal", "gánh vác / tiếp nhận lấy"),
    ("and carry it on for him?", "carry it on", "phrasal", "tiếp tục duy trì và đưa nó đi tiếp"),
    ("Are you kidding me?", "kidding me", "idiom", "đùa nhau đấy à"),
    ("Let's sub you out.", "sub you out", "phrasal", "thay người đưa cậu ra nghỉ"),
    ("here in the first place.", "in the first place", "idiom", "ngay từ đầu"),
    ("to fight for it back then.", "fight for", "phrasal", "chiến đấu giành lấy"),
    ("blessed after all.", "after all", "idiom", "rốt cuộc thì / suy cho cùng"),
    ("walk-off home run.", "walk-off home run", "collocation", "cú home run kết thúc ấn định chiến thắng"),
    ("A head-to-head showdown?", "head-to-head showdown", "collocation", "màn quyết đấu tay đôi trực diện"),
    ("That's more like it!", "more like it", "idiom", "thế mới ra dáng chứ / đúng ý lắm"),
    ("lock onto the fastball.", "lock onto", "phrasal", "khóa chặt mục tiêu vào"),
    ("Grit your teeth.", "Grit your teeth", "idiom", "nghiến chặt răng chịu đựng quyết tâm"),
    ("Stare down your opponent.", "Stare down", "phrasal", "nhìn trừng trừng áp đảo đối thủ"),
    ("good it gave me chills.", "gave me chills", "idiom", "khiến tôi rùng mình nổi da gà"),
    ("pass the baton to you guys.", "pass the baton", "idiom", "trao tiếp ngọn đuốc tinh thần"),
    ("Just shut up and watch.", "shut up", "phrasal", "im lặng / ngậm miệng lại"),
    ("If I back down here,", "back down", "phrasal", "chùn bước / nhượng bộ rút lui"),
    ("hit this ball to the moon", "to the moon", "idiom", "bay vút lên tận trời cao"),
    ("sports girl through and through.", "through and through", "idiom", "chính hiệu / từ trong ra ngoài"),
    ("feel that vibe from him", "feel that vibe", "collocation", "cảm nhận được khí chất / rung cảm đó"),
    ("talking to me in such a flippant tone", "flippant tone", "collocation", "giọng điệu cợt nhả thiếu nghiêm túc"),
    ("worked to hone", "worked to hone", "collocation", "khổ công mài giũa rèn luyện"),
    ("get over the shock of losing,", "get over", "phrasal", "vượt qua nỗi sốc"),
    ("Before I could even get", "shock of losing", "collocation", "nỗi sốc thua cuộc"),
    ("was feeling down at the time.", "feeling down", "idiom", "tâm trạng tụt dốc buồn bã"),
    ("watched the bottom of the sixth inning with a cynical eye", "cynical eye", "collocation", "ánh mắt hoài nghi cay nghiệt"),
    ("in the blink of an eye,", "in the blink of an eye", "idiom", "chỉ trong nháy mắt"),
    ("gave off this air of", "gave off", "phrasal", "toát lên vẻ / phát ra bầu không khí"),
    ("turn this around now,", "turn this around", "phrasal", "lật ngược thế cờ"),
    ("isn't out of the question!", "out of the question", "idiom", "không phải điều bất khả thi"),
    ("holding on until the end,", "holding on", "phrasal", "kiên trì bám trụ"),
    ("getting fired up,", "fired up", "phrasal", "sục sôi khí thế nhiệt huyết"),
    ("playing with everything he's got.", "everything he's got", "idiom", "dốc toàn bộ sức lực mình có"),
    ("about to die out in my heart", "die out", "phrasal", "lụi tàn tắt ngấm"),
    ("burst into flames once more.", "burst into flames", "idiom", "bùng cháy dữ dội trở lại"),
    ("until I catch up to you.", "catch up", "phrasal", "đuổi kịp / sánh vai cùng"),
    ("Getting fired up and working hard", "fired up", "phrasal", "hừng hực khí thế"),
    ("moon in broad daylight.", "broad daylight", "collocation", "giữa ban ngày ban mặt"),
    ("I think I'm falling for him.", "falling for", "phrasal", "trót phải lòng / rung động trước ai"),
    ("that bastard out of his mind?", "out of his mind", "idiom", "mất trí / phát điên rồi à"),
    ("That batter is clearly done for.", "done for", "idiom", "tiêu đời / kiệt sức hết cơ hội rồi"),
    ("take himself out of the game.", "take himself out", "phrasal", "tự rút lui khỏi trận đấu"),
    ("isn't worth paying attention to.", "paying attention to", "collocation", "đáng để bận tâm chú ý tới"),
    ("going through his mind", "going through his mind", "idiom", "đang nghĩ ngợi trong tâm trí"),
    ("decided long ago that you'd never back down?", "back down", "phrasal", "chùn bước lùi lại"),
    ("made my heart flutter", "heart flutter", "collocation", "trái tim rung rinh xao xuyến"),
    ("Knock it out of the park!", "out of the park", "idiom", "bay vọt ra khỏi sân vận động"),
    ("Our Orihime is very strict, after all.", "after all", "idiom", "dù sao đi nữa"),
    ("I made contact, all right.", "made contact", "collocation", "chạm gậy trúng bóng"),
    ("go into extra innings.", "extra innings", "collocation", "thi đấu thêm hiệp phụ"),
    ("I'll make a run for home!", "make a run for", "idiom", "chạy nước rút lao thẳng về đích"),
    ("injured, so stay put.", "stay put", "idiom", "cứ đứng yên tại chỗ đừng nhúc nhích"),
    ("make sure you walk back.", "make sure", "phrasal", "đảm bảo chắc chắn"),
    ("I'm leaving the rest to you.", "leaving the rest to", "phrasal", "giao phó phần còn lại cho"),
    ("even if it kills me,", "even if it kills me", "idiom", "dù có phải liều mạng / bằng mọi giá"),
    ("If I didn't get fired up after", "fired up", "phrasal", "sục sôi nhiệt huyết"),
    ("Alright, bring it on!", "bring it on", "phrasal", "nhào vô đi / cứ tới đi"),
    ("finally built up some momentum.", "built up", "phrasal", "tạo dựng tích lũy được đà hưng phấn"),
    ("were moved by his passion.", "moved by", "collocation", "bị lay động chạm tới trái tim bởi"),
    ("lit a fire in your teammates' hearts.", "lit a fire", "idiom", "thắp bùng ngọn lửa nhiệt huyết"),
    ("Pave! The way! Break down!", "Break down", "phrasal", "đập tan / phá vỡ"),
    ("all the way to the top.", "all the way", "idiom", "một mạch suốt chặng đường"),
    ("angry on your behalf sooner.", "on your behalf", "idiom", "thay cho cậu / đứng về phía cậu"),
    ("pass this baton on.", "pass this baton on", "idiom", "trao tiếp ngọn đuốc này đi"),
    ("hold your head high", "hold your head high", "idiom", "ngẩng cao đầu kiêu hãnh"),
    ("I can't play dumb anymore.", "play dumb", "idiom", "giả vờ ngây ngô như không biết"),
    ("who boasted about walking me back?", "boasted about", "collocation", "khoác lác / huênh hoang về việc"),
    ("Shut up.", "Shut up", "phrasal", "im miệng đi"),
    ("guy stole all the spotlight.", "stole all the spotlight", "idiom", "chiếm trọn hết ánh hào quang nổi bật"),
    ("Good grief.", "Good grief", "idiom", "trời đất ơi / chịu thua thật"),
    ("injury didn't get worse,", "get worse", "collocation", "trở nặng / tệ hơn đi"),
    ("Saku, let's just keep going", "keep going", "phrasal", "cứ tiếp tục tiến bước"),
    ("finally come to an end.", "come to an end", "idiom", "cuối cùng cũng đi đến hồi kết"),
    ("happened up until today,", "up until today", "idiom", "cho tới tận ngày hôm nay"),
    ("to think it all over.", "think it all over", "phrasal", "suy ngẫm kỹ lại tất cả mọi chuyện"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Chitose Tập 23...")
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

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 23!")


if __name__ == "__main__":
    main()
