---
title: Tốn bao nhiêu tiền?
source: content/T1-chemical-engineering-principles/12-what-does-it-cost/index.md
source_hash: 37973970
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cos-opening-five-bars {fig=t1-12-opening-five-bars width=1}
Năm năm, một chất. Mỗi cột là giá của một tấn ngắn ammonia ở bờ vịnh Mexico [@usgsnitrogen2025].
:::

Hãy nhìn năm cột trong @fig:cos-opening-five-bars rồi mới đọc tiếp. Chúng là giá của cùng một thứ. Năm 2020, một tấn ngắn ammonia ở Hoa Kỳ giá 213 đô la. Hai năm sau, giá là 1070 đô la. Năm 2024, giá trở về 440.

Trong những năm ấy không ai tìm ra cách mới để làm ammonia. Các nhà máy vẫn đứng ở chỗ cũ. Vẫn khí ấy đi vào, vẫn vòng ấy đi quanh, vẫn phép cân bằng ấy khớp đến từng kilôgam. Bạn vẫn dùng được bảng của Chương 5, và không con số nào trong đó xê dịch. Thế mà người nông dân phải trả gấp năm lần. Cái gì đã thay đổi?

Tập sách này đã dạy bạn vẽ một đường bao, đếm những gì cắt qua nó, và kiểm tra một lời khẳng định bằng một cuốn sổ chưa ai dùng đến. Mọi cuốn sổ ấy đều tính bằng kilôgam và megajun. Chúng cho bạn biết điều gì *có thể*. Chúng chưa cho bạn biết người ta *sẽ làm* gì. Một nhà máy cân bằng khớp đến từng gam vẫn có thể đứng im, vì nó tốn nhiều tiền hơn số tiền nó mang về.

::: figure fig:cos-look-here-first {fig=t1-12-look-here-first width=1}
Cả chương trong một hình. Một túi tiền mở ra một lần, khi xây nhà máy. Túi thứ hai mở ra mỗi giờ nhà máy chạy. Túi thứ ba là của một người chưa hề kí giấy tờ gì.
:::

Trong chương này, mỗi mũi tên có một cái giá. Bạn sẽ thấy tiền không phải là một định luật mới của tự nhiên. Bạn làm phép cân bằng cho đến cùng, rồi mới nhân với giá. Nhưng có một câu hỏi mới. Khi hỏi "tốn bao nhiêu?", bạn phải tập hỏi lại: "ai phải trả?"

## Mục tiêu

Sau chương này, bạn có thể:

- tách một cái giá thành khí, người và nhà máy, và nói phần nào thay đổi khi giá khí thay đổi;
- đổi một khoản trả một lần thành một khoản cho mỗi năm, rồi cho mỗi tấn;
- ước lượng một nhà máy cỡ khác tốn bao nhiêu, và nói ước lượng ấy kém đến mức nào;
- tìm điểm rẻ nhất giữa hai khoản chi kéo về hai phía ngược nhau;
- so sánh hai nhà máy bằng một phép cân bằng và hai cái giá;
- vẽ đường bao rộng hơn đường bao của công ty, gọi tên người trả tiền cho những gì bay ra ống khói, và nói câu nào là phép tính, câu nào là lời đánh giá.

## Bạn đã sẵn sàng chưa?

1. Dòng xả của vòng ammonia có 10 phần trăm argon. Nguyên liệu mang vào 1,00 mol argon. Dòng xả lớn bao nhiêu?
2. Một nồi cần 823 kg hơi nước mới mỗi giờ, hai nồi nối tiếp nhau cần 416 kg cho cùng lượng si-rô. Nồi thứ hai tiết kiệm bao nhiêu?
3. Một khối lập phương có cạnh 1 m. Bạn làm cạnh dài gấp đôi. Thể tích và diện tích bề mặt của nó thay đổi thế nào?
4. $2^{0{,}5}$ khoảng bao nhiêu? $2^{0{,}6}$ lớn hơn hay nhỏ hơn?

Đây là các câu trả lời. Câu 1: 10 mol, chỉ cần một đường bao quanh cả nhà máy. Câu 2: 407 kg mỗi giờ. Câu 3: thể tích lớn gấp 8 lần và bề mặt gấp 4 lần. Câu 4: 1,41, còn $2^{0{,}6} = 1{,}52$ thì lớn hơn một chút. Vòng tuần hoàn nằm ở Chương 5, các nồi ở @sec:enf-second-pan, còn luỹ thừa có số mũ không nguyên ở Chương 2 của Tập F1 (@sec:lgs-between). Nếu bạn chưa đọc về vòng tuần hoàn, hãy bỏ qua từ @sec:cos-loop-again đến @sec:cos-flat-valley. Phần còn lại của chương không cần đến chúng.

> **Nhiệt của một nhiên liệu.** Khi 1 kmol methane cháy, 802 MJ nhiệt được giải phóng nếu nước đi ra ở thể hơi. Nếu nước hoá lỏng, bạn được 890 MJ. Số thứ nhất là nhiệt trị thấp, số thứ hai là nhiệt trị cao, còn gọi là nhiệt trị *toàn phần*. Người ta bán khí theo số cao. Chương 9 giải thích vì sao. Ở đây bạn chỉ cần một điều: một gigajun khí là một lượng khí, và nó có một cái giá.

## Dự đoán

Một công ty có một nhà máy làm ra 1000 t mỗi ngày. Họ muốn có nhà máy thứ hai làm ra 2000 t mỗi ngày, theo cùng một quy trình. Nhà máy thứ hai tốn gấp đôi nhà máy thứ nhất, ít hơn gấp đôi, hay nhiều hơn? Hãy ghi lại câu trả lời và một lí do. @ex:cos-double-size có phép tính cho việc này.
