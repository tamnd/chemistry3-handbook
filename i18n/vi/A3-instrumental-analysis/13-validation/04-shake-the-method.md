---
title: Lắc thử phương pháp
source: content/A3-instrumental-analysis/13-validation/04-shake-the-method.md
source_hash: f74cd3bd
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một ngày nóng ở một thành phố khác {#sec:vad-hot-day}

Công thức đo caffeine trong trà của bạn chạy tốt. Bạn gửi nó cho một người bạn ở thành phố khác. Cột của chị lấy từ một hộp khác, phòng của chị ấm, và cái lọc của chị là của nhà sản xuất khác. Chị làm đúng mọi điều bạn viết, và chị được ít caffeine hơn bạn. *Bạn đã quên viết điều gì?*

Bạn không biết rằng điều đó quan trọng. Không ai viết ra được mọi thứ. Nhưng bạn có thể tìm ra trước khi gửi công thức đi. Bạn tự gây ra những thay đổi nhỏ của chị, một cách cố ý, trên một mẫu mà bạn biết rõ.

::: definition def:vad-robustness (Độ vững) {lean="none: định nghĩa một tính chất của phương pháp"}
**Độ vững** của một phương pháp là khả năng cho cùng một kết quả khi trong đó có những thứ nhỏ thay đổi mà không ai giữ yên hoàn toàn được.
:::

Độ vững không có con số riêng của nó. Báo cáo về nó là một danh sách: những thứ này được phép thay đổi chừng này, còn thứ kia thì không được.

A1 đã tìm ra mẹo đầu tiên cho một danh sách như thế. Ở @ex:qua-four-runs, bốn lượt đã trả lời ba câu hỏi. Bây giờ có bảy câu.

## Hết công tắc này đến công tắc khác {#sec:vad-one-at-a-time}

Đây là bảy thứ trong công thức cho trà. Hãy coi mỗi thứ là một công tắc có hai vị trí, vị trí thường dùng và vị trí đã đổi đi một chút.

::: figure fig:vad-one-at-a-time {fig=a3-13-one-at-a-time width=1}
Bảy công tắc, gạt từng cái một. Trong lượt thứ nhất, tất cả đứng ở vị trí thường dùng. Trong mỗi lượt khác, một công tắc được đổi.
:::

Cách đơn giản là làm một lượt với mọi thứ như thường, rồi bảy lượt, mỗi lượt một thay đổi (@fig:vad-one-at-a-time). *Cách ấy có gì sai?*

Không có gì sai. Nó chỉ yếu. Giả sử một lượt phân tán 2 mg/L. Tác động của cái lọc là hiệu của *hai* kết quả, nên nó phân tán $\sqrt 2 \times 2 = 2{,}8$ mg/L. Sáu kết quả còn lại không biết gì về cái lọc. Chúng tốn nhiều tiền, mà không được dùng đến.

## Tám lượt, và mỗi kết quả được dùng bảy lần {#sec:vad-eight-runs}

Hãy đổi nhiều công tắc cùng một lúc, nhưng theo một kế hoạch (@fig:vad-eight-runs).

::: figure fig:vad-eight-runs {fig=a3-13-eight-runs width=1}
Kế hoạch. Dấu cộng là vị trí thường dùng, dấu trừ là vị trí đã đổi. Mỗi hàng có bốn dấu mỗi loại. Hàng cuối là các kết quả của một mô hình, tính bằng mg/L.
:::

Hãy nhìn hai hàng, chẳng hạn A và B. Trong bốn lượt mà A như thường, B có hai lần như thường và hai lần đã đổi. Trong bốn lượt mà A đã đổi, B cũng thế. Vậy khi bạn so bốn lượt này với bốn lượt kia, B nặng như nhau ở cả hai bên, và nó mất đi. Điều này đúng với mọi cặp hàng. Hãy kiểm tra thêm một cặp nữa.

::: law law:vad-eight-runs (Bốn chọi bốn) {lean="none: trung bình của bốn số trừ trung bình của bốn số, trong một kế hoạch có các hàng cân bằng"}
Trong một kế hoạch cân bằng có tám lượt, tác động của một công tắc là
$$ E = \frac{\text{tổng bốn kết quả ở dấu cộng} - \text{tổng bốn kết quả ở dấu trừ}}{4} . $$ {#eq:vad-effect}
Nếu một lượt phân tán $s$ thì tác động phân tán $s/\sqrt 2$. Tác động của các công tắc phải cộng được với nhau.
:::

::: example ex:vad-seven-in-eight (Cái lọc và sáu thứ kia)
Các kết quả của mô hình là 99,1; 96,3; 97,4; 100,3; 96,0; 99,9; 101,2 và 97,4 mg/L.

*Cái lọc, hàng G.* Nó như thường trong các lượt 1, 4, 6 và 7. Tổng là 400,5. Bốn lượt còn lại cho 387,1. Vậy $E = 13{,}4/4 = 3{,}35$ mg/L. Với cái lọc kia, bạn tìm được ít hơn khoảng 3 mg/L.

*Nhiệt độ, hàng B.* Nó như thường trong các lượt 1, 2, 5 và 6. Các tổng là 391,3 và 396,3, và $E = -1{,}25$ mg/L.

*Tác động nào là thật?* Một lượt phân tán 2 mg/L, nên một tác động phân tán $2/\sqrt2 = 1{,}4$ mg/L. Ta lấy hai lần số ấy làm ranh giới, 2,8 mg/L. Cái lọc vượt ranh giới. Nhiệt độ thì không, và năm thứ còn lại cũng không (@fig:vad-which-count).

*Đã chứng tỏ được là do cái lọc chưa?* Chưa. Với bảy tác động, riêng ngẫu nhiên đã vượt một ranh giới như thế ở 28 trong 100 kế hoạch mà không thứ nào có ảnh hưởng gì. Bạn biết chuyện này từ bốn con số của buổi sáng (@ex:vad-false-alarm). Cái lọc là một lí do tốt để nhìn lại lần nữa.
:::

::: figure fig:vad-four {fig=a3-13-four-against-four interactive=shake-seven-things width=1}
Tác động của cái lọc, lấy từ tám kết quả. Bốn chấm đặc là cái lọc thường dùng, bốn chấm rỗng là cái lọc kia. Hai đường là trung bình của chúng. Một mô hình.
:::

Vì sao nó tốt đến thế? Vì mỗi tác động là trung bình của bốn số trừ trung bình của bốn số, và cả tám kết quả làm việc cho từng câu hỏi trong bảy câu. Muốn chắc chắn bằng như vậy bằng cách gạt từng công tắc một, bạn phải làm mỗi lượt ở @fig:vad-one-at-a-time bốn lần. *Tám lượt làm được việc của 32 lượt.*

::: figure fig:vad-which-count {fig=a3-13-which-effects-count width=1}
Bảy tác động của mô hình. Dải màu xám là hai lần độ phân tán của một tác động. Chỉ cái lọc nằm ngoài dải ấy.
:::

## Điều mà kế hoạch giấu đi {#sec:vad-hidden-pairs}

Một món quà lớn như thế có cái giá của nó. Hãy nhìn @fig:vad-eight-runs lần nữa và nhân các dấu của hàng A với các dấu của hàng B, từng lượt một. Cộng nhân cộng là cộng, cộng nhân trừ là trừ. Bạn được hàng D.

Vậy nếu A và B *chỉ khi đi cùng nhau* mới gây ra điều gì thì điều ấy hiện ra như một tác động của D. Chẳng hạn, một cái cột ấm tự nó có thể vô hại, thêm một ít dung môi thứ hai tự nó cũng có thể vô hại, nhưng cả hai cùng lúc có thể đẩy hai pic nhập làm một. Khi ấy kế hoạch đổ lỗi cho nhầm công tắc.

Mỗi công tắc có ba cặp như thế đứng sau lưng. Với cái lọc, đó là A với F, B với E, và C với D.

Vì thế kế hoạch là một cái lưới chứ không phải một sự chứng tỏ. Nó cho bạn biết công tắc nào đáng nhìn lần thứ hai. Sau đó bạn làm theo cách đơn giản: vài lượt chỉ đổi mỗi công tắc ấy. Ở @fig:vad-four, bạn có thể cho hai công tắc A và B một tác động chung và xem nó rơi vào đâu.

Còn một điều kiện nữa. Con số $s$ phải lấy từ chỗ khác, từ những lần đo lặp lại mà bạn đã làm trước đó. Tám kết quả mà có bảy tác động và một trung bình thì không còn lại gì cho độ phân tán.

## Một phương pháp thật bị lắc thử {#sec:vad-coffee}

Có ai làm việc này không? Một nhóm nghiên cứu ở Brazil dựng một phương pháp đo caffeine và hai chất khác trong cà phê, và thử bảy thay đổi trong tám lượt [@dasilva2025]. Họ đổi tỉ lệ pha dung môi, nhiệt độ của cột, dòng chảy, bước sóng, nhà sản xuất của một dung môi, loại acid và lượng acid.

::: experiment xp:vad-coffee (Bảy thay đổi và ba chất)
Với mỗi chất trong ba chất, họ nhìn hai điều: thời gian của pic và diện tích của nó [@dasilva2025]. Như thế là $7 \times 6 = 42$ tác động. Với mỗi tác động, họ tính một giá trị P (@def:two-p-value) và gọi tác động là thật nếu giá trị ấy dưới 0,05.

Trong 42 giá trị có hai giá trị dưới 0,05. Cả hai thuộc về bước sóng: một cho *diện tích* của caffeine, 0,013, và một cho *thời gian* của 5-caffeoylquinic acid, 0,032. Các tác giả kết luận rằng phương pháp vững, trừ bước sóng.
:::

::: figure fig:vad-forty-two {fig=a3-13-forty-two-tests width=1}
42 giá trị P của phương pháp đo cà phê. Hai chấm sẫm nằm phía dưới ranh giới 0,05. Số liệu của [@dasilva2025].
:::

*Bạn có tin cả hai không?*

::: example ex:vad-forty-two (Hai trong 42)
Giả sử không thay đổi nào gây ra điều gì. Khi ấy mỗi phép thử vẫn rơi xuống dưới 0,05 với xác suất 1 trên 20 (@sec:two-twenty-tests). Từ 42 phép thử, ta dự đoán có $42 \times 0{,}05 = 2{,}1$ lần trúng giả. Họ tìm được 2.

Vậy số lần trúng không chứng tỏ được gì. Ta cần đến hoá học. Bước sóng được đặt ở đầu dò, *phía sau* cột. Nó quyết định một chất lấy đi bao nhiêu ánh sáng, nên nó có thể làm diện tích thay đổi. Nó không thể làm thay đổi thời điểm một chất rời khỏi cột, vì lúc ấy chất đã ra ngoài rồi. Vậy lần trúng về thời gian rất có thể là giả. Lần trúng về diện tích có lí do chắc chắn.
:::

Nói thế không phải để chê trách các tác giả. Họ công bố cả 42 con số, và nhờ vậy ai cũng làm được phép tính này. Với một bài báo chỉ nói "vững" thì không ai làm được.

::: check chk:vad-find-the-effect
Ở @fig:vad-check-effect, kế hoạch của @fig:vad-eight-runs được dùng cho một phương pháp khác. Một lượt phân tán 1 mg/L.

1. Công tắc nào có tác động? Hãy tính nó.
2. Ranh giới, tức hai lần độ phân tán của một tác động, là bao nhiêu?
3. Những cặp công tắc nào cũng có thể đã tạo ra đúng bức tranh ấy?
:::

::: figure fig:vad-check-effect {fig=a3-13-check-find-the-effect width=1}
Câu hỏi kiểm tra. Tám kết quả của một phương pháp khác theo cùng kế hoạch ấy, tính bằng mg/L. Các con số do chúng tôi đặt ra.
:::
