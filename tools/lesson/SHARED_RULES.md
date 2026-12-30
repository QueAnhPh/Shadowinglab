# SpeakBack – quy tắc chung cho mọi lớp

File này là **nguồn chung** cho mọi project / lịch tự động soạn bài trên SpeakBack (lớp Đức, lớp Vân Anh, lớp sau này). Đọc file này trước khi soạn bài tập, flashcard hay sửa web. Có thay đổi dùng chung thì sửa ở đây (kèm 1 dòng ở mục Nhật ký thay đổi), không chép qua lại giữa các project. Repo công khai: không ghi họ tên đầy đủ, email, lỗi của HS, ghi chú nội bộ.

## 0. Context lớp khi phiên không có Projects (từ 14/11/2026)

- Cách chuẩn: lịch tự động chạy **trong project có gắn repo** (thấy file project và push được). Phiên không có tool Projects thì dùng **bản dự phòng trên Google Drive**: thư mục `Claude Context – Vân Anh` và `Claude Context – Đức`, cấu trúc giống `claude/` của project (id + cách đọc / ghi: `CLAUDE.md` ở gốc repo).
- **Phiên không có Projects:** đọc / ghi `claude/...` trên Drive theo `CLAUDE.md`.

## 1. Flashcard (`decks` trong `data/lessons.json`)

- **Bộ theo topic Speaking của tuần dạy:** `title` = topic Speaking của buổi (vd. *Studies & School life*), không theo phần phát âm hay Listening. Gói bài tập tuần gắn `"deck"` = bộ của topic Speaking vừa dạy; buổi chỉ có Listening (không dạy Speaking) thì gói tuần dùng lại bộ của topic Speaking gần nhất, không tạo bộ mới.
- Mỗi buổi 1 bộ (`dt<N>` Đức, `va<N>` Vân Anh…), từ bảng vocab + Alternatives của buổi. Bài tập của buổi có `"deck": "<id>"`; web hỏi HS ôn flashcard trước khi vào bài. Bộ mở khi có bài cùng `session` đã mở với HS.
- **Gộp nhóm (từ 7/11/2026, nhắc lại 12/11/2026) — bắt buộc, để HS học cả cụm và so sánh các từ gần nghĩa:** 1 thẻ = 1 từ chính trong bảng Vocab + các từ / cụm **cùng nghĩa hoặc cùng họ** của nó: **synonym · collocation · phrasal verb · idiom**, giống 1 dòng bảng Alternatives (vd. *recipe · follow a recipe · a family recipe · try out · a recipe for disaster*). Web xếp hàng theo Vocab / Phrasal verb / Collocation / Idiom. Tối đa 8 từ, ≤ 3 từ mỗi loại (to hơn thì tách nhóm). Mỗi nhóm có 1 dòng **lưu ý** chung **so sánh** các từ trong thẻ: khác nhau ở đâu, Anh – Mỹ, thân mật / trang trọng, đếm được, giới từ.
  - **Không** tách mỗi collocation / phrasal verb thành 1 thẻ riêng. Từ cốt lõi (nhóm A, 12 từ) mỗi thẻ nên **≥ 3 từ**; nhóm B–D (hoạt động, nơi chốn, từ đời sống) có thể 1–2 từ khi không có từ cùng nghĩa.
  - **Cả bộ ≈ số từ bảng Vocab của buổi (~44–46 thẻ)**, mẫu: `decks/dt3.txt`, `decks/dt4.txt`. `make_deck.py` báo lỗi khi bộ > 55 thẻ hoặc số thẻ > 75 % số từ (= chưa gom), cảnh báo thẻ cốt lõi chỉ có 1 từ.
  - Từ chỉ gần nghĩa nhưng **ngược nghĩa / khác nghĩa** thì không gộp; nghĩa tiếng Việt của các thẻ không trùng nhau.
- **Mục trong bộ chia theo topic (từ 18/11/2026, mọi lớp):** mỗi `@mục` = 1 mảng nhỏ của topic giáo án tuần đó, đặt tên `English · tiếng Việt` (vd. Transport: *Getting around · Phương tiện đi lại* · *Traffic & commuting · Kẹt xe, đi làm* · *My neighborhood & hometown · Nơi mình sống* · *Places in town · Nơi chốn trong thành phố*), 3–6 mục / bộ. **Không** đặt mục theo nhóm A–D của bảng Vocab hay "Alternatives": từ nhóm D (đi làm), C (Listening), Alternatives xếp vào mảng topic hợp nghĩa. Mục hiện thành nhãn trên thẻ; `make_deck.py` cảnh báo mục kiểu A–D.
- `type` chỉ 4 giá trị **Vocab · Phrasal verb · Collocation · Idiom** (Noun/Verb/Adjective → Vocab, Noun phrase → Collocation). Band: 3–3.5 · 4–5 · 5.5–6.5 · 7–8 · 8.5–9 (8.5–9 tự có ⚠). IPA Mỹ, nhấn âm, grammar, câu ví dụ đúng bối cảnh HS. **Nghĩa không trùng** giữa các thẻ (lựa chọn đoán nghĩa lấy từ thẻ khác).
- File thẻ `tools/lesson/decks/<id>.txt` (mẫu `decks/dt1.txt`):
  ```
  #id=dt3
  #title=Travel & Vacations
  #session=3
  @Planning a trip · Lên kế hoạch
  = kỳ nghỉ, đi nghỉ | vacation (Mỹ) = holiday (Anh) · go on vacation, không nói go to vacation
  vacation|Vocab|/veɪˈkeɪʃn/|va-CA-tion|3–3.5|go on / be on + vacation|The people in the picture are on vacation.
  getaway|Vocab|/ˈɡetəweɪ/|GET-a-way|5.5–6.5|a weekend getaway|We planned a weekend getaway to Da Lat.
  ```
  (dòng 8 cột `w|type|ipa|stress|band|mean|grammar|ex` = thẻ 1 từ, vẫn dùng được)
- Ghép vào web + kiểm tra: `python3 tools/lesson/make_deck.py tools/lesson/decks/<id>.txt data/lessons.json --for <hs,…> [--link <lessonId,…>]` (báo lỗi cột, type, band, nhóm quá 8 từ, nghĩa trùng; thay bộ cùng id).
- Bộ cũ dạng phẳng (mỗi thẻ 1 từ, có `w` ở ngoài) web vẫn hiện được; khi rảnh thì gộp lại theo cách trên.
- **🧠 Nhớ lại (từ 10/11/2026, mọi lớp):** chế độ ôn chính, theo nguyên tắc **retrieval** (tự nhớ ra thay vì nhìn lại) + **spacing** (giãn cách) + **interleaving** (trộn bộ cũ). HS thấy **nghĩa + câu ví dụ có chỗ trống** → gõ từ; bí thì gợi ý kiểu **Hangman** (ô chữ theo số chữ cái, đoán từng chữ, 6 tim; 💡 mở 1 chữ, chữ đầu trước; 🔊 nghe từ; 🏳 chịu). Không gợi ý → hộp +1; ≤ 2 gợi ý/lần sai → giữ hộp; nhiều hơn / chịu → về hộp 1 và hỏi lại sau 4 thẻ. Hộp 1–6 = hỏi lại sau 1 · 2 · 4 · 7 · 14 · 30 ngày. Mỗi lượt "hôm nay" = ≤ 20 thẻ đến hạn (mọi bộ đã mở) + ≤ 8 thẻ mới (bộ mới nhất), xáo trộn. Thẻ nhóm: gõ từ nào trong nhóm cũng đúng; hộp < 3 hỏi từ chính (`items[0]`), hộp ≥ 3 hỏi ngẫu nhiên từ trong nhóm. Lưu `localStorage sr:<hs>` + Firestore `users/{uid}.sr` (+ `srlog` theo ngày).
  - **Soạn thẻ để Nhớ lại chạy tốt:** từ đầu nhóm (`items[0]`) = từ dễ, hay dùng nhất; **câu ví dụ phải chứa đúng từ / cụm** (được chia -s/-ed/-ing) để web đục lỗ; nghĩa tiếng Việt đủ rõ để nhớ ra từ, không chỉ 1 chữ chung chung.
  - Web tự nhắc trước bài tập khi có ≥ 5 thẻ đến hạn (1 lần/ngày); không cần soạn bài riêng.
- **🧩 Crossword trên web (từ 3/12/2026, mọi lớp):** tự có, không cần soạn. Ôn xong 🧠 Nhớ lại (nút cuối màn kết quả) hoặc nút 🧩 Crossword ở trang Flashcard → `#fcx` (mọi bộ đã mở) / `#fcx-<deckId>` (1 bộ). Mỗi ván bốc **ngẫu nhiên** ≤ 8 thẻ, lấy **từ chính** (`items[0]`, 3–13 chữ cái, câu ví dụ đục lỗ được, ưu tiên câu ≤ 12 từ); gợi ý = nghĩa thẻ + câu ví dụ có chỗ trống + **từ loại** (`pos`: noun · verb · adj. · adv. · n. phr. · v. phr. · adj. phr. · phr. v. · idm.; `pos_tag.py` gắn bằng spaCy, `make_deck.py` tự gọi khi có spaCy; chưa có thì hiện loại thẻ) + **hình** của thẻ (`pic`, nếu có); nút Xem đáp án, Kiểm tra, Xem hết, 🔁 Ván mới. Khác ô chữ slide 3 (mục 6: 8 từ chọn sẵn, có hình, không qua SpeakBack).
- **Hình thẻ (`pic`, từ 3/12/2026, mọi lớp):** dùng đúng hình thẻ từ trong PPT giáo án của buổi đó (cùng hình HS thấy trên lớp). Khi đẩy bộ thẻ `dt<N>` / `va<N>` lên web: tải `Session N_Speaking.pptx` từ Drive → `python3 tools/lesson/fc_pics.py data/lessons.json --pptx "Session N_Speaking.pptx" --decks <id>` → hình vào `media/fc/`, thẻ có `"pic"`. Thẻ không có hình trong PPT thì để trống (buổi 1–3 chỉ có PDF nên gần như không có hình).
- **🎮 Game đồng nghĩa:** tự có cho mọi bộ có nhóm ≥ 2 từ (cuối phần flashcard + nút dưới mỗi bộ). Mỗi câu hiện 1 từ, ẩn các từ còn lại; SpeakBack đưa ngẫu nhiên 3–4 từ, HS chọn tất cả từ cùng nghĩa; 10 câu / lượt, lưu kỷ lục.

## 2. Bài nói (thẻ tự trả lời `free: true`, máy chấm khi HS bấm 📤)

- Ghi chú theo Part: Part 1 **A.R.E. + Feeling** (ô A / R / E / F) · Part 3 A.R.E.A. (A1 / R / E / A2) · Part 2 **không có ô ghi chú** (xem dưới).
- `demo` (Part 1, 3) = câu hỏi KHÁC cùng dạng + notes chỉ là từ khóa; không đưa bài mẫu trả lời câu hỏi thật.
- `guide: [HTML ngắn]` (tuỳ chọn, chỉ Part 1, 3) = khung 🧭 phân tích câu hỏi từng bước, cho HS cần hỗ trợ nhiều.
- **Part 2 (giáo viên chốt 23/12/2026, mọi lớp, cả web lẫn giáo án): HS tự tư duy trên giấy rồi nói.** Chỉ đưa đúng 3 thứ: **cue card + bộ từ vựng đã học liên quan đề + 1 ô điền thì**. **Không** đưa: phân tích đề, câu hỏi gợi ý, khung câu theo từng gợi ý, keyword / mind map mẫu, ô S · T · A · R · F.
  - Thẻ web: `{"free": true, "part": "Part 2", "label", "q", "cue": [3–4 gợi ý], "explain", "hint", "vocab": […], "tense": {…}}`; **không** soạn `guide`, `demo`, `star`.
  - `vocab`: 10–15 từ **đã học** hợp với đề, đủ 4 loại (Vocab · Phrasal verb · Collocation · Idiom). Ghi đúng từ trong flashcard của HS đó (web tự lấy loại, band, nghĩa; ưu tiên bộ của buổi, thêm bộ cũ hợp đề); từ **không đứng đầu** thẻ nhóm phải ghi nghĩa riêng `"từ = nghĩa"` (nghĩa của thẻ chỉ đúng cho từ đầu); từ chưa có trong flashcard ghi `"từ|loại|band|nghĩa"`. Không ghi keyword của câu trả lời.
  - `tense`: `{"ans": ["past" | "present" | "perfect" | "future"], "also": [thì viết thêm vẫn tính đúng], "why": "HTML ngắn: từ nào trong đề cho biết thì"}`. HS điền tên thì (Anh / Việt, không dấu cũng được) → bấm Kiểm tra; sai lần 1 web nhắc đọc lại đề, sai lần 2 mới hiện đáp án + `why`.
  - `hint` = 5–6 từ chính trong `vocab` (chỉ máy chấm đọc, HS không thấy).
  - **PPT:** 1 slide / cue card = đề (trái) · ô *Which tense does this card want?* để trống (dưới đề) · *Words you have learned* chia 4 loại, có band (phải) · thanh *1:00 think on paper → talk*. Đáp án thì + câu hỏi khi HS bí chỉ ở speaker notes. Slide bài mẫu đặt **sau** slide HS nói; không slide mind map / note mẫu. Khung chung của Part (STAR + F, khung tả người / vật / nơi chốn) vẫn dạy ở slide riêng trước cue card.
  - **Word HS:** mỗi cue card = đề → bảng *Từ vựng đã học* → ô *Đề này muốn nói bằng thì nào?* → ô *Nháp* trống; không ghi sẵn thì. Bài mẫu gom về cuối phần Speaking, tiêu đề *đọc sau khi đã tự nói*.
- **Shadowing = listen & repeat** (nghe từng câu mẫu rồi nói lại, kể cả hội thoại theo vai `roles`): luôn là bài **Speaking** (`skill: "Speaking"`, title bắt đầu bằng *Shadowing –*), không xếp vào Listening. Bài Listening chỉ gồm bài nghe làm đề (`type: "gap"`) và nghe chép (`dictation`).
- Máy chấm: 3 lần/câu, 15 lần/tuần/HS. Không cần lên lịch chấm tay; chỉ chấm tay khi hết lượt (skill `speakback-grading`).

## 3. Bài nghe (`type: "gap"`)

- Đề tự viết theo format IELTS thật; không chép audio / script sách. Tốc độ thật: Part 1 130–145 · Part 2 140–150 · Part 3 145–160 · Part 4 150–165 từ/phút.
- `rows` bọc từ khóa câu hỏi bằng `[[...]]`, ô trống `{n}`. **Table completion:** dòng bắt đầu bằng `|` = 1 hàng bảng (`| cột 1 | cột 2 |`), hàng `|` đầu tiên của khối = tiêu đề cột (mẫu `dt-w20261231-duc-mon`). `qs[n]`: `ans` (mọi cách viết), `form` = [dạng từ đúng, dạng gây nhiễu], `why` = **giải thích đáp án theo tư duy** (từ khóa → người nói nói lại bằng từ gì → vì sao loại bẫy), `hint` (tuỳ chọn) = gợi ý hiện dưới ô trước khi nghe, không lộ đáp án.
- `transcript`: mỗi lượt `{"sp", "t", "at": giây bắt đầu trong audio, "q": số câu}`; trong `t` khúc đáp án `**...**`, từ khóa / paraphrase / từ báo đổi ý `[[...]]`. Sau khi nộp web chạy transcript theo audio (dòng đang nói sáng lên, nhãn Câu N, bấm dòng để nghe lại) + nghe lại 0.75×.
- `strategy` dạy **linear thinking**: câu hỏi theo thứ tự audio, bám từ khóa câu kế tiếp, lỡ câu nào thì bỏ đi tiếp.
- `slowFirst: true` (tuỳ chọn) = cho nghe chậm 0.75× 1 lần để làm quen trước lượt làm thật.
- **Phân tích đáp án (bắt buộc, từ 9/11/2026):** không chỉ đưa đáp án. Mỗi câu có `kw` = `[[từ khóa trong đề, loại từ (N / V / Adj / Adv…), từ audio dùng thay]]` (web hiện 🔑 *từ đề* ⇄ **synonym / paraphrase**) và `why` = **mảng các bước** linear thinking (đọc đề / simplify → tín hiệu logic, từ điều kiện → bẫy bị loại → chốt). Trong `rows` và `transcript`, tô `[[...]]` các **danh từ, động từ, tính từ chính** của câu hỏi và từ đồng nghĩa trong audio, cả từ báo đổi ý / bẫy. `why` được dùng `<i>`, `<b>`.
- **Trắc nghiệm A/B/C (MCQ, từ 9/11/2026):** cùng `type: "gap"`; dòng trong `rows` dạng `"{11} câu hỏi có [[từ khóa]]"`; `qs[n]` = `{opts: {A, B, C}, ans: ["B"], kw, why, optWhy: {A: "vì sao loại", B: "vì sao chọn", C: …}}`, không có `form`. `instructions`: *Choose the correct letter, A, B or C.* Khi nghe HS đánh dấu từng phương án ✓ / ✗ / ? (giống worksheet Linearthinking). Viết script sao cho audio nhắc **cả 3 phương án**, 2 phương án bị loại bằng 1 trong 6 loại bẫy (nhắc rồi phủ định · đúng một phần · có thật nhưng không trả lời câu hỏi · nhượng bộ → đổi ý · bẫy từ · xưa – nay).

- **Audio tự làm (từ 28/11/2026, mọi lớp, mọi skill):** `listening_tts.py`. **Chỉ giọng Mỹ hạng cao** của Kokoro: nữ `af_heart` 3 · `af_bella` 2 · `af_nicole` 6; nam `am_michael` 16 · `am_fenrir` 14 · `am_puck` 18; người dẫn `af_sarah` 9. Cấm giọng Anh và giọng Mỹ hạng thấp (`am_adam` 11, `am_liam` 15, `af_jessica` 4…). **Giọng giữ speed ≥ 0.9** (bóp chậm hơn là méo, nghe "ghê"); đạt tốc độ chuẩn Part (130–140 · 140–146 · 145–152 · 150–158 từ/phút) bằng **khoảng nghỉ giữa câu / lượt** (script tự tính). Chạy `lexfix.py` trước; tên riêng thiếu thì thêm vào lexicon; Whisper nghe lại mọi đáp án.
- **Test / midterm / final:** Listening đủ **4 Part · 40 câu**, audio **≈ 30 phút** (đọc đề 60" đầu Part và giữa Part, kiểm tra 30" cuối Part, `PAUSE|FINAL` kéo khoảng kiểm tra cuối cho đủ `TOTAL=1800`) + **10 phút chép đáp án** giáo viên bấm giờ. Mỗi Part ≈ 4–5 phút lời thoại. Đề HS + Answer Sheet 40 câu; bản GV có đáp án, bẫy, quy đổi band /40, transcript tô màu.

## 4. Mở bài theo ngày

- `opens: "YYYY-MM-DD"` = ngày làm; trước ngày đó HS không thấy bài (giáo viên thấy hết). `opensAt: "HH:MM"` (tuỳ chọn) = giờ mở trong ngày (vd. bài tối sau buổi học).
- **Gói bài tập theo ngày, hạn nộp = buổi học kế tiếp (mọi lớp, từ 9/11/2026):** mỗi gói tuần bắt đầu **sau buổi học** (bài đầu có `opensAt` = giờ tan học) và kết thúc **trước buổi học tuần sau**. Mục `homework` của gói có `deadline` = ngày buổi học kế tiếp + `deadlineAt` = **giờ bắt đầu buổi đó** (Vân Anh: Thứ Bảy `"16:50"` · Đức: Thứ Năm `"15:30"`). Web hiện *Deadline …, 16:50 (trước buổi học)*, qua giờ đó thì báo quá hạn.
- Dải **"Tuần này"** trên trang HS chạy theo chu kỳ bài tập (từ bài đầu tiên tới buổi học kế tiếp, ngày học có 📚), không theo Thứ Hai → Chủ nhật. Chủ nhật nghỉ: không đặt bài nào `opens` Chủ nhật.
- **Bài chỉ ôn flashcard (ngày có buổi học, từ 3/12/2026):** `{"id", "session", "topic", "deck": "<id bộ>", "for", "opens", "opensAt", "type": "deck", "skill": "Speaking", "title": "Ôn flashcard · <Topic>", "subtitle"}`, không có `sentences`, **không** đưa vào `lessons` của homework. Web hiện trang lối vào 🃏 Học bộ thẻ · 🎮 Game đồng nghĩa · 🧩 Crossword · 🧠 Nhớ lại; HS bấm 1 lối là tính đã xong. Bài này mở đúng giờ (`opensAt`) nên bộ thẻ cùng `session` mở theo.
- **Tiêu đề bài (`title`) chỉ ghi nội dung** (vd. *Part 1 – Study habits*, *Nghe Part 2 – Careers Fair (multiple choice)*), không ghi thứ / ngày: web tự hiện nhãn ngày `T2 9/11` từ `opens`, xếp bài theo ngày trong thư mục tuần, tách **✅ Đã làm** riêng (cả trang HS và màn giáo viên).
- Bài nghe tính **xong khi đã nộp** (điểm đúng / sai ghi riêng); chỉ bài **chưa xong** mới báo qua hạn.
- Tuần học dạng gì thì gói bài tập có dạng đó (Speaking: Part vừa dạy · Listening: dạng bài vừa đào sâu); được thêm, không được thiếu. Lịch từng ngày của mỗi lớp ghi ở project / lịch soạn đề của lớp đó.

## 5. Dữ liệu và đẩy lên

- `data/lessons.json` là nguồn duy nhất: chỉ thêm/thay mục theo id, giữ `indent=1`, `ensure_ascii=False`. `git pull --rebase` trước khi commit; kiểm tra bằng Playwright trước khi push.

## 6. Crossword ôn từ cũ đầu buổi (từ 3/12/2026, mọi lớp)

- **Thay slide "Quiz nhớ lại 8 từ"** (slide 3, Warm-up 5'). Không dùng SpeakBack: **mọi lớp: mỗi buổi 1 artifact MỚI** (từ 23/12/2026), title `Crossword · Session N` (Đức) / `Crossword · Vân Anh · Session N`, **không** publish đè artifact buổi cũ (đè thì PPT buổi trước mở ra ô chữ buổi sau); link mới gắn vào slide 3 của đúng buổi đó. Đã có, **Đức:** Buổi 7 `N1GHpo3QZm9aaXzXgLC4v7` · Buổi 8 `93dtwaxjNJ4CkMxXD1NPg1` · Buổi 9 `8beKzF8bkCq59b2FgHNYcj` · Buổi 10 `GeViY3JmZPkrTnzDnj2x6W`. **Vân Anh:** Buổi 6 `EhfHxmAAUZkCgX2QuPAExU` · Buổi 7 `2ZWCbm8s8oD8Wjuabcj161` · Buổi 8 `9NuUo8mwWBKkdsKwgwAckK` · Buổi 9 `ALhettXBhBDu5wmtn83UEj` (link `https://claude.ai/artifact/<mã>`). Khung 16:9 vừa 1 slide.
- **Tối đa 8 từ, chỉ từ / cụm thông dụng, dễ dùng khi nói** (bỏ từ hẹp, sách vở, idiom hiếm). Lấy từ 2 buổi có giáo án gần nhất (ưu tiên nhóm A + cụm đã dạy); trộn Vocab · Phrasal verb · Idiom (≥ 1 phrasal verb, ≤ 2 idiom).
- **Gợi ý mỗi từ:** hình (thẻ từ trong PPT cũ) · loại thẻ + **từ loại tiếng Anh, > 4 chữ thì viết tắt** (noun · verb · adj. · adv. · n. phr. · v. phr. · adj. phr. · phr. v. · idm.) · band · định nghĩa tiếng Anh (không chứa đáp án) · nghĩa Việt · **1 câu ví dụ ngắn ≤ 12 từ**, game tự che đúng từ đó.
- **Trên lớp:** mở game = chọn sẵn **từ số 1**; HS đọc gợi ý (hình + từ loại + tiếng Anh + nghĩa Việt + câu ví dụ) rồi **tự đánh vần** → GV gõ vào ô → **Check**; hoặc **Show answer** cho số đó. ◀ ▶ / chip số để đổi từ.
- **Dựng:** file từ `tools/lesson/crossword/<id>.txt` (mẫu `dt7.txt`, 7 cột: cụm | loại | band | từ loại | gợi ý tiếng Anh | nghĩa Việt | câu ví dụ) → `python3 tools/lesson/crossword.py tools/lesson/crossword/<id>.txt --pptx "<PPT buổi cũ 1>" "<PPT buổi cũ 2>" --out Crossword.html --shot crossword.png` (template `crossword/template.html`, hình = đúng hình thẻ từ trong PPT cũ, báo lỗi khi gợi ý lộ đáp án / không đủ 5–8 từ / thiếu hình) → publish `Crossword.html` (as `index.html`): tạo artifact mới (không truyền `slug`). Phiên không có tool artifact: gửi `Crossword.html` cho giáo viên + ghi trong báo cáo.
- **Slide 3 PPT:** ảnh `crossword.png` phủ kín slide + nút xanh *► Click to play* (x 60, y 650, 240 × 46 px, chữ trắng, link gắn ở shape, không gắn ở run chữ), ảnh và nút đều link tới artifact của buổi đó. Notes: cách chơi + đáp án theo số (có nhấn âm) + "mất mạng thì GV đọc gợi ý trên hình". Agenda ghi *Crossword 8 từ cũ*.

## Nhật ký thay đổi

| Ngày | Thay đổi |
| --- | --- |
| 3/12/2026 | Vân Anh học S&L Thứ Bảy 16:50–18:50: `deadlineAt` gói tuần `"16:50"`, gói Thứ Bảy (18:50, chỉ ôn flashcard) → Thứ Sáu; Đức Thứ Năm (17:00, chỉ ôn flashcard) → Thứ Tư; Chủ nhật nghỉ (mục 4) |
| 3/12/2026 | Bài chỉ ôn flashcard `type: "deck"` cho ngày có buổi học (không nộp, không tính homework), mục 4 |
| 3/12/2026 | Flashcard có `pos` (từ loại tiếng Anh viết tắt) + `pic` (hình từ PPT, `fc_pics.py`). 🧩 Crossword trên web sau Nhớ lại: từ ngẫu nhiên trong flashcard (mục 1). Crossword ôn ≤ 8 từ cũ đầu buổi thay quiz nhớ lại trên slide 3: artifact cố định mỗi lớp, không qua SpeakBack (mục 6): `crossword.html`, `tools/lesson/crossword.py`, dữ liệu `data/crossword/` |
| 14/11/2026 | Lịch tự động chạy trong project có gắn repo; phiên không có Projects dùng bản dự phòng `claude/...` trên Google Drive theo `CLAUDE.md` (mục 0) |
| 18/11/2026 | Flashcard: mục trong bộ chia theo mảng của topic tuần đó (`English · tiếng Việt`), bỏ mục A–D / Alternatives; đã chia lại dt1, dt3, dt4, dt5, va1, va3 (nội dung thẻ, tiến độ ôn giữ nguyên) |
| 12/11/2026 | Flashcard: nhắc lại quy tắc gom nhóm (1 thẻ = 1 từ bảng Vocab + synonym / collocation / phrasal verb / idiom, lưu ý so sánh; bộ ≈ 44–46 thẻ); `make_deck.py` báo lỗi bộ chưa gom; `dt4` gom lại 85 → 46 thẻ |
| 10/11/2026 | Flashcard 🧠 Nhớ lại: nghĩa + câu đục lỗ → gõ từ, gợi ý kiểu Hangman, lặp giãn cách 1–30 ngày, trộn từ các bộ cũ; nhắc trước bài khi ≥ 5 thẻ đến hạn |
| 9/11/2026 | Màn giáo viên + trang HS: xếp theo tuần → ngày (nhãn `T2 9/11`), tách ✅ Đã làm; tiêu đề không ghi thứ; bài nghe nộp rồi là xong, chỉ bài chưa xong mới báo qua hạn |
| 9/11/2026 | Gói bài tập theo ngày, hạn nộp = buổi học kế tiếp (`deadlineAt` = giờ vào học); dải "Tuần này" theo chu kỳ bài tập; tuần học dạng gì thì bài tập có dạng đó |
| 9/11/2026 | Bài nghe: `kw` (🔑 từ khóa ⇄ synonym), `why` dạng các bước, MCQ A/B/C (`opts`, `optWhy`, đánh dấu ✓/✗/?) · Ghi âm: báo khi micro không thu được tiếng, Android Web Speech rỗng thì nghe lại bản ghi bằng Whisper |
| 7/11/2026 | Flashcard gộp nhóm đồng nghĩa + 🎮 Game đồng nghĩa; `make_deck.py` đọc định dạng `= nghĩa \| lưu ý` |
| 7/11/2026 | Flashcard theo topic Speaking của tuần dạy; gói tuần gắn `deck` của topic đó · gộp lại `va1` theo nhóm (`decks/va1.txt`) |
| 7/11/2026 | Part 1 thêm F (Feeling), Part 2 `star`, `guide`; bài nghe `hint`, `why`, `at` / `q` (transcript chạy), `slowFirst`; `opensAt` |
| 23/12/2026 | Crossword slide 3 mọi lớp: mỗi buổi 1 artifact riêng, không đè link cũ (mục 6); đã đổi link PPT Đức Buổi 7–9, Vân Anh Buổi 6–8 |
| 30/12/2026 | Bài nghe `type: "gap"` hiện bảng thật cho table completion: `rows` dạng `| … |` (mục 3) |
| 23/12/2026 | Part 2: bỏ khung 🧭, ghi chú mẫu, ô S/T/A/R/F; thay bằng `vocab` (từ đã học, lấy từ flashcard) + `tense` (ô điền thì); HS tự nghĩ trên giấy |
