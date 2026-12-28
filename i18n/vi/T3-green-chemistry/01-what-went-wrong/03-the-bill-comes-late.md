---
title: Hoá đơn đến muộn
source: content/T3-green-chemistry/01-what-went-wrong/03-the-bill-comes-late.md
source_hash: 2f32a7ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong mọi câu chuyện này, cái lợi đến ngay còn cái hại đến muộn. Có phải là không may không? Không. Đằng sau có một cỗ máy, và bạn tính toán được với nó. Đó là một kho chứa có một cái lỗ nhỏ.

## Cơn mưa chậm {#sec:www-slow-rain}

::: figure fig:www-rain-as-a-slow-broom {fig=t3-01-rain-as-a-slow-broom width=1}
Mưa như một cây chổi chậm. Một bãi đất rộng một hecta có 1000 ô vuông, mỗi ô là một tấn. Mưa của một năm mang đi một phần trăm của một ô.
:::

::: example ex:www-rain-through-a-dump (Mưa quét bao lâu?)
*Câu hỏi.* Một hecta đất chứa 1000 t một chất. Mỗi năm có 0,20 m nước mưa thấm qua, và mỗi lít mang đi 5 mg. Kho chứa này còn được bao lâu? Các con số là do chúng tôi tự nghĩ ra.

*Trước hết là một câu.* Con số 5 mg trong mỗi lít sẽ không giữ mãi. Gần đến cuối, lượng thoát ra ít hơn, nên câu trả lời của chúng ta quá ngắn chứ không quá dài.

*Nước.* Một hecta là 10 000 m². Vậy mỗi năm có $10\,000\times 0{,}20 = 2000$ m³ thấm qua, tức là hai triệu lít.

*Chất.* Hai triệu lít, mỗi lít 5 mg, mang đi 10 kg.

*Thời gian.* $1\,000\,000\ \mathrm{kg} / 10\ \mathrm{kg}$ mỗi năm cho 100 000 năm.

*Nhìn lại.* Đây là câu hỏi của @fig:www-look-here-first và của phần dự đoán. Phần lớn mọi người nói 1000 năm. Ta cảm thấy cơn mưa, mà không cảm thấy một miligam.
:::

Một trăm nghìn năm trước, trên hành tinh này chưa có thị trấn nào. Tin tốt là 10 kg mỗi năm thì ít. Tin xấu là thế cũng đủ rồi. Giả sử giới hạn cho nước uống là 0,01 mg trong một lít, một giá trị tự nghĩ ra. Khi ấy 10 kg đưa một *triệu* mét khối nước lên đến giới hạn. Đó là lượng nước mà 20 000 người dùng trong một năm, với 140 L mỗi ngày.

Vậy một kho chứa rò chậm có hai bộ mặt. *Tỉ lệ* thoát ra thì bé tí, và trông như là an toàn. *Khối lượng* thoát ra thì cứ thế tiếp tục, và người ta uống chính cái khối lượng ấy. Ngoài ra, các chất thật còn bám vào đất sét, hoặc vi sinh vật ăn chúng, và khi đó lượng đến nơi ít hơn. E2 có cả hai chuyện này (@sec:wst-floor).

## Một ngăn kéo đầy đồ cũ {#sec:www-drawer}

Bãi thải thì chỉ đầy một lần. Phần lớn các kho chứa lại khác: ta đổ thêm vào mỗi ngày mà không để ý. Tất cả tủ lạnh của một nước gộp lại là một kho chất khí làm lạnh. Tất cả các bức tường có lớp xốp cũng là một kho, và mọi đường ống, mọi viên pin, mọi khung cửa sổ có sơn cũng vậy.

Giả sử mỗi năm một nhà máy đưa $a$ tấn vào sử dụng. Giả sử mỗi năm một tỉ lệ $k$ của lượng đang dùng thoát ra, qua những chỗ rò và trên bãi rác. Khi ấy kho chứa của năm sau là

$$ S_{n+1} = (1-k)\,S_n + a . $$ {#eq:www-store}

Đó là cái bồn ở đầu chương này. Kho chứa lớn lên cho đến khi lượng thoát ra bằng lượng đi vào. Điều đó xảy ra tại $S = a/k$.

::: figure fig:www-a-store-with-a-hole {fig=t3-01-www-a-store-with-a-hole width=1 interactive=www-a-store-with-a-hole}
Một kho chứa nhận 1000 t mỗi năm trong 30 năm và mỗi năm mất 3 phần trăm lượng bên trong. Tính theo @eq:www-store. Trong hình động, bạn chọn độ rò và năm cuối cùng còn đổ vào.
:::

::: example ex:www-drawer-of-old-things (Ngăn kéo)
*Câu hỏi.* Một nhà máy làm ra 1000 t một chất khí mỗi năm trong 30 năm. Tất cả đi vào máy móc, và mỗi năm 3 phần trăm lượng khí trong máy móc thoát ra. Rồi nhà máy đóng cửa. Trong máy móc còn bao nhiêu?

*Trước hết hãy đoán.* Sau 30 năm, nhà máy đã làm ra 30 000 t. Độ rò 3 phần trăm nghe thì nhỏ. Vậy là gần như còn tất cả?

*Phép tính.* Từ @eq:www-store với kho lúc đầu trống,
$$ S_{30} = \frac{a}{k}\left(1-(1-k)^{30}\right) = \frac{1000\ \mathrm{t}}{\qty{0.03}{}}\,(1 - \qty{0.401}{}) \approx \qty{20000}{}\ \mathrm{t} . $$

*Câu trả lời.* Khoảng 20 000 t còn trong máy móc, và 10 000 t đã thoát ra.

*Nhìn lại.* Trong năm đầu tiên sau khi nhà máy đóng cửa, 3 phần trăm của 20 000 t thoát ra. Đó là 600 t, nhiều hơn bất cứ năm nào trước đó. *Đúng ngày nhà máy đóng cửa, lượng rò là lớn nhất.*
:::

::: figure fig:www-last-factory-closed {fig=t3-01-last-factory-closed width=1}
Lượng làm ra mỗi năm và lượng thoát ra mỗi năm, với nhà máy của @ex:www-drawer-of-old-things. Đây là kết quả tính.
:::

Hãy nhìn thật lâu vào @fig:www-last-factory-closed, vì nó giải thích nhiều dòng tít buồn. "Chất này bị cấm mười năm rồi mà vẫn còn trong không khí!" Tất nhiên là phải còn. Lệnh cấm đã khoá cái vòi. Cái bồn thì cạn theo thời gian của riêng nó: với 3 phần trăm mỗi năm, cứ 23 năm nó mới vơi đi một nửa.

Và hãy xem điều đó có nghĩa gì với người thiết kế. Hành động sớm đáng giá hơn hành động mạnh tay. Độ rò nhỏ đi một nửa thì giữ được nhiều hơn trong kho, và chỉ dời hoá đơn sang ngày khác. Một nhà máy không bao giờ khởi động thì không để lại kho nào cả.

## Hai loại độ trễ {#sec:www-two-delays}

Giữa lần dùng đầu tiên và quy định là nhiều năm. Những năm ấy có hai chủ khác nhau.

::: figure fig:www-delays-side-by-side {fig=t3-01-delays-side-by-side width=1}
Bốn vụ việc trên một trục: từ lần dùng đầu tiên đến dấu hiệu đầu tiên, và từ đó đến quy định. Ở đâu lúc bắt đầu dùng chỉ biết gần đúng, thanh bắt đầu bằng một mép nét đứt. Các năm có trong bài và trong phần ghi chú.
:::

Phần thứ nhất là *độ trễ trong lòng đất*. Chất cần có thời gian để leo lên, để rò ra, để tích lại trong mỡ. Không cuộc họp nào làm nó nhanh hơn.

Phần thứ hai là *độ trễ trong đầu óc*. Có người đã thấy một dấu hiệu, rồi mất nhiều năm dấu hiệu ấy mới được tính đến. Người ta cần một bằng chứng, một bằng chứng thứ hai, một đạo luật, và một ngày để luật bắt đầu có hiệu lực.

::: example ex:www-years-between (Hai độ trễ từ bốn cái mốc)
*Câu hỏi.* Bãi đất đổi chủ năm 1953, và năm 1978 các gia đình đầu tiên dọn đi. Lời cảnh báo về các chất khí đến vào năm 1974, và hiệp ước vào năm 1987. Mỗi chuyện mất bao lâu, và đó là loại độ trễ nào?

*Bãi đất.* $1978 - 1953 = 25$ năm. Phần lớn thời gian ấy chất thải còn đang trên đường đi, nên phần nhiều là độ trễ trong lòng đất. Nhưng người ta đã gặp cái hố từ năm 1954. Vậy bên trong còn giấu một độ trễ trong đầu óc.

*Các chất khí.* $1987 - 1974 = 13$ năm. Khoảng này bắt đầu bằng một lời cảnh báo, nên tất cả đều là độ trễ trong đầu óc.

*Nhìn lại.* Không phải lúc nào cũng dễ vạch ranh giới giữa hai loại. Khi thử vạch, bạn phải nói cái gì được coi là dấu hiệu, và ai đã thấy nó. Việc ấy đáng công.
:::

Mười ba năm có lâu không? E2 đã cảnh báo bạn về con số này, và lời cảnh báo ấy vẫn đúng ở đây (@sec:jdg-late). Chúng tôi chọn những vụ mà dấu hiệu là đúng. Năm 1974 còn có những dấu hiệu khác, và vài dấu hiệu chẳng dẫn đến đâu. Vì thế đừng cười độ trễ trong đầu óc. Hãy hỏi cái gì làm nó ngắn lại: một người có nhiệm vụ phải nhìn, một ngày mà người ấy phải nhìn lại, và một con số đã viết ra từ trước.

Chì trong xăng không có thứ nào trong ba thứ ấy, và độ trễ của nó là dài nhất.

::: figure fig:www-check-read-the-delay {fig=t3-01-check-read-the-delay width=1}
Cho câu 2. Khối lượng của một chất đang dùng, và tác hại mà người ta đo được. Cả hai đường cong đều do chúng tôi tự nghĩ ra.
:::

::: check chk:the-bill-comes-late
1. Một kho chứa mất 2 phần trăm mỗi năm. Suốt nhiều thế kỉ, mỗi năm nó nhận 500 t. Nó chứa bao nhiêu?
2. Trong @fig:www-check-read-the-delay, điểm P là lúc đầu tiên có thể đo được tác hại. Khi ấy đã có bao nhiêu chất đang dùng? Lúc cuối cùng còn quay lại được với giá rẻ là lúc nào?
3. "Từ lúc cấm đến nay đã mười năm, mà con số hầu như không giảm. Vậy lệnh cấm không có tác dụng." Hãy trả lời bằng hai câu.
:::
