---
title: Đối tác cùng loại
source: content/P9-photochemistry/06-putting-out-the-light/05-partners-of-their-own-kind.md
source_hash: 5cae04be
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một quan sát lạ. Một dung dịch pyrene loãng trong toluene cho ánh sáng từ 350 đến 425 nm, trong vùng tím và ngay bên ngoài vùng ta nhìn thấy. Làm dung dịch đậm hơn, và không có gì mới vào cốc. Thế mà một dải ánh sáng mới lớn dần quanh 475 nm, trong vùng xanh lam [@li2025pyrene]. Ai phát ra nó?

## Phân tử này dập tắt phân tử sinh đôi của nó {#sec:qch-twins}

Đến giờ, đối tác là một chất khác. Nhưng một phân tử cũng có thể gặp một phân tử cùng loại với mình. Trong một dung dịch đậm, đối tác thường gặp nhất của một pyrene kích thích là một pyrene đang ngủ.

Khi hai phân tử này gặp nhau, chúng làm một điều mà hai phân tử đang ngủ không bao giờ làm. Chúng nằm áp phẳng lên nhau và *giữ lấy nhau*. Bây giờ sự kích thích thuộc về cả hai. Sau một thời gian, cặp này cho ánh sáng của nó đi, cả hai lại ngủ, và vào khoảnh khắc ấy không còn gì giữ chúng nữa. Chúng bay ra xa nhau.

::: figure fig:qch-excimer {fig=p9-06-two-molecules-one-glow width=1}
Năng lượng theo khoảng cách, hình vẽ phác. Ở đây trục sang phải là thật. Đường cong dưới thuộc về hai phân tử đang ngủ: nó không có thung lũng, và chúng đẩy nhau ra. Đường cong trên thuộc về một cặp có một ngôi sao: nó có một thung lũng. Ánh sáng từ thung lũng (mũi tên ngắn) có ít năng lượng hơn ánh sáng của một phân tử (mũi tên dài).
:::

@fig:qch-excimer giải thích ba điều cùng một lúc.

- *Ánh sáng mới đỏ hơn.* Cặp đã cho đi một phần năng lượng khi nó rơi vào thung lũng. Và nó không đáp xuống đáy, mà đáp xuống sườn dốc của đường cong dưới.
- *Dải mới không có bậc.* Dải của một phân tử có các đỉnh vì nó kết thúc trên các bậc, tức là các dao động của trạng thái cơ bản (@sec:jab-three-doors). Một sườn dốc không có bậc. Vậy ánh sáng của cặp là một ngọn đồi rộng.
- *Bạn không thể tìm thấy cặp này trước khi có ánh sáng.* Ở dưới không có thung lũng. Không thể mua được một chai chất ấy.

Một đôi như thế có tên riêng.

::: definition def:qch-excimer (Excime) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **excime** là một cặp gồm hai phân tử hoặc hai nguyên tử cùng loại, chỉ giữ lấy nhau chừng nào nó còn bị kích thích. Với hai đối tác khác nhau, nó gọi là một *exciplex*. Ánh sáng của nó có bước sóng dài hơn ánh sáng của riêng một phân tử kích thích, và dải ấy không có bậc.
:::

Từ này là dạng ngắn của *excited dimer*, nghĩa là cặp đôi bị kích thích. Trong cách nói hằng ngày, nhiều người gọi cả hai trường hợp là excime [@wikipediaexcimer2026].

Bao nhiêu năng lượng bị mất dọc đường? Một mol photon 374 nm mang 320 kJ, và một mol photon 475 nm mang 252 kJ (@eq:mea-mole-of-photons). Hiệu 68 kJ/mol đã đi thành nhiệt. Một phần được cho đi khi hai phân tử đến với nhau, phần kia khi chúng bay ra xa nhau.

::: figure fig:qch-second-band {fig=p9-06-second-band-grows width=1}
Một dải thứ hai lớn dần theo nồng độ như thế nào. Đây là hình vẽ phác chứ không phải một phép đo: chỉ có hai vị trí, 374 và 475 nm, lấy từ nghiên cứu về pyrene trong toluene [@li2025pyrene]. Các đường cong được vẽ với cùng một độ cao ở đỉnh thứ nhất.
:::

## Khi nào hai phân tử sinh đôi gặp nhau? {#sec:qch-when-twins-meet}

Cặp này cần một cuộc gặp trong đời của ngôi sao. Vậy mọi điều trong các mục trước vẫn đúng, và chất dập tắt là chính chất màu.

::: example ex:qch-when-do-twins-meet (Dung dịch phải đậm đến đâu?)
*Câu hỏi.* Pyrene trong toluene phát sáng trong 332 ns khi không có không khí. Khi có không khí trong chất lỏng, nó chỉ còn một phần mười bảy, khoảng 20 ns. Ở nồng độ nào thì một nửa số pyrene kích thích gặp một phân tử sinh đôi?

*Ta cần gì.* Một hằng số tốc độ cho cuộc gặp. Toluene loãng hơn nước, nên giới hạn ở đó cao hơn một chút. Chúng tôi lấy số tròn $1 \times 10^{10}$ L/(mol s), và chúng tôi nói rõ rằng đó là một phỏng đoán.

*Tính.* Một nửa số phân tử gặp nhau khi $k_\mathrm{q}\tau_0[\mathrm{Q}] = 1$, như với mọi đối tác khác. Khi không có không khí

$$ [\mathrm{Q}] = \frac{1}{(1 \times 10^{10}\ \mathrm{L/(mol\,s)})(332 \times 10^{-9}\ \mathrm{s})} = \qty{3.0}{} \times 10^{-4}\ \mathrm{mol/L} . $$

Đó là 0,3 mmol/L. Khi có không khí, thời gian sống ngắn hơn 17 lần, nên dung dịch phải đậm hơn 17 lần, khoảng 5 mmol/L.

*Nhìn lại.* Nghiên cứu ấy làm việc với không khí trong cốc, và nó thấy dải thứ hai từ khoảng 0,03 mmol/L. Theo phép tính của chúng ta, ở đó cứ 1000 phân tử kích thích thì chỉ có 6 phân tử gặp một phân tử sinh đôi. Làm sao thấy được ít như thế? Vì ở 475 nm không có gì khác phát sáng. Một ánh đèn nhỏ thì dễ thấy trong một căn phòng tối.
:::

Đây cũng là một lời cảnh báo. Một nhà hoá học muốn có dung dịch sáng thì cho thêm chất màu, và từ một điểm nào đó, sự phát sáng tính cho mỗi phân tử lại *yếu đi*. Chất màu tự dập tắt chính nó. (Một dung dịch đậm còn nuốt ánh sáng của chính mình, đó là một lí do khác, và nhìn từ ngoài thì giống hệt: @sec:qyd-what-was-measured.)

## Nó dùng để làm gì {#sec:qch-excimer-uses}

**Một ngọn đèn có trạng thái dưới trống không.** Trong một cái bình, xenon và chlorine không tạo thành phân tử nào. Nhưng một cặp kích thích của hai chất này thì giữ lấy nhau, và nó cho ánh sáng tử ngoại 308 nm. Rồi nó rời ra. Vậy không bao giờ có cặp nào đang ngủ để nhận lại ánh sáng, và chính điều này giúp cho một laser. Các máy laser và đèn loại này đang được dùng, với 248 nm cho krypton và fluorine và 193 nm cho argon và fluorine [@wikipediaexcimer2026]. Nói cho chặt chẽ, cả ba đều là exciplex. Chúng nằm trong những cỗ máy kín, và người được đào tạo làm việc với chúng.

**Một dấu hiệu cho biết hai chỗ ở gần nhau.** Gắn vào hai chỗ của một phân tử lớn mỗi chỗ một pyrene. Nếu dải thứ hai xuất hiện, hai chỗ ấy đã đến gần nhau. Nếu chỉ có dải thứ nhất, chúng ở xa nhau [@wikipediaexcimer2026]. Cách này phân biệt gần với xa, và chỉ thế thôi. Chương sau có một cái thước tốt hơn.

::: check chk:qch-new-band
Hai chất màu tự nghĩ ra, E và F, có thêm một dải thứ hai khi dung dịch đậm (@fig:qch-check-new-band).

1. Với một trong hai chất, ánh sáng *bị hấp thụ* cũng đã thay đổi. Điều này cho bạn biết gì về lúc cặp được tạo thành?
2. Chất màu nào trong hai chất có một excime?
3. Một người bạn nói về chất màu E: "Có lẽ trong chai có một chất bẩn phát sáng ở 490 nm." Nếu bạn ấy đúng, dải thứ hai sẽ ra sao khi bạn pha loãng dung dịch mười lần? Còn nếu đó là một excime thì sao?
:::

::: figure fig:qch-check-new-band {fig=p9-06-check-new-band width=1}
Cho @chk:qch-new-band. Ở trên là ánh sáng bị hấp thụ, chia cho số phân tử. Ở dưới là sự phát sáng với đỉnh thứ nhất cao như nhau. Mọi đường cong đều tự nghĩ ra.
:::
