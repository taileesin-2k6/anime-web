import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "the-apothecary-diaries-season-3_10.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "the-apothecary-diaries-season-3_10.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Episode 10 (Ep 58).
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("meeting over a meal", "over a meal", "collocation", "trong lúc dùng bữa / bên mâm cơm"),
    ("Lahan would jump on it", "jump on it", "phrasal", "chớp lấy ngay / vồ lấy ngay cơ hội"),
    ("based on this personal description", "personal description", "collocation", "mô tả nhận dạng cá nhân"),
    ("never forgets a face", "never forgets a face", "idiom", "không bao giờ quên khuôn mặt ai"),
    ("can't tell faces apart", "tell faces apart", "phrasal", "phân biệt được khuôn mặt"),
    ("making a deal with the Shi Clan", "making a deal", "collocation", "thỏa thuận giao dịch / bắt tay làm ăn"),
    ("getting up to things", "getting up to", "phrasal", "đang lén lút bày trò / làm chuyện mờ ám"),
    ("On top of that, the White Lady", "On top of that", "idiom", "hơn thế nữa / chưa kể đến"),
    ("Not to mention that Shaoh", "Not to mention", "idiom", "chưa kể đến / huống chi là"),
    ("due to its national character", "national character", "collocation", "bản sắc / tính chất đặc thù quốc gia"),
    ("Don't give us that look", "give us that look", "idiom", "đừng nhìn chúng tôi bằng ánh mắt đó chứ"),
    ("In other words, there's an important", "In other words", "idiom", "nói cách khác"),
    ("important business deal", "business deal", "collocation", "thương vụ làm ăn"),
    ("get in return?", "in return", "idiom", "đổi lại / để đáp lại"),
    ("serve as actual proof", "serve as", "phrasal", "đóng vai trò như / được xem là"),
    ("several physical traits", "physical traits", "collocation", "những đặc điểm ngoại hình / thể chất"),
    ("get passed on from", "passed on", "phrasal", "được truyền lại / di truyền lại"),
    ("doesn't provide hard proof", "hard proof", "collocation", "bằng chứng xác thực / chứng cứ thép"),
    ("couldn't be of service", "of service", "collocation", "giúp ích được / có ích cho ai"),
    ("this brazen request", "brazen request", "collocation", "thỉnh cầu táo bạo / đường đột"),
    ("not bring that up?", "bring that up", "phrasal", "nhắc lại / khơi lại chuyện đó"),
    ("must get back to work", "get back to", "phrasal", "quay trở lại với công việc"),
    ("turning down your request", "turning down", "phrasal", "từ chối lời đề nghị"),
    ("Hey, by the way", "by the way", "idiom", "nhân tiện đây"),
    ("say it out loud", "out loud", "idiom", "nói to thành tiếng / nói toạc ra"),
    ("for his sake", "for his sake", "idiom", "vì lợi ích / giữ thể diện cho anh ấy"),
    ("Oh, right. My bad.", "My bad", "idiom", "lỗi của tôi / tôi lỡ lời"),
    ("to be public knowledge", "public knowledge", "collocation", "chuyện công khai ai cũng biết"),
    ("want to give it a try", "give it a try", "idiom", "thử một lần xem sao"),
    ("nights of passion", "nights of passion", "collocation", "những đêm mặn nồng"),
    ("For a moment, I thought", "For a moment", "idiom", "trong thoáng chốc"),
    ("a run-of-the-mill lover", "run-of-the-mill", "idiom", "tầm thường / bình thường không có gì nổi bật"),
    ("drink this in my stead", "in my stead", "idiom", "thay cho tôi / thế chỗ tôi"),
    ("strategist for nothing", "for nothing", "idiom", "không phải vô ích / chẳng phải tự nhiên mà"),
    ("ability to show consideration", "show consideration", "collocation", "thể hiện sự quan tâm chu đáo"),
    ("let him take charge of", "take charge of", "collocation", "đảm nhận / phụ trách việc"),
    ("making sure nobody", "making sure", "phrasal", "đảm bảo chắc chắn"),
    ("nobody suspicious sneaks in", "sneaks in", "phrasal", "lẻn vào"),
    ("capable of polite flattery", "polite flattery", "collocation", "lời khen xã giao khéo léo"),
    ("What a waste.", "What a waste", "idiom", "thật lãng phí / uổng phí quá"),
    ("make a scene at a banquet", "make a scene", "idiom", "làm ầm ĩ / gây náo loạn mất mặt"),
    ("looking forward to seeing", "looking forward to", "phrasal", "rất mong chờ / háo hức"),
    ("does well in dry climates", "does well", "collocation", "phát triển tốt / sinh trưởng tốt"),
    ("dry climates, so", "dry climates", "collocation", "vùng khí hậu khô hạn"),
    ("Did you run out of", "run out of", "phrasal", "dùng hết / cạn kiệt"),
    ("looking out for Lady Lishu's health", "looking out for", "phrasal", "quan tâm chăm lo cho"),
    ("bringing it out at the banquet", "bringing it out", "phrasal", "mang nó ra trình diễn / đưa ra"),
    ("I look forward to that.", "look forward to", "phrasal", "rất mong đợi điều đó"),
    ("Welcome back, my lady", "Welcome back", "collocation", "mừng tiểu thư đã trở về"),
    ("Fine feathers don't always make fine birds", "Fine feathers don't always make fine birds", "idiom", "tốt gỗ hơn tốt nước sơn / vẻ ngoài hào nhoáng chưa chắc đã quý giá"),
    ("Shut up.", "Shut up", "phrasal", "im miệng đi"),
    ("figure out she's actually a woman", "figure out", "phrasal", "nhận ra / đoán ra được"),
    ("go discuss business", "discuss business", "collocation", "bàn chuyện làm ăn"),
    ("can't make out what they're saying", "make out", "phrasal", "nghe hiểu nổi / hiểu ra được"),
    ("won't be of any help", "of any help", "collocation", "giúp ích được chút nào"),
    ("in the business deals", "business deals", "collocation", "các thương vụ làm ăn"),
    ("excuse me for a moment", "for a moment", "idiom", "trong chốc lát"),
    ("entire barrel by yourself", "by yourself", "idiom", "tự mình làm hết / một mình"),
    ("due to the race mixing there", "race mixing", "collocation", "sự giao thoa huyết thống giữa các tộc người"),
    ("if you work hard, you can", "work hard", "collocation", "nỗ lực cố gắng hết sức"),
    ("Western merchant? Yeah, right.", "Yeah, right", "idiom", "ừ, tin được mới lạ / còn lâu nhé"),
    ("truly mutually beneficial?", "mutually beneficial", "collocation", "đôi bên cùng có lợi"),
    ("an agreeable price", "agreeable price", "collocation", "mức giá chấp nhận được / hợp lý"),
    ("hard to make a profit", "make a profit", "collocation", "kiếm được lợi nhuận / có lời"),
    ("grains all the way to", "all the way", "idiom", "suốt chặng đường xa xôi"),
    ("to you without thought", "without thought", "collocation", "thiếu cân nhắc / nông nổi"),
    ("If we go by sea,", "by sea", "collocation", "bằng đường biển"),
    ("On top of that, there will be", "On top of that", "idiom", "hơn thế nữa / ngoài ra còn"),
    ("A locust plague from", "locust plague", "collocation", "nạn châu chấu hoành hành"),
    ("deal doesn't work out", "work out", "phrasal", "thành công / diễn ra suôn sẻ"),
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

    print("[*] Đang áp dụng bộ lọc toàn diện Idioms & Phrasal Verbs cho Dược Sư SS3 Tập 10...")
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
