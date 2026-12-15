import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "blue-box-season-2_10.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "blue-box-season-2_10.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Blue Box S02E10.
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("Good for you.", "Good for you", "idiom", "chúc mừng cậu / thật tốt cho cậu"),
    ("By the way, it's your birthday", "By the way", "idiom", "nhân tiện đây"),
    ("Make sure you keep that night", "Make sure", "phrasal", "hãy nhớ chắc chắn"),
    ("keep that night free.", "keep that night free", "collocation", "giữ lịch tối hôm đó trống nhé"),
    ("never catch up to Chinatsu", "catch up", "phrasal", "đuổi kịp / sánh bằng"),
    ("had a feeling you were", "had a feeling", "idiom", "đã có linh cảm rằng"),
    ("about to come out,", "come out", "phrasal", "bước ra ngoài"),
    ("can't wait to give you", "can't wait", "idiom", "nóng lòng mong chờ"),
    ("To be honest, I was hoping", "To be honest", "idiom", "thành thật mà nói"),
    ("hoping we could go out", "go out", "phrasal", "cùng đi chơi / hẹn hò ngoài"),
    ("We'll go out some other time", "go out", "phrasal", "cùng đi chơi hẹn hò"),
    ("some other time when", "some other time", "idiom", "một dịp khác nhé"),
    ("leave her like this for once.", "for once", "idiom", "một lần ngoại lệ xem sao"),
    ("know that was a thing.", "was a thing", "idiom", "có tồn tại chuyện đó"),
    ("It's a thing here.", "a thing", "idiom", "lệ thường / chuyện có thật ở đây"),
    ("she just made it up.", "made it up", "phrasal", "tự bịa ra / sáng tác ra"),
    ("going to check on her", "check on", "phrasal", "ghé qua thăm hỏi tình hình"),
    ("baby's almost due.", "almost due", "collocation", "sắp đến ngày dự sinh"),
    ("cake on our way home.", "on our way home", "idiom", "trên đường trở về nhà"),
    ("you asked for, by the way.", "by the way", "idiom", "nhân tiện đây"),
    ("put something together if", "put something together", "phrasal", "thu xếp chuẩn bị một thứ gì đó"),
    ("I'm so over him.", "over him", "idiom", "hoàn toàn hết thích cậu ấy rồi"),
    ("arrive on schedule, you know.", "on schedule", "collocation", "đúng lịch / đúng kế hoạch"),
    ("just got a call from", "got a call", "collocation", "vừa nhận được cuộc gọi"),
    ("why don't you get changed?", "get changed", "collocation", "đi thay quần áo"),
    ("making me a home-cooked meal!", "home-cooked meal", "collocation", "bữa cơm nhà tự tay nấu"),
    ("make for a nice birthday memory.", "make for", "phrasal", "tạo nên / góp phần thành"),
    ("How can I say no?", "say no", "collocation", "từ chối / nói lời khước từ"),
    ("I look forward to your oyakodon.", "look forward to", "phrasal", "rất mong chờ"),
    ("Watch out.", "Watch out", "phrasal", "coi chừng / cẩn thận đấy"),
    ("toasted it on purpose.", "on purpose", "idiom", "cố tình / cố ý"),
    ("Go take a seat.", "take a seat", "collocation", "ra ngồi vào bàn đi"),
    ("brings together the sweetness", "brings together", "phrasal", "hòa quyện / kết nối lại với nhau"),
    ("feel like working hard for", "working hard", "collocation", "nỗ lực chăm chỉ hết mình"),
    ("want to make it to nationals.", "make it", "phrasal", "tiến vào tới giải đấu"),
    ("I'm going out with Chinatsu", "going out", "phrasal", "đang hẹn hò với"),
    ("to your future endeavors.", "future endeavors", "collocation", "những dự định và bước tiến sắp tới"),
    ("She's totally into it now.", "into it", "idiom", "quá nhập tâm / mê mẩn chuyện đó rồi"),
    ("lumping me in with them.", "lumping me in with", "phrasal", "gộp chung tôi vào một nhóm với họ"),
    ("Go ahead.", "Go ahead", "phrasal", "cứ tự nhiên / nói đi"),
    ("your girlfriend after all.", "after all", "idiom", "dù sao đi nữa / rốt cuộc thì"),
    ("just drop the honorifics", "drop the honorifics", "collocation", "bỏ kính ngữ / gọi tên thân mật"),
    ("all of a sudden.", "all of a sudden", "idiom", "bỗng nhiên / đột ngột bất thình lình"),
    ("something to work on,", "work on", "phrasal", "cần rèn luyện cải thiện thêm"),
    ("I'll do my best.", "do my best", "idiom", "sẽ cố gắng hết sức mình"),
    ("wanted to for a while now.", "for a while", "idiom", "từ khá lâu rồi"),
    ("Practice makes perfect.", "Practice makes perfect", "idiom", "có công mài sắt có ngày nên kim"),
    ("by the time I get out.", "by the time", "idiom", "vào lúc / đến khi"),
    ("time I get out.", "get out", "phrasal", "bước ra ngoài"),
    ("allowed this slice of heaven?", "slice of heaven", "idiom", "niềm hạnh phúc ngỡ như thiên đường"),
    ("After filling me up with", "filling me up", "phrasal", "làm tôi no căng bụng"),
    ("with her home cooking,", "home cooking", "collocation", "món ăn tự nấu tại nhà"),
    ("like this from time to time.", "from time to time", "idiom", "thỉnh thoảng / đôi khi"),
    ("I don't mind.", "don't mind", "collocation", "không ngại / chẳng phiền chút nào"),
    ("to make it up to you.", "make it up to", "phrasal", "đền bù lại cho ai"),
    ("did 10,000 uphill sprints!", "uphill sprints", "collocation", "những cú chạy nước rút lên dốc"),
    ("A birthday to remember.", "to remember", "collocation", "đáng nhớ khó quên"),
    ("here when I got dressed.", "got dressed", "collocation", "mặc xong quần áo"),
    ("we've closed the distance", "closed the distance", "collocation", "thu hẹp khoảng cách giữa hai người"),
    ("And focus on our goals.", "focus on", "phrasal", "tập trung vào"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Blue Box SS2 Tập 10...")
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

    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 10!")


if __name__ == "__main__":
    main()
