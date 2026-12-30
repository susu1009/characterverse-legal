# Sinh index/help/privacy/terms.html từ một khung chung (chạy: python3 build.py).
EMAIL = "vanbavlkt.56@gmail.com"
DEV = "CharacterVerse"
UPDATED_VI = "Cập nhật lần cuối: 01/12/2026"
UPDATED_EN = "Last updated: December 1, 2026"
# Trang quyền riêng tư có ngày riêng: chỉ đổi khi chính sách đổi.
PRIVACY_UPDATED_VI = "Cập nhật lần cuối: 30/12/2026"
PRIVACY_UPDATED_EN = "Last updated: December 30, 2026"

def page(fname, title_vi, title_en, vi, en):
    html = f"""<!doctype html>
<html lang="vi" data-lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} · CharacterVerse</title>
<meta name="description" content="{title_vi} / {title_en} — CharacterVerse">
<link rel="stylesheet" href="style.css">
<script src="lang.js"></script>
</head>
<body>
<main>
<header class="top">
  <a class="brand" href="./"><span>Character</span>Verse</a>
  <nav class="lang"><a href="?lang=vi" data-l="vi">Tiếng Việt</a><a href="?lang=en" data-l="en">English</a></nav>
</header>
<article lang-block="vi">
{vi}
</article>
<article lang-block="en">
{en}
</article>
<footer>© 2026 {DEV} · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="help.html">Help</a> · <a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></footer>
</main>
</body>
</html>
"""
    open(fname, "w").write(html)

# ── index ──────────────────────────────────────────────────────────────
page("index.html", "Trang thông tin", "Information",
f"""<h1>CharacterVerse</h1>
<p class="meta">Trò chuyện và nhập vai cùng nhân vật AI.</p>
<div class="links">
<a href="help.html">Trợ giúp &amp; hỗ trợ<small>Câu hỏi thường gặp và cách liên hệ</small></a>
<a href="privacy.html">Chính sách quyền riêng tư<small>Dữ liệu nào được thu thập và cách sử dụng</small></a>
<a href="terms.html">Điều khoản sử dụng<small>Quy định khi dùng ứng dụng</small></a>
</div>""",
f"""<h1>CharacterVerse</h1>
<p class="meta">Chat and role-play with AI characters.</p>
<div class="links">
<a href="help.html">Help &amp; support<small>FAQ and how to contact us</small></a>
<a href="privacy.html">Privacy policy<small>What data is collected and how it is used</small></a>
<a href="terms.html">Terms of use<small>Rules for using the app</small></a>
</div>""")

# ── help ───────────────────────────────────────────────────────────────
page("help.html", "Trợ giúp & hỗ trợ", "Help & support",
f"""<h1>Trợ giúp &amp; hỗ trợ</h1>
<p class="meta">{UPDATED_VI}</p>
<div class="card"><b>Liên hệ hỗ trợ:</b> <a href="mailto:{EMAIL}?subject=CharacterVerse%20-%20H%E1%BB%97%20tr%E1%BB%A3">{EMAIL}</a><br>
Vui lòng ghi rõ dòng máy, phiên bản Android, phiên bản ứng dụng (dòng cuối màn Cài đặt) và mô tả vấn đề. Chúng tôi thường phản hồi trong 1–3 ngày làm việc.</div>

<h2>Gem &amp; trò chuyện</h2>
<details><summary>Gem là gì và dùng để làm gì?</summary><p>Gem là đơn vị trong ứng dụng dùng để trả cho mỗi phản hồi của nhân vật. Mỗi AI Model có giá Gem khác nhau, hiển thị trong mục chọn model (menu ⋮ trong màn chat).</p></details>
<details><summary>Làm sao để nhận thêm Gem?</summary><p>Điểm danh hằng ngày, xem quảng cáo có thưởng (giới hạn số lượt mỗi ngày) hoặc mua gói Gem trong cửa hàng. Thành viên Premium trò chuyện không tốn Gem.</p></details>
<details><summary>Tôi bị trừ Gem nhưng nhân vật không trả lời?</summary><p>Gem chỉ bị trừ khi phản hồi đã được tạo xong. Nếu phản hồi lỗi giữa chừng, bạn không bị trừ Gem. Nếu bạn nghĩ có sai sót, hãy gửi email kèm thời gian và tên nhân vật.</p></details>
<details><summary>"Tạo lại", "Kể tiếp", "Viết hành động" là gì?</summary><p>Chạm nút ✦ cạnh ô nhập để mở khay công cụ: Gợi ý trả lời, Viết hành động (chữ giữa hai dấu * * hiển thị nghiêng như hành động), Đổi cảnh và Kể tiếp. Dưới câu trả lời mới nhất của AI có nút Tạo lại để AI viết câu khác cho cùng lượt.</p></details>

<h2>Premium &amp; thanh toán</h2>
<details><summary>Premium gồm những gì?</summary><p>Chat không giới hạn không tốn Gem, mở khoá nhân vật VIP, mọi AI Model, tạo ảnh đại diện bằng AI, tạo lại không giới hạn và không quảng cáo. Quyền lợi chi tiết hiển thị trong màn Premium của ứng dụng.</p></details>
<details><summary>Huỷ gói Premium như thế nào?</summary><p>Gói được gia hạn tự động qua Google Play. Để huỷ: mở <b>Google Play › biểu tượng tài khoản › Thanh toán và gói thuê bao › Gói thuê bao › CharacterVerse › Huỷ gói thuê bao</b>. Huỷ ít nhất 24 giờ trước ngày gia hạn (hoặc trước khi hết thời gian dùng thử) để không bị tính phí kỳ tiếp theo. Gỡ ứng dụng <b>không</b> huỷ gói.</p></details>
<details><summary>Tôi đã mua nhưng chưa thấy Premium / Gem?</summary><p>Mở màn Premium và chạm <b>Khôi phục</b>. Thanh toán đang chờ xử lý (tiền mặt, chuyển khoản) sẽ được kích hoạt khi Google Play xác nhận. Nếu vẫn chưa có, gửi email kèm mã đơn hàng Google Play (bắt đầu bằng GPA.).</p></details>
<details><summary>Hoàn tiền</summary><p>Các giao dịch được xử lý bởi Google Play. Bạn có thể yêu cầu hoàn tiền theo <a href="https://support.google.com/googleplay/answer/2479637" rel="noopener">chính sách hoàn tiền của Google Play</a>.</p></details>

<h2>Nội dung &amp; an toàn</h2>
<details><summary>Báo cáo câu trả lời không phù hợp</summary><p>Chạm biểu tượng cờ dưới câu trả lời mới nhất, hoặc nhấn giữ một tin nhắn của AI rồi chọn <b>Báo cáo tin nhắn</b>. Tin nhắn sẽ được ẩn khỏi cuộc trò chuyện. Bạn cũng có thể báo cáo cả nhân vật qua menu ⋮ › Báo cáo.</p></details>
<details><summary>Nhân vật nói điều sai sự thật?</summary><p>Nhân vật và câu trả lời do AI tạo ra để giải trí, có thể không chính xác. Đừng dựa vào chúng cho lời khuyên y tế, pháp lý, tài chính hay các quyết định quan trọng.</p></details>

<h2>Dữ liệu &amp; tài khoản</h2>
<details><summary>Lịch sử trò chuyện được lưu ở đâu?</summary><p>Lịch sử trò chuyện, hồ sơ và nhân vật bạn tạo được lưu trên thiết bị. Bạn có thể xoá từng cuộc trò chuyện (menu ⋮ › Xoá cuộc trò chuyện) hoặc xoá toàn bộ dữ liệu bằng cách xoá dữ liệu ứng dụng (Cài đặt Android › Ứng dụng › CharacterVerse › Bộ nhớ › Xoá dữ liệu) hay gỡ ứng dụng. Xem thêm <a href="privacy.html">Chính sách quyền riêng tư</a>.</p></details>
<details><summary>Yêu cầu xoá dữ liệu</summary><p>Gửi email tới <a href="mailto:{EMAIL}">{EMAIL}</a> với tiêu đề "Xoá dữ liệu". Chúng tôi xử lý trong tối đa 30 ngày.</p></details>""",
f"""<h1>Help &amp; support</h1>
<p class="meta">{UPDATED_EN}</p>
<div class="card"><b>Contact support:</b> <a href="mailto:{EMAIL}?subject=CharacterVerse%20-%20Support">{EMAIL}</a><br>
Please include your phone model, Android version, app version (bottom of the Settings screen) and a description of the problem. We usually reply within 1–3 business days.</div>

<h2>Gems &amp; chatting</h2>
<details><summary>What are Gems for?</summary><p>Gems are the in-app currency paid for each character reply. Each AI Model has its own Gem price, shown in the model picker (⋮ menu in a chat).</p></details>
<details><summary>How do I get more Gems?</summary><p>Daily check-in, rewarded ads (limited per day) or Gem packs in the shop. Premium members chat without spending Gems.</p></details>
<details><summary>Gems were charged but the character didn't reply?</summary><p>Gems are only charged once a reply has fully arrived; a reply that fails midway is free. If you think something went wrong, email us with the time and the character's name.</p></details>
<details><summary>What are "Regenerate", "Continue" and "Write an action"?</summary><p>Tap ✦ next to the message box to open the tools tray: Reply suggestions, Write an action (text between * * is shown in italics as an action), Change scene and Continue. Under the latest AI reply, Regenerate asks the AI for a different reply to the same turn.</p></details>

<h2>Premium &amp; payments</h2>
<details><summary>What does Premium include?</summary><p>Unlimited chat without Gems, VIP characters, every AI Model, AI-generated avatars, unlimited regenerations and no ads. Details are shown on the Premium screen in the app.</p></details>
<details><summary>How do I cancel Premium?</summary><p>Subscriptions renew automatically through Google Play. To cancel: open <b>Google Play › profile icon › Payments &amp; subscriptions › Subscriptions › CharacterVerse › Cancel subscription</b>. Cancel at least 24 hours before the renewal date (or before the free trial ends) to avoid being charged for the next period. Uninstalling the app does <b>not</b> cancel it.</p></details>
<details><summary>I paid but don't see Premium / Gems</summary><p>Open the Premium screen and tap <b>Restore</b>. Pending payments (cash, bank transfer) activate once Google Play confirms them. If it still doesn't work, email us your Google Play order number (starts with GPA.).</p></details>
<details><summary>Refunds</summary><p>Payments are processed by Google Play. You can request a refund under <a href="https://support.google.com/googleplay/answer/2479637" rel="noopener">Google Play's refund policy</a>.</p></details>

<h2>Content &amp; safety</h2>
<details><summary>Report an inappropriate reply</summary><p>Tap the flag under the latest reply, or long-press any AI message and choose <b>Report message</b>. The message is hidden from the conversation. You can also report a character via ⋮ › Report.</p></details>
<details><summary>A character said something untrue?</summary><p>Characters and their replies are generated by AI for entertainment and may be inaccurate. Don't rely on them for medical, legal or financial advice or other important decisions.</p></details>

<h2>Data &amp; account</h2>
<details><summary>Where is my chat history stored?</summary><p>Chat history, your profile and the characters you create are stored on your device. Delete a conversation via ⋮ › Delete conversation, or all data by clearing the app's storage (Android Settings › Apps › CharacterVerse › Storage › Clear data) or uninstalling the app. See the <a href="privacy.html">Privacy policy</a>.</p></details>
<details><summary>Data deletion requests</summary><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the subject "Delete my data". We handle requests within 30 days.</p></details>""")

# ── privacy ────────────────────────────────────────────────────────────
page("privacy.html", "Chính sách quyền riêng tư", "Privacy policy",
f"""<h1>Chính sách quyền riêng tư</h1>
<p class="meta">{PRIVACY_UPDATED_VI}</p>
<p>Chính sách này giải thích ứng dụng <b>CharacterVerse</b> (Android, do {DEV} phát triển — "chúng tôi") thu thập, sử dụng và chia sẻ dữ liệu như thế nào. Khi dùng ứng dụng, bạn đồng ý với các nội dung dưới đây.</p>

<h2>1. Dữ liệu bạn cung cấp</h2>
<ul>
<li><b>Hồ sơ:</b> tên hiển thị, giới tính (không bắt buộc), ảnh đại diện, ngôn ngữ và sở thích chọn khi bắt đầu. Lưu trên thiết bị.</li>
<li><b>Nội dung trò chuyện:</b> tin nhắn bạn gửi, câu trả lời của nhân vật, mô tả chuyển cảnh. Lịch sử được lưu trên thiết bị.</li>
<li><b>Nhân vật tự tạo:</b> tên, giới thiệu, lời chào, lý lịch và ảnh đại diện. Lưu trên thiết bị.</li>
<li><b>Ký ức của nhân vật:</b> những điều về bạn mà nhân vật ghi nhớ từ cuộc trò chuyện hoặc do bạn tự thêm. Lưu trên thiết bị; bạn xem và xoá được trong menu ⋮ của màn chat › Ký ức.</li>
<li><b>Báo cáo:</b> khi bạn gửi báo cáo, chúng tôi nhận lý do, ghi chú, tên nhân vật và nội dung bị báo cáo: tin nhắn kèm tối đa 6 tin trước đó, hoặc ảnh kèm mô tả đã dùng để tạo ảnh. Báo cáo được gửi tới Cloud Firestore của Google để kiểm duyệt. Chúng tôi không đính kèm tên hay mã thiết bị của bạn, nhưng tin nhắn có thể chứa những gì bạn đã viết trong đó.</li>
<li><b>Giọng nói:</b> chỉ khi bạn chạm nút micro và cấp quyền ghi âm.</li>
</ul>

<h2>2. Dữ liệu thu thập tự động</h2>
<ul>
<li><b>Thống kê sử dụng</b> (Firebase Analytics): màn hình đã xem, thao tác (vd. gửi tin, mở Premium), loại thiết bị, phiên bản hệ điều hành/ứng dụng, quốc gia gần đúng và mã định danh ứng dụng. Không gồm nội dung tin nhắn hay tên của bạn.</li>
<li><b>Báo cáo sự cố</b> (Firebase Crashlytics): thông tin kỹ thuật khi ứng dụng gặp lỗi.</li>
<li><b>Quảng cáo</b> (Google AdMob và AppLovin): mã quảng cáo của thiết bị (Advertising ID), địa chỉ IP, thông tin thiết bị và tương tác với quảng cáo.</li>
<li><b>Giao dịch</b> (Google Play Billing): trạng thái gói Premium và các gói Gem đã mua. Chúng tôi <b>không</b> nhận thông tin thẻ hay phương thức thanh toán của bạn.</li>
<li><b>Mời bạn bè</b> (Firebase Authentication và Cloud Firestore của Google): khi bạn dùng tính năng này hoặc cài ứng dụng từ link mời, chúng tôi lưu trực tuyến mã mời, mã thiết bị đã băm một chiều (từ Android ID, giá trị gốc không được gửi cho tính năng này), trạng thái lời mời, số Gem thưởng và thời điểm. Để dùng tính năng này và để gửi báo cáo, ứng dụng đăng nhập ẩn danh, không cần tên hay email; Firebase tạo một mã người dùng ngẫu nhiên và xử lý địa chỉ IP để bảo mật. Khi cài từ link mời, ứng dụng đọc mã mời qua Google Play. Người mời chỉ thấy trạng thái và số thứ tự của lời mời, không thấy bạn là ai.</li>
<li><b>Mã thiết bị và thông tin kỹ thuật:</b> Android ID, dòng máy, phiên bản hệ điều hành, ngôn ngữ, quốc gia và múi giờ, khi ứng dụng kết nối tới dịch vụ tạo ảnh AI hoặc một số nguồn nội dung nhân vật (xem mục 4).</li>
</ul>

<h2>3. Chúng tôi dùng dữ liệu để</h2>
<ul>
<li>Tạo câu trả lời của nhân vật, gợi ý trả lời, gợi ý cảnh và ảnh đại diện bằng AI.</li>
<li>Lưu lịch sử, Gem, chuỗi điểm danh và trạng thái Premium.</li>
<li>Hiển thị và đo lường quảng cáo (với người dùng miễn phí).</li>
<li>Ẩn và kiểm duyệt nội dung bị báo cáo, ngăn lạm dụng.</li>
<li>Ghi nhận lời mời, cộng Gem thưởng và tránh cộng nhiều lần cho cùng một thiết bị.</li>
<li>Thống kê, sửa lỗi và cải thiện ứng dụng.</li>
</ul>

<h2>4. Chia sẻ với bên thứ ba</h2>
<p>Chúng tôi <b>không bán</b> dữ liệu cá nhân. Dữ liệu được chia sẻ với các bên sau để vận hành các tính năng tương ứng:</p>
<ul>
<li><b>Nhà cung cấp dịch vụ AI:</b> khi bạn trò chuyện, nội dung cần thiết (tin nhắn gần đây, mô tả nhân vật, ký ức của nhân vật, tên hiển thị bạn đặt) được gửi tới dịch vụ AI bên thứ ba để tạo câu trả lời; mô tả bạn nhập khi tạo ảnh AI, hoặc mô tả nhân vật và câu trả lời gần nhất khi nhân vật gửi ảnh trong chat, được gửi tới dịch vụ tạo ảnh kèm Android ID và thông tin kỹ thuật nêu ở mục 2. Các dịch vụ này xử lý dữ liệu theo chính sách riêng của họ.</li>
<li><b>Nguồn nội dung nhân vật:</b> để tải và tìm kiếm nhân vật, ứng dụng gửi từ khoá bạn tìm, ngôn ngữ và thông tin kỹ thuật tới các dịch vụ cung cấp nội dung; một số nguồn nhận cả Android ID.</li>
<li><b>AppLovin:</b> cùng AdMob cung cấp quảng cáo cho người dùng miễn phí và nhận dữ liệu quảng cáo nêu ở mục 2. Xem <a href="https://legal.applovin.com/privacy/" rel="noopener">Chính sách quyền riêng tư của AppLovin</a>.</li>
<li><b>Google:</b> Firebase (Analytics, Crashlytics, Remote Config, Authentication, Cloud Firestore), AdMob, Google Play (thanh toán, mã mời khi cài đặt), Google Dịch (dịch nội dung nhân vật sang ngôn ngữ của bạn) và dịch vụ nhận dạng giọng nói của thiết bị. Xem <a href="https://policies.google.com/privacy" rel="noopener">Chính sách quyền riêng tư của Google</a> và <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">cách Google dùng dữ liệu từ ứng dụng đối tác</a>.</li>
<li>Khi pháp luật yêu cầu hoặc để bảo vệ quyền, an toàn của người dùng và của chúng tôi.</li>
</ul>

<h2>5. Quảng cáo &amp; sự đồng ý</h2>
<p>Người dùng miễn phí thấy quảng cáo từ Google AdMob và AppLovin. Tại các khu vực yêu cầu (vd. EEA, Vương quốc Anh), ứng dụng hiển thị hộp thoại đồng ý của Google (UMP) để bạn chọn quảng cáo cá nhân hoá hay không. Bạn có thể đặt lại hoặc tắt Advertising ID trong Cài đặt Android › Bảo mật &amp; quyền riêng tư › Quảng cáo. Thành viên Premium không thấy quảng cáo.</p>

<h2>6. Lưu trữ &amp; bảo mật</h2>
<p>Hồ sơ, lịch sử trò chuyện, ký ức của nhân vật và nhân vật tự tạo được lưu trên thiết bị của bạn, không lưu trên máy chủ của chúng tôi. Nếu bạn bật sao lưu của Android, một phần dữ liệu này có thể nằm trong bản sao lưu ở tài khoản Google của bạn. Dữ liệu lời mời được lưu trên Cloud Firestore cho tới khi bạn yêu cầu xoá, để một thiết bị không nhận thưởng nhiều lần. Báo cáo được lưu trên Cloud Firestore trong thời gian cần thiết để kiểm duyệt. Dữ liệu truyền qua mạng được mã hoá (HTTPS). Không có phương thức nào an toàn tuyệt đối, nhưng chúng tôi áp dụng biện pháp hợp lý để bảo vệ dữ liệu.</p>

<h2>7. Quyền của bạn &amp; xoá dữ liệu</h2>
<ul>
<li>Xoá một cuộc trò chuyện: menu ⋮ trong chat › Xoá cuộc trò chuyện.</li>
<li>Xoá toàn bộ dữ liệu trên máy: Cài đặt Android › Ứng dụng › CharacterVerse › Bộ nhớ › Xoá dữ liệu, hoặc gỡ ứng dụng. Cách này không xoá dữ liệu lời mời và báo cáo đã lưu trực tuyến.</li>
<li>Xoá dữ liệu lời mời: gửi email theo địa chỉ bên dưới, kèm link mời của bạn và link mời bạn đã dùng để cài ứng dụng (nếu có).</li>
<li>Xoá báo cáo đã gửi: gửi email kèm tên nhân vật và thời điểm báo cáo, để chúng tôi tìm được báo cáo đó.</li>
<li>Thu hồi quyền micro, thông báo bất cứ lúc nào trong Cài đặt Android.</li>
<li>Yêu cầu truy cập, sửa hoặc xoá dữ liệu khác (vd. dữ liệu lời mời, dữ liệu thống kê): gửi email tới <a href="mailto:{EMAIL}">{EMAIL}</a>. Chúng tôi phản hồi trong tối đa 30 ngày.</li>
</ul>

<h2>8. Trẻ em</h2>
<p>CharacterVerse dành cho người từ <b>18 tuổi</b> trở lên và không hướng tới trẻ em. Chúng tôi không cố ý thu thập dữ liệu của trẻ em; nếu bạn cho rằng một trẻ em đã cung cấp dữ liệu, hãy liên hệ để chúng tôi xoá.</p>

<h2>9. Thay đổi chính sách</h2>
<p>Chúng tôi có thể cập nhật chính sách này. Phiên bản mới có hiệu lực khi được đăng tại trang này với ngày cập nhật mới; thay đổi quan trọng sẽ được thông báo trong ứng dụng.</p>

<h2>10. Liên hệ</h2>
<p>{DEV} — <a href="mailto:{EMAIL}">{EMAIL}</a></p>""",
f"""<h1>Privacy policy</h1>
<p class="meta">{PRIVACY_UPDATED_EN}</p>
<p>This policy explains how the <b>CharacterVerse</b> Android app (developed by {DEV} — "we") collects, uses and shares data. By using the app you agree to this policy.</p>

<h2>1. Data you provide</h2>
<ul>
<li><b>Profile:</b> display name, gender (optional), avatar, language and interests chosen at start. Stored on your device.</li>
<li><b>Chat content:</b> messages you send, character replies, scene descriptions. History is stored on your device.</li>
<li><b>Characters you create:</b> name, intro, greeting, backstory and avatar. Stored on your device.</li>
<li><b>Character memories:</b> things about you that a character remembers from your chats or that you add yourself. Stored on your device; view and delete them in the chat's ⋮ menu › Memories.</li>
<li><b>Reports:</b> when you send a report, we receive the reason, your note, the character name and the reported content: the message with up to 6 earlier messages, or the image with the description used to create it. Reports are sent to Google's Cloud Firestore for moderation. We don't attach your name or device identifier, but the messages may contain whatever you wrote in them.</li>
<li><b>Voice:</b> only when you tap the microphone and grant the recording permission.</li>
</ul>

<h2>2. Data collected automatically</h2>
<ul>
<li><b>Usage analytics</b> (Firebase Analytics): screens viewed, actions (e.g. sending a message, opening Premium), device type, OS/app version, approximate country and app instance ID. It does not include your messages or name.</li>
<li><b>Crash reports</b> (Firebase Crashlytics): technical information when the app crashes.</li>
<li><b>Advertising</b> (Google AdMob and AppLovin): the device's Advertising ID, IP address, device information and ad interactions.</li>
<li><b>Purchases</b> (Google Play Billing): your Premium status and Gem packs bought. We do <b>not</b> receive your card or payment details.</li>
<li><b>Invite friends</b> (Google's Firebase Authentication and Cloud Firestore): when you use this feature or install the app from an invite link, we store online the invite code, a one-way hashed device identifier (made from the Android ID; the original value is not sent for this feature), the invite status, the Gems rewarded and the time. For this feature and for sending reports, the app signs in anonymously, with no name or email; Firebase creates a random user ID and processes your IP address for security. When you install from an invite link, the app reads the invite code through Google Play. The person who invited you only sees the status and number of the invite, not who you are.</li>
<li><b>Device identifier and technical information:</b> Android ID, device model, OS version, language, country and time zone, when the app connects to the AI image service or to some character content sources (see section 4).</li>
</ul>

<h2>3. How we use data</h2>
<ul>
<li>To generate character replies, reply and scene suggestions, and AI avatars.</li>
<li>To keep your history, Gems, check-in streak and Premium status.</li>
<li>To show and measure ads (free users).</li>
<li>To hide and moderate reported content and prevent abuse.</li>
<li>To track invites, credit Gem rewards and avoid rewarding the same device more than once.</li>
<li>For analytics, fixing bugs and improving the app.</li>
</ul>

<h2>4. Sharing with third parties</h2>
<p>We do <b>not sell</b> personal data. Data is shared with the following parties to run the related features:</p>
<ul>
<li><b>AI service providers:</b> when you chat, the needed content (recent messages, the character description, character memories, the display name you set) is sent to third-party AI services to generate replies; the description you enter for an AI image, or the character description and latest reply when a character sends a photo in chat, is sent to an image-generation service together with the Android ID and technical information listed in section 2. These services process data under their own policies.</li>
<li><b>Character content sources:</b> to load and search characters, the app sends your search terms, language and technical information to content services; some of them also receive the Android ID.</li>
<li><b>AppLovin:</b> provides ads to free users together with AdMob and receives the advertising data listed in section 2. See <a href="https://legal.applovin.com/privacy/" rel="noopener">AppLovin's Privacy Policy</a>.</li>
<li><b>Google:</b> Firebase (Analytics, Crashlytics, Remote Config, Authentication, Cloud Firestore), AdMob, Google Play (payments, invite code at install), Google Translate (to translate character content into your language) and the device's speech recognition service. See <a href="https://policies.google.com/privacy" rel="noopener">Google's Privacy Policy</a> and <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses data from partner apps</a>.</li>
<li>When required by law or to protect the rights and safety of users and of us.</li>
</ul>

<h2>5. Ads &amp; consent</h2>
<p>Free users see ads from Google AdMob and AppLovin. Where required (e.g. EEA, UK), the app shows Google's consent dialog (UMP) so you can choose whether to allow personalised ads. You can reset or delete your Advertising ID in Android Settings › Security &amp; privacy › Ads. Premium members see no ads.</p>

<h2>6. Storage &amp; security</h2>
<p>Your profile, chat history, character memories and created characters are stored on your device, not on our servers. If Android backup is turned on, some of this data may be included in the backup in your Google account. Invite data is kept in Cloud Firestore until you ask us to delete it, so that one device isn't rewarded more than once. Reports are kept in Cloud Firestore for as long as needed for moderation. Data sent over the network is encrypted (HTTPS). No method is completely secure, but we take reasonable measures to protect data.</p>

<h2>7. Your rights &amp; data deletion</h2>
<ul>
<li>Delete a conversation: ⋮ menu in the chat › Delete conversation.</li>
<li>Delete all data on the device: Android Settings › Apps › CharacterVerse › Storage › Clear data, or uninstall the app. This does not delete invite data or reports stored online.</li>
<li>Delete invite data: email the address below with your invite link and the invite link you installed the app from (if any).</li>
<li>Delete a report you sent: email us with the character name and the time of the report so that we can find it.</li>
<li>Revoke microphone or notification permissions any time in Android Settings.</li>
<li>To access, correct or delete other data (e.g. invite data, analytics data), email <a href="mailto:{EMAIL}">{EMAIL}</a>. We respond within 30 days.</li>
</ul>

<h2>8. Children</h2>
<p>CharacterVerse is intended for users aged <b>18 and over</b> and is not directed at children. We do not knowingly collect children's data; if you believe a child has provided data, contact us and we will delete it.</p>

<h2>9. Changes</h2>
<p>We may update this policy. The new version takes effect when posted on this page with a new date; significant changes will be announced in the app.</p>

<h2>10. Contact</h2>
<p>{DEV} — <a href="mailto:{EMAIL}">{EMAIL}</a></p>""")

# ── terms ──────────────────────────────────────────────────────────────
page("terms.html", "Điều khoản sử dụng", "Terms of use",
f"""<h1>Điều khoản sử dụng</h1>
<p class="meta">{UPDATED_VI}</p>
<p>Các điều khoản này áp dụng khi bạn tải và sử dụng ứng dụng <b>CharacterVerse</b> (do {DEV} phát triển). Nếu không đồng ý, vui lòng không sử dụng ứng dụng.</p>

<h2>1. Điều kiện sử dụng</h2>
<p>Bạn phải đủ <b>18 tuổi</b> trở lên. Bạn chịu trách nhiệm về thiết bị và mọi hoạt động trên ứng dụng của mình.</p>

<h2>2. Nội dung do AI tạo</h2>
<ul>
<li>Nhân vật và câu trả lời được tạo tự động bởi trí tuệ nhân tạo, mang tính hư cấu và giải trí. Chúng không đại diện cho quan điểm của chúng tôi và có thể sai, không phù hợp hoặc gây khó chịu.</li>
<li>Không dùng nội dung AI thay cho lời khuyên chuyên môn (y tế, pháp lý, tài chính, tâm lý). Nếu bạn gặp khủng hoảng, hãy liên hệ dịch vụ khẩn cấp tại nơi bạn ở.</li>
<li>Hãy báo cáo nội dung không phù hợp bằng nút báo cáo trong ứng dụng; tin nhắn bị báo cáo sẽ được ẩn và gửi kiểm duyệt.</li>
</ul>

<h2>3. Hành vi bị cấm</h2>
<p>Bạn không được dùng ứng dụng để:</p>
<ul>
<li>Tạo, yêu cầu hoặc chia sẻ nội dung tình dục liên quan đến trẻ vị thành niên, nội dung bóc lột, khủng bố, kích động bạo lực hoặc tự hại.</li>
<li>Quấy rối, đe doạ, phát ngôn thù ghét, mạo danh người thật hoặc vi phạm quyền riêng tư, quyền sở hữu trí tuệ của người khác.</li>
<li>Tạo nhân vật dùng hình ảnh, tên của người thật mà không được phép.</li>
<li>Can thiệp, dịch ngược, khai thác lỗi, dùng công cụ tự động hoặc gian lận Gem, quảng cáo thưởng, giao dịch.</li>
<li>Vi phạm pháp luật hiện hành.</li>
</ul>
<p>Chúng tôi có thể ẩn nội dung, giới hạn tính năng hoặc chấm dứt quyền sử dụng khi phát hiện vi phạm.</p>

<h2>4. Nội dung của bạn</h2>
<p>Bạn giữ quyền đối với nội dung bạn nhập (tin nhắn, nhân vật tự tạo, ảnh tải lên) và cam kết có quyền sử dụng chúng. Bạn cho phép chúng tôi và nhà cung cấp dịch vụ xử lý nội dung đó trong phạm vi cần thiết để vận hành tính năng (vd. gửi tới dịch vụ AI để tạo câu trả lời), như mô tả trong <a href="privacy.html">Chính sách quyền riêng tư</a>.</p>

<h2>5. Gem, Premium &amp; thanh toán</h2>
<ul>
<li><b>Gem</b> là đơn vị ảo trong ứng dụng, không có giá trị tiền tệ, không quy đổi thành tiền và không chuyển nhượng. Gem đã mua hoặc nhận được không hoàn lại, trừ khi pháp luật hoặc chính sách của Google Play yêu cầu.</li>
<li><b>Premium</b> là gói thuê bao tự động gia hạn qua Google Play theo kỳ (tuần / tháng / năm) với giá hiển thị trước khi mua. Phí được tính vào tài khoản Google Play khi xác nhận mua (hoặc khi hết thời gian dùng thử nếu có).</li>
<li>Gói tự gia hạn trừ khi bạn huỷ ít nhất 24 giờ trước cuối kỳ hiện tại. Quản lý và huỷ trong <b>Google Play › Thanh toán và gói thuê bao › Gói thuê bao</b>. Gỡ ứng dụng không huỷ gói.</li>
<li>Thời gian dùng thử miễn phí (nếu có) chỉ áp dụng một lần cho mỗi tài khoản theo điều kiện của Google Play; huỷ trước khi hết thời gian dùng thử để không bị tính phí.</li>
<li>Hoàn tiền theo <a href="https://support.google.com/googleplay/answer/2479637" rel="noopener">chính sách của Google Play</a>.</li>
<li>Quyền lợi, giá Gem của từng AI Model và giới hạn của gói có thể thay đổi; thay đổi về giá thuê bao được thông báo theo quy định của Google Play.</li>
</ul>

<h2>6. Quảng cáo</h2>
<p>Phiên bản miễn phí hiển thị quảng cáo của bên thứ ba. Chúng tôi không chịu trách nhiệm về sản phẩm, dịch vụ được quảng cáo.</p>

<h2>7. Quyền sở hữu trí tuệ</h2>
<p>Ứng dụng, giao diện, thương hiệu và nội dung do chúng tôi cung cấp thuộc quyền của {DEV} hoặc bên cấp phép. Bạn được cấp quyền cá nhân, không độc quyền, không chuyển nhượng để sử dụng ứng dụng theo các điều khoản này.</p>

<h2>8. Miễn trừ &amp; giới hạn trách nhiệm</h2>
<p>Ứng dụng được cung cấp "nguyên trạng" và "theo khả năng sẵn có". Trong phạm vi pháp luật cho phép, chúng tôi không bảo đảm ứng dụng luôn hoạt động liên tục, không lỗi, hay nội dung AI chính xác, và không chịu trách nhiệm cho thiệt hại gián tiếp phát sinh từ việc sử dụng ứng dụng.</p>

<h2>9. Chấm dứt</h2>
<p>Bạn có thể ngừng sử dụng bất cứ lúc nào bằng cách gỡ ứng dụng (và huỷ gói thuê bao trong Google Play nếu có). Chúng tôi có thể tạm ngưng hoặc chấm dứt cung cấp ứng dụng hoặc một số tính năng.</p>

<h2>10. Thay đổi điều khoản</h2>
<p>Chúng tôi có thể cập nhật các điều khoản này; phiên bản mới có hiệu lực khi được đăng tại trang này. Việc tiếp tục sử dụng ứng dụng nghĩa là bạn chấp nhận điều khoản mới.</p>

<h2>11. Liên hệ</h2>
<p>{DEV} — <a href="mailto:{EMAIL}">{EMAIL}</a></p>""",
f"""<h1>Terms of use</h1>
<p class="meta">{UPDATED_EN}</p>
<p>These terms apply when you download and use the <b>CharacterVerse</b> app (developed by {DEV}). If you do not agree, please do not use the app.</p>

<h2>1. Eligibility</h2>
<p>You must be <b>18 years or older</b>. You are responsible for your device and all activity in your app.</p>

<h2>2. AI-generated content</h2>
<ul>
<li>Characters and replies are generated automatically by artificial intelligence and are fictional, for entertainment. They do not represent our views and may be inaccurate, inappropriate or offensive.</li>
<li>Do not use AI content as a substitute for professional (medical, legal, financial, mental-health) advice. If you are in crisis, contact your local emergency services.</li>
<li>Please report inappropriate content with the in-app report buttons; reported messages are hidden and sent for moderation.</li>
</ul>

<h2>3. Prohibited conduct</h2>
<p>You must not use the app to:</p>
<ul>
<li>Create, request or share sexual content involving minors, exploitation, terrorism, incitement to violence or self-harm.</li>
<li>Harass, threaten, post hate speech, impersonate real people or violate others' privacy or intellectual property.</li>
<li>Create characters using real people's names or images without permission.</li>
<li>Tamper with, reverse engineer or exploit the app, use automation, or cheat Gems, rewarded ads or purchases.</li>
<li>Break any applicable law.</li>
</ul>
<p>We may hide content, limit features or terminate your use of the app if we detect violations.</p>

<h2>4. Your content</h2>
<p>You keep the rights to what you enter (messages, created characters, uploaded images) and confirm you have the right to use it. You allow us and our service providers to process it as needed to run the features (e.g. sending it to AI services to generate replies), as described in the <a href="privacy.html">Privacy policy</a>.</p>

<h2>5. Gems, Premium &amp; payments</h2>
<ul>
<li><b>Gems</b> are a virtual in-app currency with no monetary value; they cannot be exchanged for money or transferred. Purchased or earned Gems are non-refundable except where required by law or Google Play policy.</li>
<li><b>Premium</b> is an auto-renewing subscription through Google Play, billed per period (week / month / year) at the price shown before purchase. Payment is charged to your Google Play account on confirmation (or when a free trial ends, if any).</li>
<li>The subscription renews unless you cancel at least 24 hours before the end of the current period. Manage or cancel it in <b>Google Play › Payments &amp; subscriptions › Subscriptions</b>. Uninstalling the app does not cancel it.</li>
<li>Free trials (if offered) are available once per account under Google Play's terms; cancel before the trial ends to avoid being charged.</li>
<li>Refunds follow <a href="https://support.google.com/googleplay/answer/2479637" rel="noopener">Google Play's policy</a>.</li>
<li>Benefits, the Gem price of each AI Model and plan limits may change; subscription price changes are announced as required by Google Play.</li>
</ul>

<h2>6. Ads</h2>
<p>The free version shows third-party ads. We are not responsible for advertised products or services.</p>

<h2>7. Intellectual property</h2>
<p>The app, its design, brand and the content we provide belong to {DEV} or its licensors. You receive a personal, non-exclusive, non-transferable licence to use the app under these terms.</p>

<h2>8. Disclaimer &amp; limitation of liability</h2>
<p>The app is provided "as is" and "as available". To the extent permitted by law, we do not guarantee that the app will be uninterrupted or error-free or that AI content is accurate, and we are not liable for indirect damages arising from your use of the app.</p>

<h2>9. Termination</h2>
<p>You may stop using the app at any time by uninstalling it (and cancelling any subscription in Google Play). We may suspend or discontinue the app or some of its features.</p>

<h2>10. Changes</h2>
<p>We may update these terms; the new version takes effect when posted on this page. Continuing to use the app means you accept the updated terms.</p>

<h2>11. Contact</h2>
<p>{DEV} — <a href="mailto:{EMAIL}">{EMAIL}</a></p>""")
