import json
import os
import re

WORKSPACE = "/home/taileesin123/Documents/anime-web"
PUBLIC_SUB = os.path.join(WORKSPACE, "public", "subtitles", "chitose-kun-wa-ramune-bin-no-naka_21.json")
DATA_SUB = os.path.join(WORKSPACE, "data", "subtitles", "chitose-kun-wa-ramune-bin-no-naka_21.json")
DICT_PATH = os.path.join(WORKSPACE, "data", "dict", "quick_words.json")

# Exhaustive Section 7 line-by-line curated Idioms, Phrasal Verbs, and Collocations for Episode 21.
# Format: (required_context_substring, phrase, type, meaning)
CURATED_RULES = [
    ("Get off my back", "Get off my back", "idiom", "đừng có càm ràm / buông tha cho tôi đi"),
    ("taking this seriously", "taking this seriously", "collocation", "làm việc này một cách nghiêm túc"),
    ("gives you the right", "gives you the right", "idiom", "cho cậu quyền gì / lấy tư cách gì"),
    ("like it or not", "like it or not", "idiom", "dù có thích hay không / muốn hay không"),
    ("The heck?", "The heck", "idiom", "cái quái gì vậy / cái gì cơ"),
    ("couldn't do shit", "do shit", "idiom", "chẳng làm nên trò trống gì"),
    ("That very same", "very same", "collocation", "chính con người đó / y hệt như vậy"),
    ("throw yourself into", "throw yourself into", "phrasal", "lao đầu vào / dốc hết tâm sức vào"),
    ("pay off in tangible", "pay off", "phrasal", "được đền đáp xứng đáng / mang lại kết quả"),
    ("centimeters you have on me", "have on", "phrasal", "có lợi thế hơn ai (về chiều cao)"),
    ("ready-made excuse", "ready-made excuse", "collocation", "cái cớ có sẵn / lời biện minh làm sẵn"),
    ("What good is you", "What good is", "idiom", "có ích lợi gì đâu"),
    ("snapping at them", "snapping at", "phrasal", "gắt gỏng / quát tháo vào mặt ai"),
    ("holding them back", "holding them back", "phrasal", "kìm hãm / giữ chân ai lại"),
    ("fire back, you know", "fire back", "phrasal", "đáp trả lại gay gắt / phản công lại"),
    ("rest of us go through", "go through", "phrasal", "trải qua / nếm trải"),
    ("all by yourself", "all by yourself", "idiom", "hoàn toàn một mình / tự lực cánh sinh"),
    ("what was going on", "going on", "phrasal", "chuyện đang diễn ra / xảy ra"),
    ("no point talking to", "no point", "idiom", "chẳng ích gì / vô ích"),
    ("got dumped by", "dumped by", "phrasal", "bị ruồng bỏ / bị đá bởi"),
    ("Spit it out here", "Spit it out", "phrasal", "nói toẹt ra / trút hết ra ngay"),
    ("jumped off the swings", "jumped off", "phrasal", "nhảy khỏi / phóng xuống từ"),
    ("covered the exact same ground", "covered the exact same ground", "idiom", "đi hết cùng một quãng đường / chạm cùng một vạch đích"),
    ("partner in catch", "partner in catch", "collocation", "bạn cùng tập tung hứng bóng"),
    ("better off playing nice", "better off", "idiom", "tốt hơn là / khôn ngoan hơn nếu"),
    ("playing nice and practicing", "playing nice", "idiom", "chơi hòa nhã / dĩ hòa vi quý"),
    ("turn around and say", "turn around", "phrasal", "quay ngoắt lại / thản nhiên nói rằng"),
    ("strike the right balance", "strike the right balance", "idiom", "tìm ra / giữ được sự cân bằng chuẩn xác"),
    ("realistic goal and a pipe dream", "realistic goal", "collocation", "mục tiêu thực tế"),
    ("pipe dream", "pipe dream", "idiom", "giấc mơ hão huyền / viển vông"),
    ("ran away way before", "ran away", "phrasal", "bỏ chạy / trốn chạy"),
    ("got to the point you're at", "got to the point", "idiom", "chạm tới mức độ / giai đoạn đó"),
    ("talking down to you", "talking down to", "phrasal", "nói năng kẻ cả / coi thường bề trên với ai"),
    ("take the game seriously", "take the game seriously", "collocation", "coi trọng trận đấu một cách nghiêm túc"),
    ("made them take it seriously", "take it seriously", "collocation", "xem trọng việc đó một cách nghiêm túc"),
    ("hard work paying off", "paying off", "phrasal", "được đền đáp xứng đáng / sinh quả ngọt"),
    ("see for yourself", "see for yourself", "idiom", "tự mình kiểm chứng"),
    ("if nothing else", "if nothing else", "idiom", "chí ít thì / nếu không có gì khác"),
    ("lit a fire under", "lit a fire under", "idiom", "thổi bùng ngọn lửa nhiệt huyết / thúc đẩy ai hành động hăng hái"),
    ("take up the bat", "take up", "phrasal", "bắt đầu theo đuổi lại / cầm lên lại"),
    ("bring in the summer", "bring in", "phrasal", "mở ra / đón chào"),
    ("get some closure", "get some closure", "collocation", "khép lại nỗi day dứt / giải tỏa khúc mắc trong lòng"),
    ("send-off game", "send-off game", "collocation", "trận đấu chia tay / giã từ"),
    ("come back for the first-round", "come back", "phrasal", "quay trở lại"),
    ("first-round game", "first-round game", "collocation", "trận đấu vòng đầu"),
    ("help us out", "help us out", "phrasal", "giúp đỡ chúng tôi vượt qua khó khăn"),
    ("shake up the team", "shake up", "phrasal", "làm xáo trộn / gây biến động lớn"),
    ("counting on you", "counting on", "phrasal", "trông cậy / đặt niềm tin vào"),
    ("my answer my own way", "my own way", "idiom", "theo cách riêng của mình"),
    ("you guys do you", "do you", "idiom", "cứ sống đúng chất mình / làm điều mình muốn"),
    ("move past all this", "move past", "phrasal", "vượt qua / gác lại chuyện cũ"),
    ("keep the bench warm", "keep the bench warm", "idiom", "ngồi dự bị dài cổ / làm ấm băng ghế dự bị"),
    ("Lay off, jackass", "Lay off", "phrasal", "thôi ngay đi / đừng chọc ngoáy nữa"),
    ("True that", "True that", "idiom", "chuẩn không cần chỉnh / đúng là vậy"),
    ("up in your grill", "up in your grill", "idiom", "sấn sổ sát mặt / làm phiền áp sát quá mức"),
    ("get the wrong idea", "get the wrong idea", "idiom", "hiểu lầm ý"),
    ("days like these call for", "call for", "phrasal", "đòi hỏi / thích hợp nhất với"),
    ("For all we know", "For all we know", "idiom", "biết đâu chừng / theo như ta biết thì"),
    ("100 heart-to-hearts", "heart-to-hearts", "collocation", "những cuộc tâm sự chân thành cởi mở"),
    ("reach an understanding", "reach an understanding", "collocation", "đạt được sự thấu hiểu / đồng thuận"),
    ("burst of emotion", "burst of emotion", "collocation", "sự bùng nổ cảm xúc"),
    ("struck out on three pitches", "struck out", "phrasal", "bị đánh loại sau ba cú ném trượt"),
    ("one way to put it", "one way to put it", "idiom", "một cách để diễn đạt / nói vậy cũng đúng"),
    ("That'll do for practice", "That'll do", "idiom", "thế là đủ rồi"),
    ("stand a much better chance", "stand a much better chance", "idiom", "nắm chắc cơ hội thắng cao hơn nhiều"),
    ("getting past the first round", "getting past", "phrasal", "vượt qua vòng đấu"),
    ("Well said", "Well said", "idiom", "nói hay lắm / chí lý lắm"),
    ("how far off I was", "far off", "idiom", "lệch xa mục tiêu / sai lệch bao nhiêu"),
    ("Keep it up", "Keep it up", "phrasal", "tiếp tục phát huy nhé / giữ vững phong độ"),
    ("Way to go", "Way to go", "idiom", "tuyệt lắm / làm tốt lắm"),
    ("actually work out", "work out", "phrasal", "diễn ra suôn sẻ / thành công tốt đẹp"),
    ("the bare minimum", "bare minimum", "collocation", "mức tối thiểu nhất"),
    ("adapted to the wooden bat", "adapted to", "phrasal", "thích nghi với"),
    ("ball's flying off", "flying off", "phrasal", "bay vọt ra khỏi"),
    ("clank it off", "clank it off", "phrasal", "gõ cạch bật ra ngay"),
    ("ride the bat", "ride the bat", "collocation", "để bóng bám theo mặt gậy lâu hơn"),
    ("dragging his feet", "dragging his feet", "idiom", "chần chừ lề mề không chịu dứt khoát"),
    ("going through two sets", "going through", "phrasal", "tập hết / hoàn thành trọn vẹn"),
    ("cut it down to half", "cut it down", "phrasal", "cắt giảm xuống"),
    ("blowing off steam", "blowing off steam", "idiom", "xả hơi / giải tỏa cơn bực dọc căng thẳng"),
    ("Pick up balls", "Pick up", "phrasal", "nhặt lên"),
    ("get a workout in", "get a workout in", "collocation", "tranh thủ tập rèn thể lực"),
    ("trying to get me out", "get me out", "phrasal", "loại tôi khỏi lượt đánh"),
    ("with all my heart", "with all my heart", "idiom", "bằng cả trái tim / hết lòng hết dạ"),
    ("get on your belly", "get on your belly", "collocation", "nằm sấp xuống"),
    ("ended up dating", "ended up", "phrasal", "rốt cuộc lại trở thành / cuối cùng lại"),
    ("days off like this", "days off", "collocation", "những ngày nghỉ phép"),
    ("stuff ourselves with", "stuff ourselves with", "idiom", "ăn no căng bụng"),
    ("to cap it off", "cap it off", "phrasal", "khép lại trọn vẹn / chốt hạ"),
    ("go back somewhere", "go back", "phrasal", "quay trở lại"),
    ("figure it out already", "figure it out", "phrasal", "tìm ra cách / hiểu ra vấn đề"),
    ("all out of whack", "out of whack", "idiom", "rối tung / mất cân đối hoàn toàn"),
    ("It pisses me off", "pisses me off", "phrasal", "làm tôi bực phát điên"),
    ("feel the same way", "feel the same way", "collocation", "có chung cảm nhận"),
    ("two straight days", "two straight days", "collocation", "hai ngày liên tiếp"),
    ("blood blisters", "blood blisters", "collocation", "vết phồng rộp tụ máu"),
    ("right as rain", "right as rain", "idiom", "lành lặn hoàn toàn / khỏe re như chưa từng bị gì"),
    ("do you any good", "do you any good", "idiom", "mang lại lợi ích gì cho bạn"),
    ("Feel free to have", "Feel free to", "idiom", "cứ tự nhiên / đừng ngại"),
    ("silver-spoon pretty boy", "silver-spoon", "idiom", "công tử ngậm thìa vàng / nhà giàu"),
    ("pain, pain, go away", "go away", "phrasal", "biến mất đi"),
    ("ran through my mind", "ran through my mind", "idiom", "thoáng qua trong tâm trí tôi"),
    ("made the choice", "made the choice", "collocation", "đưa ra lựa chọn"),
    ("run away from it all", "run away", "phrasal", "chạy trốn khỏi"),
    ("fought through it", "fought through", "phrasal", "kiên cường chiến đấu vượt qua"),
    ("Screw it", "Screw it", "idiom", "mặc kệ nó đi"),
    ("I'll help out", "help out", "phrasal", "phụ một tay giúp đỡ"),
    ("Don't be a stranger", "Don't be a stranger", "idiom", "đừng khách sáo xa lạ thế"),
    ("gross me out", "gross me out", "phrasal", "làm tôi phát tởm / buồn nôn"),
    ("My bad for messing with", "My bad", "idiom", "lỗi của tôi"),
    ("messing with ya", "messing with", "phrasal", "gây sự / trêu chọc ai"),
    ("pick up the balls", "pick up", "phrasal", "nhặt lên"),
    ("Get in the box", "Get in", "phrasal", "bước vào vị trí"),
    ("let bygones be bygones", "let bygones be bygones", "idiom", "bỏ qua chuyện cũ / xóa bỏ hiềm khích năm xưa"),
    ("cloud hanging over", "cloud hanging over", "idiom", "đám mây u ám đè nặng / nỗi ám ảnh bao trùm"),
    ("near and dear to me", "near and dear", "idiom", "vô cùng thân thương và quý giá"),
    ("pick up the bat", "pick up", "phrasal", "cầm lên"),
    ("once more and look ahead", "once more", "idiom", "thêm một lần nữa"),
    ("look ahead to tomorrow", "look ahead to", "phrasal", "hướng về phía trước / mong đợi tương lai"),
    ("brand-new future", "brand-new", "collocation", "hoàn toàn mới mẻ"),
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
        
    print("[*] Đang áp dụng bộ lọc toàn diện đầy đủ Idioms & Phrasal Verbs cho Chitose Tập 21...")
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
            
    print(f"[+] THÀNH CÔNG! Đã gán nhãn chính xác {total_phrases} cụm Idiom, Phrasal Verb và Collocation tinh hoa cho Tập 21!")

if __name__ == "__main__":
    main()
