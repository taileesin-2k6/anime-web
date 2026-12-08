import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "blue-box-season-2_9.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "blue-box-season-2_9.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Blue Box S02E09.
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("Take care.", "Take care", "idiom", "cẩn thận nhé / giữ gìn sức khỏe"),
    ("Seems like a space cadet", "space cadet", "idiom", "người đầu óc trên mây / hay lơ ngơ mơ màng"),
    ("I had no idea", "had no idea", "idiom", "hoàn toàn không ngờ tới / không hề hay biết"),
    ("So it went well.", "went well", "collocation", "diễn ra suôn sẻ / tốt đẹp"),
    ("you can read minds", "read minds", "collocation", "đọc được suy nghĩ của người khác"),
    ("Good for you.", "Good for you", "idiom", "chúc mừng cậu / thật tốt cho cậu"),
    ("Couple up with me", "Couple up", "phrasal", "bắt cặp / ghép đôi cùng nhau"),
    ("ability to bounce back", "bounce back", "phrasal", "tự vực dậy tinh thần / hồi phục nhanh chóng"),
    ("they find out about us", "find out", "phrasal", "phát hiện ra / biết được chuyện"),
    ("How dare you lay a hand on", "How dare you", "idiom", "sao dám / to gan thật"),
    ("lay a hand on Chinatsu", "lay a hand on", "idiom", "động một ngón tay vào / đụng chạm tới ai"),
    ("There is no way I'm letting", "no way", "idiom", "đừng hòng / không đời nào"),
    ("you met up with Chinatsu", "met up", "phrasal", "gặp mặt / hẹn gặp"),
    ("Did you catch a cold", "catch a cold", "collocation", "bị cảm lạnh"),
    ("happened to be nearby", "happened to", "collocation", "tình cờ / vô tình"),
    ("went to say hi.", "say hi", "collocation", "ghé qua chào hỏi"),
    ("keep it under wraps", "keep it under wraps", "idiom", "giữ kín bí mật / giấu nhẹm đi"),
    ("want to make it to nationals", "make it to", "phrasal", "giành suất tiến vào / chạm tới được"),
    ("prove I can keep up", "keep up", "phrasal", "theo kịp / đuổi kịp"),
    ("making my heart pound", "heart pound", "collocation", "tim đập thình thịch liên hồi"),
    ("Oh my goodness!", "Oh my goodness", "idiom", "ôi trời ơi"),
    ("the least we can do after", "the least we can do", "idiom", "điều tối thiểu bọn mình có thể làm"),
    ("we keep it a secret.", "keep it a secret", "collocation", "giữ bí mật chuyện này"),
    ("making a big deal out of it", "making a big deal out of", "idiom", "làm ầm ĩ lên / chuyện bé xé ra to"),
    ("so much on my plate", "on my plate", "idiom", "quá nhiều việc phải lo toan"),
    ("Don't mention it.", "Don't mention it", "idiom", "đừng khách sáo / có gì đâu"),
    ("She got up extra early", "got up", "phrasal", "thức dậy"),
    ("decide to keep it a secret", "keep it a secret", "collocation", "giữ bí mật"),
    ("had a big shake-up", "big shake-up", "collocation", "cuộc biến động / xáo trộn lớn"),
    ("I can't fall behind.", "fall behind", "phrasal", "tụt lại phía sau / thua kém"),
    ("Shut up!", "Shut up", "phrasal", "im đi"),
    ("classmate making small talk", "small talk", "collocation", "nói chuyện phiếm xã giao"),
    ("just get drawn to her", "drawn to", "phrasal", "bị thu hút hướng về phía"),
    ("everyone we're going out!", "going out", "phrasal", "đang hẹn hò yêu đương"),
    ("get back to my parents", "get back to", "phrasal", "lọt tới tai / đến tai ai"),
    ("people might find out", "find out", "phrasal", "phát hiện ra / biết chuyện"),
    ("in our control!", "in our control", "collocation", "nằm trong tầm kiểm soát"),
    ("popular with guys", "popular with", "collocation", "được con trai yêu thích / có sức hút"),
    ("goal this year is to make it to", "make it to", "phrasal", "tiến vào tới giải"),
    ("have to work out whenever", "work out", "phrasal", "tập luyện rèn thể lực"),
    ("In times like these", "In times like these", "idiom", "vào những lúc như thế này"),
    ("work on myself!", "work on myself", "phrasal", "tự rèn giũa hoàn thiện bản thân"),
    ("consumed by their new love", "consumed by", "collocation", "đắm chìm hoàn toàn vào"),
    ("Don't sneak up behind me", "sneak up", "phrasal", "lén lút áp sát / rón rén ra sau"),
    ("could've called out to me", "called out", "phrasal", "cất tiếng gọi"),
    ("do that from now on.", "from now on", "idiom", "kể từ bây giờ trở đi"),
    ("I run hot, so", "run hot", "idiom", "cơ địa thân nhiệt cao / dễ thấy nóng"),
    ("take her up on her offer", "take her up on", "phrasal", "nhận lời mời / đồng ý đề nghị"),
    ("Let's dig in.", "dig in", "phrasal", "cùng ăn nào / bắt đầu thưởng thức thôi"),
    ("When it comes down to it", "comes down to it", "idiom", "suy cho cùng / xét cho tới cùng"),
    ("Come to think of it,", "Come to think of it", "idiom", "nghĩ kỹ lại thì"),
    ("pretty much the same thing", "pretty much", "idiom", "gần như / khá tương đồng"),
    ("Are you picking on me?", "picking on", "phrasal", "bắt bẻ / trêu chọc kiếm chuyện"),
    ("I didn't mean to.", "didn't mean to", "idiom", "em không cố ý đâu"),
    ("might change my mind about", "change my mind", "idiom", "đổi ý / thay đổi quyết định"),
    ("Let's go out together!", "go out", "phrasal", "cùng đi chơi / đi ăn ngoài"),
    ("fuel me to do my best", "do my best", "idiom", "cố gắng hết sức mình"),
    ("not a big fan of grilled", "not a big fan of", "idiom", "không khoái / chẳng thích lắm"),
    ("You can take a nap.", "take a nap", "collocation", "chợp mắt ngủ một lát"),
    ("I'll wake you up when", "wake you up", "phrasal", "đánh thức chị dậy"),
    ("take you up on that, then", "take you up on", "phrasal", "xin phép nhận lời cậu nhé"),
    ("got up extra early today after all", "got up", "phrasal", "thức dậy"),
    ("extra early today after all", "after all", "idiom", "rốt cuộc / sau cùng thì"),
    ("Talk about feeling nervous.", "Talk about", "idiom", "nhắc tới mới thấy / quả thật đáng hồi hộp"),
    ("before you know it.", "before you know it", "idiom", "chớp mắt một cái / chẳng mấy chốc nữa"),
    ("By the way, I'm going to see", "By the way", "idiom", "nhân tiện đây"),
    ("See you later.", "See you later", "collocation", "gặp lại sau nhé"),
    ("smile as much as possible", "as much as possible", "idiom", "nhiều hết mức có thể"),
    ("savoring the moment!", "savoring the moment", "collocation", "tận hưởng trọn vẹn khoảnh khắc"),
    ("Even though you're going out", "going out", "phrasal", "đang hẹn hò"),
    ("precisely because you're going out", "going out", "phrasal", "đang hẹn hò"),
    ("You've got the wrong idea.", "got the wrong idea", "idiom", "cậu hiểu nhầm ý mất rồi"),
    ("now that we're going out", "going out", "phrasal", "đang hẹn hò"),
    ("we go way back,", "go way back", "idiom", "quen biết nhau từ lâu lắm rồi"),
    ("make that face before", "make that face", "collocation", "bày ra vẻ mặt đó"),
    ("You're acting sus.", "acting sus", "idiom", "cư xử đáng ngờ / lén lút khả nghi"),
    ("captain comes with responsibilities", "comes with", "phrasal", "đi kèm với"),
    ("sense of responsibility as well", "sense of responsibility", "collocation", "tinh thần trách nhiệm"),
    ("fold to that pressure", "fold to", "phrasal", "gục ngã / khuất phục trước áp lực"),
    ("Stay focused, okay?", "Stay focused", "collocation", "giữ vững sự tập trung"),
    ("tournament in a while.", "in a while", "idiom", "sau một thời gian dài"),
    ("Let's get started!", "get started", "collocation", "bắt đầu nào"),
    ("Keep it up.", "Keep it up", "phrasal", "tiếp tục phát huy nhé"),
    ("trying to one-up me", "one-up", "phrasal", "cố hơn thua / vượt mặt"),
    ("no prize on the line", "on the line", "idiom", "đang được đặt cược / làm phần thưởng"),
    ("made some big plays.", "big plays", "collocation", "những pha ghi điểm / tỏa sáng ấn tượng"),
    ("do pretty well with the ladies", "do pretty well with", "idiom", "khá được lòng / có duyên với phái nữ"),
    ("drawn to people who are doing", "drawn to", "phrasal", "bị thu hút bởi"),
    ("I changed my mind, let's race!", "changed my mind", "idiom", "đổi ý rồi"),
    ("In the end, nothing", "In the end", "idiom", "rốt cuộc / cuối cùng thì"),
    ("I fell for Natsu", "fell for", "phrasal", "phải lòng / đem lòng yêu"),
    ("she did her own thing.", "did her own thing", "idiom", "sống đúng chất riêng / làm điều mình thích"),
    ("doing my own thing too", "doing my own thing", "idiom", "tự theo đuổi con đường riêng của mình"),
    ("Don't hold her back.", "hold her back", "phrasal", "kìm hãm / cản bước cô ấy"),
    ("work on your English?", "work on", "phrasal", "rèn luyện / trau dồi thêm"),
    ("By the way,", "By the way", "idiom", "nhân tiện đây"),
    ("Make sure you keep that night", "Make sure", "phrasal", "hãy nhớ chắc chắn"),
    ("keep that night free.", "keep that night free", "collocation", "giữ lịch tối hôm đó trống nhé"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Blue Box SS2 Tập 9...")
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

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 9!")


if __name__ == "__main__":
    main()
