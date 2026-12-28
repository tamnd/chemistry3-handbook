---
title: Điệu múa của cả phân tử
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/01-dances-of-the-whole.md
source_hash: 3be41a1f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người nắm tay nhau và nhảy lên. Nếu một người nhảy cao hơn thì người kia cảm thấy ngay. Sau một lúc, họ tìm ra một cách để cả hai cùng nhảy theo một nhịp. Còn cách thứ hai: người này lên khi người kia xuống. Mọi kiểu khác mà họ làm đều là sự kết hợp của hai cách ấy, và không bền.

## Chuyển động giữ nguyên hình dạng {#sec:nmd-keeps-its-form}

Các nguyên tử trong phân tử lúc nào cũng nắm tay nhau. Hãy nghĩ đến một phân tử vừa bị đẩy một cái ở đâu đó. Bây giờ nó run rẩy theo một kiểu không ai tả nổi. Nhưng chuyển động hỗn loạn ấy là tổng của vài chuyển động đơn giản. Trong một chuyển động đơn giản, mọi nguyên tử đi qua vị trí nghỉ của mình vào cùng một lúc, và tất cả đều cần cùng một thời gian cho một lượt đung đưa. F1 gọi chuyển động như thế là *mode chuẩn* (@def:eig-mode). Trong tập này, chúng ta cũng nói *điệu múa*.

Điều gì làm cho điệu múa thành đặc biệt? Nó giữ nguyên hình dạng. Phân tử nước trong điệu múa ở 1595 cm⁻¹ mở ra rồi khép lại góc của mình, còn các liên kết gần như chẳng phải làm gì. Nếu không có gì quấy rầy phân tử, sau một triệu lượt đung đưa nó vẫn chỉ làm đúng việc ấy. Một liên kết đơn lẻ mà bạn đã kéo ra thì không giữ được hình dạng. Chẳng mấy chốc liên kết kia cũng chuyển động.

Bạn thấy phép cộng ấy trong @fig:nmd-by-hand. Một nguyên tử H của nước bị kéo ra khỏi chỗ của mình, rồi được thả ra. Sự đung đưa của liên kết này yếu dần, gần như dừng hẳn rồi quay lại, dù không có gì chạm vào phân tử. Điều đó trông thật lạ. Nhưng đường cong ấy là tổng của ba đường cong đều đặn, mỗi điệu múa một đường, và hai đường lớn có nhịp gần như nhau. Dao động uốn hầu như không góp phần, vì nguyên tử bị kéo dọc theo liên kết của nó.

::: figure fig:nmd-by-hand {fig=p5-06-normal-modes-by-hand width=1 interactive=normal-modes-by-hand}
Một nguyên tử H của nước đã bị kéo ra dọc theo liên kết của nó. Trên cùng: liên kết này dãn bao nhiêu trong 340 fs đầu tiên. Ba đường cong bên dưới là phần của ba điệu múa. Tất cả đều tính ra từ các lò xo của @sec:nmd-three-springs. Trong hình động, bạn chọn cách kéo cả hai nguyên tử H, và bạn thấy ba điệu múa chia nhau năng lượng ra sao.
:::

Vì thế ánh sáng quen với các điệu múa chứ không quen với các liên kết. Một sóng có một tần số thì đẩy theo một nhịp. Chuyển động có *một* nhịp mới đáp lại được. Một liên kết có hai nhịp trộn vào nhau, nên nó không phải là bạn nhảy của sóng này.

@fig:nmd-dances có các điệu múa của hai phân tử. Các mũi tên cho thấy mỗi nguyên tử đi về đâu. Ở nửa sau của lượt đung đưa, mọi mũi tên đều quay ngược lại. Oxygen trong phân tử nước cũng chuyển động, nhưng nó nặng nên chỉ xê dịch rất ít, và mũi tên của nó sẽ nấp hết sau quả cầu. Hình vẽ bỏ mũi tên ấy đi.

::: figure fig:nmd-dances {fig=p5-06-dances-of-water-and-co2 width=1 interactive=dances-of-water-and-co2}
Ba điệu múa của nước và bốn điệu múa của carbon dioxide, tính ra từ các khối lượng và các lò xo của @sec:nmd-tables và @sec:nmd-three-springs. Các mũi tên quá dài: gấp mười lần với nước, gấp ba mươi lần với dao động kéo dãn của carbon dioxide và gấp mười lăm lần với dao động uốn của nó. Các vị trí tính bằng cm⁻¹ là số đo [@nistwatervib2026] [@nistco2vib2026]. Trong hình động, bạn chọn một điệu múa, đưa phân tử đi hết lượt đung đưa và xoay nó.
:::

Các cái tên trong bảng đến từ những bức hình này. Trong $\nu_1$ của nước, cả hai liên kết cùng dài ra, "cùng nhịp". Trong $\nu_2$, góc mở ra rồi khép lại. Trong $\nu_3$, liên kết này dài ra khi liên kết kia ngắn lại, "ngược nhau". Các số 1, 2 và 3 chỉ là tên gọi, và bảng không xếp chúng theo năng lượng.

::: remark rem:nmd-enlarged (Chuyển động lớn đến đâu?)
Ở trạng thái thấp nhất, liên kết O-H của nước thay đổi độ dài khoảng 7 pm về mỗi phía, và nó dài 96 pm. Vậy một hình vẽ đúng tỉ lệ sẽ hầu như không cho thấy gì. Mọi hình vẽ của chương này đều nói chuyển động đã được phóng lớn bao nhiêu lần.
:::

## Đếm trước khi nhìn {#sec:nmd-count}

Có bao nhiêu điệu múa? F7 đã cho câu trả lời và cách chứng minh (@der:wig-three-n-minus-six). Chúng ta nhắc lại trong một dòng, vì ngày nào bạn cũng sẽ cần.

::: figure fig:nmd-nine {fig=p5-06-nine-arrows-for-three-atoms width=1}
Ba nguyên tử có chín mũi tên. Ba mũi tên mang cả phân tử đi chỗ khác, ba làm nó quay, và ba là điệu múa.
:::

::: law law:nmd-count (Số điệu múa) {lean="none: nhắc lại từ F7, nơi có cách chứng minh"}
Một phân tử có $N$ nguyên tử thì có
$$ 3N - 6 \ \text{điệu múa, hoặc}\ 3N - 5\ \text{khi mọi nguyên tử nằm trên một đường thẳng.} $$ {#eq:nmd-count}
Mỗi điệu múa được đếm một lần. Khi hai điệu múa có cùng một tần số do hình dạng của phân tử, bảng chỉ in một số cho chúng, nhưng chúng là hai.

*Bằng chứng:* cách suy ra trong F7, và phổ đo được của hàng nghìn chất khí nhỏ.
:::

::: example ex:nmd-count-five (Năm phân tử)
| Phân tử | Số nguyên tử | Trên một đường thẳng? | Số điệu múa |
| --- | ---: | --- | ---: |
| nước, $\ce{H2O}$ | 3 | không | 3 |
| carbon dioxide, $\ce{CO2}$ | 3 | có | 4 |
| ammonia, $\ce{NH3}$ | 4 | không | 6 |
| methane, $\ce{CH4}$ | 5 | không | 9 |
| benzene (benzen), $\ce{C6H6}$ | 12 | không | 30 |

*Nhìn lại.* Benzene có 12 liên kết và 30 điệu múa. Chỉ riêng phép đếm đã cho bạn biết rằng điệu múa không phải là tính chất của một liên kết.
:::

Vì sao carbon dioxide có nhiều hơn nước một điệu múa, với cùng số nguyên tử? Một phân tử thẳng chỉ quay được theo hai cách. Quay quanh chính đường thẳng của nó thì không nguyên tử nào chuyển động (@fig:nmd-straight). Con số không dùng cho việc quay để lại chỗ cho thêm một điệu múa. Dao động uốn của carbon dioxide có thể đi lên và xuống, hoặc đi về phía bạn và ra xa bạn. Đó là hai điệu múa có cùng một tần số, 667 cm⁻¹.

::: figure fig:nmd-straight {fig=p5-06-straight-molecule-has-one-more width=1}
Trái: carbon dioxide quay quanh chính đường thẳng của nó. Không nguyên tử nào đi đâu cả. Phải: dao động uốn, nhìn theo hai hướng. Đó là hai điệu múa.
:::

## Ánh sáng thấy được điệu múa nào? {#sec:nmd-seen}

Không phải điệu múa nào cũng cho một vạch hồng ngoại. Bạn biết lí do từ Chương 2: lưỡng cực phải thay đổi trên đường đi. F7 nói được điều này cho từng phân tử mà không cần phép tính (@prop:see-raman đứng cạnh đó cho loại ánh sáng kia). Với hai phân tử của chúng ta, bạn chỉ cần nhìn các bức hình.

*Nước.* Nó có một lưỡng cực chỉ dọc theo đường giữa. Điệu múa cùng nhịp và dao động uốn làm lưỡng cực dài ra và ngắn lại, còn điệu múa thứ ba làm nó nghiêng đi. Cả ba đều làm lưỡng cực thay đổi, nên cả ba đều cho một vạch. Chúng không mạnh như nhau. Dao động uốn có độ mạnh 62,5 km/mol, điệu múa ngược nhau 41,7, và điệu múa cùng nhịp chỉ 2,9 [@cccbdbfundamentals2022].

*Carbon dioxide.* Lúc nghỉ nó không có lưỡng cực. Khi cùng nhịp, cả hai nguyên tử oxygen cùng đi ra. Hai nửa vẫn bằng nhau, và vẫn không có lưỡng cực. Điệu múa này tối trong ánh sáng hồng ngoại. Khi ngược nhau, nửa trái và nửa phải khác nhau, và một lưỡng cực đi qua đi lại. Đó là vạch mạnh ở 2349 cm⁻¹. Dao động uốn đẩy carbon ra khỏi đường thẳng, và một lưỡng cực nhỏ đứng ngang phân tử. Đó là vạch ở 667 cm⁻¹, vạch giữ ấm cho Trái Đất (Chương 13).

Điệu múa tối với ánh sáng hồng ngoại vẫn có mặt. Nó vẫn nhận phần nhiệt của mình, và một loại ánh sáng khác nhìn thấy nó (Chương 7).

::: figure fig:nmd-check-count {fig=p5-06-check-count width=1}
Cho phần tự kiểm tra: năm phân tử và năm số đếm. Một trong các số đếm bị sai.
:::

::: check chk:nmd-count (Tự kiểm tra)
1. Số đếm nào trong @fig:nmd-check-count bị sai, và số đúng là bao nhiêu?
2. Ethyne (axetilen), $\ce{HCCH}$, có bốn nguyên tử trên một đường thẳng. Nó có bao nhiêu điệu múa? Còn formaldehyde (fomanđehit), $\ce{H2CO}$, có bao nhiêu?
3. Một học sinh nói: "Vạch ở 3657 là liên kết O-H bên trái, còn vạch ở 3756 là liên kết O-H bên phải." Thí nghiệm nào với một tấm gương, làm trên giấy, cho thấy điều này không thể đúng?
:::
