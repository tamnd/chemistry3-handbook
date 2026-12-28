---
title: Bài tập
source: content/A3-instrumental-analysis/01-inside-the-box/exercises.md
source_hash: 46bd7481
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào có ba sao cũng có một gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính. Với một bài ước lượng, lệch ba lần về phía nào cũng là kết quả tốt. Một photon có bước sóng $\lambda$ tính bằng nanômét thì có năng lượng $1240/\lambda$ electronvolt, và một oát những photon như thế cho $\lambda/1240$ ampe khi mỗi photon giải phóng một electron. Những con số không ghi nguồn là do chúng tôi đặt ra cho trang này. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:ins-ph-meter {level=1 kind=context views=true}

Một máy đo pH có một bầu thuỷ tinh mỏng nhúng trong chất lỏng. Giữa hai mặt của lớp thuỷ tinh xuất hiện một điện áp, và nó phụ thuộc vào các ion hydrogen ở bên ngoài. Một điện cực thứ hai cho điện áp ấy một thứ để so sánh.

- *(a)* Hãy vẽ năm cái hộp, và viết vào mỗi hộp một bộ phận của máy đo pH. Hộp nào trống, hoặc hai hộp nào dùng chung một bộ phận?
- *(b)* Hãy nói lại điều ấy bằng một câu đi theo tín hiệu từ chất lỏng đến màn hình. Dùng chữ "thành" ít nhất hai lần.
- *(c)* Hãy đặt hình của bạn cạnh hình của nhiệt kế nhà bếp trong @fig:ins-kitchen. Máy đo pH có hộp nào mà nhiệt kế không có?
- *(d)* Máy đo pH không có mẫu trắng. Người ta làm gì để thay cho nó?

:::

::: exercise exr:ins-photons-violet {level=1 kind=computation}

\qty{1.0}{\micro W} ánh sáng tím \qty{400}{nm} rơi vào một điốt có hiệu suất 0,50.

- *(a)* Mỗi giây có bao nhiêu photon đi tới?
- *(b)* Dòng điện là bao nhiêu?
- *(c)* Bây giờ vẫn công suất ấy nhưng là ánh sáng đỏ \qty{700}{nm}, và hiệu suất không đổi. Dòng điện là bao nhiêu?
- *(d)* Một người bạn nói: "Ánh sáng tím có nhiều năng lượng hơn, nên nó phải cho dòng điện lớn hơn." Bạn ấy sai ở đâu?

:::

::: exercise exr:ins-steps-3v {level=1 kind=computation}

Một máy đo nhỏ có bộ số hoá 12 bit và khoảng đo từ 0 đến \qty{3.3}{V}. Mẫu trắng cho \qty{2.000}{V}. Mẫu cho ít hơn \qty{2.0}{mV}.

- *(a)* Một bậc lớn bao nhiêu?
- *(b)* Máy nhìn thấy mẫu bằng bao nhiêu bậc?
- *(c)* Bạn có một bộ khuếch đại 100 lần. Vì sao bạn không thể đặt nó ngay trước bộ số hoá? Phải làm gì trước đã?

:::

::: exercise exr:ins-three-values {level=1 kind=data}

Trong một bức ảnh, ba mảng có các giá trị 64, 128 và 192.

- *(a)* Dùng @eq:ins-share, hãy đổi mỗi giá trị thành phần ánh sáng.
- *(b)* Các giá trị tăng từng bậc bằng nhau. Ánh sáng tăng bao nhiêu lần từ mảng thứ nhất sang mảng thứ hai, và từ mảng thứ hai sang mảng thứ ba?
- *(c)* Có một tờ giấy gửi lại một nửa ánh sáng so với giấy trắng. Ở đây màu trắng có giá trị 255. Tờ giấy ấy có phải là một trong ba mảng không? Nó sẽ có giá trị bao nhiêu?

:::

## Hai ý cùng lúc

::: exercise exr:ins-three-samples {level=2 kind=data}

@fig:ins-problem-response cho thấy số đọc của một cái máy theo nồng độ, và ba mẫu với số đọc của chúng: A 0,42; B 1,07 và C 1,20.

- *(a)* Hãy tìm độ nhạy ở phần thẳng.
- *(b)* Hãy đọc nồng độ của A từ đường thẳng.
- *(c)* Bạn nói được gì về B? Về C?
- *(d)* Bạn pha loãng C, một phần trong mười phần, và đọc được 0,26. Nồng độ của C là bao nhiêu?
- *(e)* Có người đọc C từ đường thẳng, như thể đường ấy không có điểm cuối. Người ấy viết gì, và sai bao nhiêu lần?

:::

::: figure fig:ins-problem-response {fig=a3-01-problem-response width=0.95}

Dùng cho @exr:ins-three-samples. Đường cong được làm bằng những dung dịch đã biết. Một mô hình.

:::

::: exercise exr:ins-unknown-box {level=2 kind=context views=true}

@fig:ins-problem-open-box cho thấy một cái máy đã mở nắp. Không ai nói cho bạn biết nó dùng để làm gì. Một cái đèn nhỏ gửi một dải ánh sáng vào cốc. Đầu dò không đứng sau cốc mà đứng bên cạnh cốc.

- *(a)* Hãy xếp mỗi bộ phận vào hộp của nó. Bộ phận nào là bộ chọn? Hãy nhìn *vị trí* của các thứ, đừng chỉ nhìn các thứ ấy.
- *(b)* Trong cốc là nước sạch. Đầu dò chỉ khoảng bao nhiêu?
- *(c)* Bây giờ trong nước có bùn mịn. Hãy vẽ điều xảy ra với ánh sáng, rồi vẽ số đọc theo lượng bùn, khi ít bùn và khi nhiều bùn.
- *(d)* Cái máy này đo gì? Trong mẫu trắng của nó có những gì?

:::

::: figure fig:ins-problem-open-box {fig=a3-01-problem-open-box width=0.95}

Dùng cho @exr:ins-unknown-box, nhìn từ trên xuống.

:::

::: exercise exr:ins-window-in-the-corner {level=2 kind=data}

Một sinh viên chụp ảnh ba ô dưới cùng một ánh sáng. Một ô trắng, một ô gửi lại một nửa chừng ấy và một ô gửi lại một phần tư. Bạn ấy đọc được các giá trị 255, 201 và 148.

- *(a)* Hãy đổi chúng thành phần ánh sáng.
- *(b)* Hãy tính tỉ số của ô một nửa với ô một phần tư, và của ô trắng với ô một nửa. Cả hai phải bằng 2.
- *(c)* Chuyện gì đã xảy ra? Trên cùng một thang, phần ánh sáng thật của ô trắng là bao nhiêu?
- *(d)* Bạn ấy phải thay đổi điều gì trước bức ảnh tiếp theo?

:::

::: exercise exr:ins-dark-left {level=2 kind=computation}

Một đầu dò chỉ \qty{0.010}{V} trong bóng tối. Mẫu trắng cho \qty{1.010}{V}, và ba dung dịch cho 0,510; 0,110 và \qty{0.020}{V}.

- *(a)* Hãy tính ba độ hấp thụ theo cách đúng.
- *(b)* Hãy tính lại như thể không có số đọc tối.
- *(c)* Các dung dịch có 3, 10 và \qty{20}{mg/L}. Hãy vẽ cả hai bộ điểm. Nếu chỉ thấy bộ thứ hai, bạn sẽ nghĩ gì về chất màu?

:::

::: exercise exr:ins-gain-or-time {level=2 kind=computation}

Một tín hiệu chỉ dùng 40 trong 1024 bậc của một bộ số hoá. Bạn chỉ đủ tiền cho một trong hai thứ: một bộ khuếch đại 20 lần, hoặc một chương trình thu ánh sáng lâu gấp hai mươi lần trong một đầu dò biết cộng dồn.

- *(a)* Trong mỗi trường hợp, tín hiệu dùng bao nhiêu bậc? So với tín hiệu, một bậc lớn bao nhiêu trước đó và sau đó?
- *(b)* Trong thời gian của một lần đọc, đầu dò bắt được 400 photon. Một số đếm $N$ run khoảng $\sqrt N$ (đây là đề tài của chương sau). Trong mỗi trường hợp, tín hiệu run bao nhiêu phần trăm?
- *(c)* Bạn sẽ trả tiền cho thứ nào? Khi nào bạn chọn thứ kia?

:::

::: exercise exr:ins-dying-detector {level=2 kind=data}

Mỗi tháng, một phòng thí nghiệm đọc cùng một tấm kính xám, và đọc mẫu trắng trước nó. Số đọc tối đã được trừ sẵn.

| Tháng | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Mẫu trắng, V | 0,800 | 0,741 | 0,683 | 0,622 | 0,560 |
| Kính xám, V | 0,400 | 0,371 | 0,341 | 0,311 | 0,280 |

- *(a)* Hãy tính độ hấp thụ của tấm kính cho từng tháng.
- *(b)* Những hộp nào có thể bị ốm? Hộp nào khoẻ, và làm sao bạn biết?
- *(c)* Lúc nào các số đọc cũng run \qty{0.002}{V}. Dù vậy, sự mất mát chậm này gây thiệt hại gì?
- *(d)* Để tiết kiệm thời gian, một đồng nghiệp dùng mẫu trắng của tháng 1 cho cả năm. Đến tháng 5, người ấy viết độ hấp thụ của tấm kính là bao nhiêu?

:::

::: exercise exr:ins-six-digits {level=2 kind=context}

Một quảng cáo viết: "Máy đo bỏ túi mới của chúng tôi hiện SÁU CHỮ SỐ, nhờ bộ số hoá 24 bit. Chính xác gấp sáu lần các máy khác!" Bạn đọc cùng một cái cốc năm lần và được 0,412367; 0,409812; 0,414590; 0,411034 và 0,413275.

- *(a)* Bộ số hoá có bao nhiêu bậc?
- *(b)* Hãy tính trung bình và độ lệch chuẩn. Bạn sẽ viết bao nhiêu trong sáu chữ số?
- *(c)* Những chữ "chính xác gấp sáu lần" sai ở đâu?
- *(d)* Hãy viết hai câu hỏi cho người bán mà câu trả lời cho bạn biết nhiều hơn số chữ số.

:::

## Những bài dài hơn

::: exercise exr:ins-grey-ink {level=3 kind=derivation}

Một ô có các sọc đen và các sọc trắng. Các sọc trắng chiếm phần $w$ của bề rộng. Giấy trắng gửi lại lượng ánh sáng bằng 1, và mực gửi lại $k$.

- *(a)* Hãy suy ra $s = w + (1 - w)k$, và thử nó với $w = 0$ và $w = 1$.
- *(b)* Có người quên phần mực và lấy $w$ làm phần ánh sáng. Hãy chứng tỏ rằng sai số của người ấy, so với $w$, là $k(1-w)/w$. Ở ô nào sai số này lớn nhất? Hãy tính nó cho $w = 1/8$ và $w = 3/4$ với $k = 0{,}05$.
- *(c)* Mực loang một chút, nên mỗi sọc đen rộng thêm một đoạn $\delta$ ở cả hai bên. Các sọc lặp lại sau mỗi đoạn $p$. Hãy suy ra phần trắng mới, và tính nó cho $w = 1/8$ và $w = 1/2$ với $\delta = \qty{0.05}{mm}$ và $p = \qty{4}{mm}$.
- *(d)* Máy in làm mực loang có thể làm hỏng bài thực hành của chương này. Phép thử nào trên bức ảnh đã chụp sẽ cho thấy điều ấy? Hãy nghĩ đến các ô 1/4 và 3/4.

:::

::: exercise exr:ins-photons-in-the-eye {level=3 kind=estimation}

Bạn đang đọc trang này trên giấy. Mỗi giây có bao nhiêu photon của nó đi vào một con mắt? Hãy lấy một gian bếp đủ sáng với \qty{500}{lx} [@wikipedialux2026], nghĩa là 500 lumen trên mỗi mét vuông. Ánh sáng trắng có nhiều nhất khoảng 300 lumen cho mỗi oát [@wikipedialuminousefficacy2026]. Trang giấy có kích thước 0,21 nhân \qty{0.297}{m} và gửi lại 80 phần trăm. Con ngươi của mắt bạn rộng \qty{4}{mm} và cách trang giấy \qty{0.40}{m}.

- *(a)* Hãy ước lượng số oát ánh sáng rời trang giấy.
- *(b)* Phần nào của ánh sáng này gặp mắt bạn? Một trang giấy trắng phẳng gửi phần $a/(\pi d^2)$ vào một lỗ nhỏ có diện tích $a$ nằm thẳng trước nó ở khoảng cách $d$.
- *(c)* Hãy ước lượng số photon mỗi giây. Lấy \qty{550}{nm} cho tất cả.
- *(d)* Hãy so với micrôoát của @ex:ins-one-microwatt. Khi đọc sách, mắt bạn có phải là một đầu dò cho ánh sáng yếu không?

:::

::: exercise exr:ins-between-two-steps {level=3 kind=derivation}

Điện áp thật nằm giữa hai bậc của một bộ số hoá, ở độ cao $n + f$, với $f$ nằm giữa 0 và 1. Bộ số hoá luôn chỉ số nguyên nằm ngay *dưới* điện áp mà nó nhận được.

- *(a)* Điện áp không run. 100 lần đọc cho gì, và trung bình của chúng là bao nhiêu?
- *(b)* Bây giờ hãy thêm một độ run vào trước bộ số hoá: mỗi lần đọc được cộng thêm một lượng ngẫu nhiên, và mọi giá trị từ 0 đến một bậc đều có khả năng như nhau. Hãy chứng tỏ rằng bộ số hoá nói $n + 1$ trong phần $f$ của các lần đọc, và nói $n$ trong các lần còn lại.
- *(c)* Trung bình của hàng nghìn lần đọc là bao nhiêu? Độ run đã làm được gì?
- *(d)* Nếu cộng các số ngẫu nhiên trong *chương trình*, sau bộ số hoá, thì có được kết quả như thế không? Hãy nêu một lí do dựa vào thứ tự của các hộp.

:::

::: exercise exr:ins-two-blanks-sea-water {level=3 kind=context}

Người ta đo một kim loại trong nước biển. Đây là các số đọc:

| Trong cốc có gì | Số đọc |
| --- | ---: |
| nước tinh khiết | 0,002 |
| nước muối pha trong phòng thí nghiệm, không có kim loại | 0,011 |
| mẫu nước biển | 0,019 |

Đường chuẩn làm với kim loại trong nước tinh khiết có độ dốc 0,040 cho mỗi mg/L. Đường chuẩn làm trong nước muối có độ dốc 0,034.

- *(a)* Hãy tính nồng độ, trước hết lấy mọi thứ từ nước tinh khiết, rồi lấy mọi thứ từ nước muối.
- *(b)* Hai câu trả lời khác nhau bao nhiêu lần? Phần nào của sự khác nhau đến từ mẫu trắng, và phần nào từ độ dốc?
- *(c)* Muối để pha nước muối được lấy từ một cái túi. Bạn phải tìm hiểu điều gì về nó trước khi tin số đọc 0,011?
- *(d)* Hãy viết câu về mẫu trắng cần có trong báo cáo.

:::
