---
title: Cái cửa sổ
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/03-the-window.md
source_hash: a2297ee9
translator: agent:vi-2026-12
reviewed_by: ""
---

Mục trước nói: hãy xây nó lạnh. Bây giờ đến câu hỏi kia. Khí đến chỗ yên *nhanh* đến đâu? Và trong lúc ấy ai giữ cho nó khỏi bung ra?

## Hai đường cong chống nhau {#sec:hab-window}

::: figure fig:hab-far-and-fast {fig=t4-04-how-far-how-fast width=1}
Ở trên là lượng ammonia có thể có ở 200 bar. Ở dưới là tốc độ của phản ứng, lấy 450 °C là 1. Cả hai có chung một trục nhiệt độ.
:::

Phản ứng nhanh lên khi nóng lên (@law:fas-arrhenius). Trong @fig:hab-far-and-fast, bạn thấy ở đây điều đó nghĩa là gì. Từ trái sang phải, đường trên đi xuống còn đường dưới leo lên. Không có nhiệt độ nào mà cả hai đều tốt.

::: example ex:hab-window (50 độ lấy đi gì và đem lại gì) {assume="constant-Cp"}
*Câu hỏi.* Một tháp tổng hợp chạy ở 450 °C và 200 bar. Có người muốn chạy nó ở 400 °C. Người ấy được gì và mất gì?
$$ \ce{1/2 N2(g) + 3/2 H2(g) <=> NH3(g)} $$

*Cân bằng.* Với @eq:hab-share-solved, phần có thể có là 23,3 phần trăm ở 450 °C và 34,1 phần trăm ở 400 °C. Ở 500 °C thì sẽ là 15,5. Vậy người ấy được thêm gần một nửa nữa.

*Tốc độ.* Lấy một ngọn đồi 100 kJ/mol. Đây là số tròn của chính chúng tôi, đúng cỡ cho sắt. Tốc độ thay đổi theo hệ số
$$ \exp\left[-\frac{\qty{100000}{}}{\qty{8.314}{}}\left(\frac{1}{\qty{673.15}{}} - \frac{1}{\qty{723.15}{}}\right)\right] = \mathrm{e}^{-\qty{1.235}{}} = \qty{0.29}{} . $$

*Nhìn lại.* Để có thêm 11 phân tử ammonia trong một trăm, người ấy trả bằng một phản ứng cần thời gian gấp ba lần rưỡi. Người ấy có thể mua một cái tháp lớn gấp ba lần rưỡi. Ở 350 °C thì sẽ là mười bốn lần, còn ở 25 °C thì trên hành tinh này không cái tháp nào đủ lớn.
:::

Như vậy là trả lời xong câu hỏi ở trang đầu. *Nhà máy không nóng vì nóng thì cho nhiều ammonia hơn. Nó nóng vì trong lạnh thì chất xúc tác ngủ.* Cái nóng là một giá phải trả, và nhà máy trả bằng chỗ ammonia mà nó không có được.

Vậy sao không chạy ở 600 °C cho xong? Vì ở 200 bar, tại đó chỉ có thể có 7 phần trăm. Và chất xúc tác cũng không thích thế: trong cái nóng, những hạt sắt mịn của nó dính vào nhau mà lớn lên, và bề mặt nhỏ lại [@appl1997].

## Áp suất tốn thép {#sec:hab-steel}

Áp suất là thứ duy nhất giúp cả hai bên. Tăng nó lên thì có nhiều ammonia hơn, và phản ứng cũng nhanh hơn, vì có nhiều phân tử đập vào sắt hơn. Vậy sao không lấy một nghìn bar?

Công để nén khí chưa phải là phần tệ nhất. Từ 25 lên 200 bar, một mol khí cần ít nhất $RT\ln 8 = 5{,}2$ kJ ở 25 °C. Đi tiếp lên 300 bar chỉ cần thêm 1,0 kJ. Nhưng thành bình phải chịu được. Nếu tăng áp suất gấp đôi thì bạn phải tăng độ dày của thành lên khoảng gấp đôi, và cái bơm nào, mặt bích nào, cái van nào cũng nặng hơn theo.

Và hydrogen nóng làm một việc rất xấu với thép.

::: figure fig:hab-steel {fig=t4-04-steel-and-hydrogen width=1}
Bên trái là chuyện xảy ra với những cái ống đầu tiên. Bên phải là câu trả lời của Bosch. Hình chỉ cho thấy ý chính và không theo tỉ lệ.
:::

Hai cái ống đầu tiên của Bosch làm bằng thép tốt. Mỗi cái chịu được khoảng 80 giờ rồi nổ tung [@bosch1932]. Khi người của ông xem các mảnh vỡ, mặt trong đã khác đi. Nguyên tử hydrogen nhỏ đến mức chúng đi bộ vào trong thép nóng. Ở đó chúng gặp carbon (cacbon), thứ làm cho thép cứng, và mang carbon đi dưới dạng methane (metan). Methane quá to để chui ra. Nó ép từ bên trong, và thép nứt (@fig:hab-steel, bên trái).

Bosch không đi tìm một loại thép tốt hơn. Ông chia đôi nhiệm vụ. Một cái ống trong mỏng bằng thép mềm, có ít carbon để mất, giữ khí ở lại. Một cái ống ngoài dày bằng thép chịu áp suất. Chút hydrogen lọt qua ống mềm thì gặp những lỗ nhỏ trên ống ngoài và ra đi trước khi kịp gây hại [@bosch1932]. *Một thành để kín, một thành để bền.* Cái tháp đầu tiên kiểu này chạy vào tháng 3 năm 1911, và không có nó thì đã chẳng có nhà máy nào.

## Bốn cạnh {#sec:hab-four-sides}

::: definition def:hab-window (Cửa sổ vận hành) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Cửa sổ vận hành** của một quá trình là vùng nhiệt độ và áp suất mà trong đó nó đủ nhanh, đi đủ xa, và không làm hại chất xúc tác hay cái bình của nó.
:::

::: figure fig:hab-operating-window {fig=t4-04-operating-window width=1 interactive=hab-window-that-moves}
Cửa sổ của ammonia. Cạnh trái, cạnh phải và cạnh trên là số tròn của chính chúng tôi. Cạnh dưới là tính ra. Trong bản chuyển động, bạn dời các cạnh.
:::

Hãy đi một vòng quanh @fig:hab-operating-window.

- *Cạnh trái là tốc độ.* Dưới chừng 400 °C, chất xúc tác sắt quá chậm. Bosch nói "không dưới 400 đến 450 °C" với những chất tốt nhất của ông [@bosch1932].
- *Cạnh phải là chất xúc tác.* Trên chừng 530 °C, nó già đi quá nhanh.
- *Cạnh trên là tiền.* Chúng tôi đặt nó ở 300 bar.
- *Cạnh dưới là cân bằng.* Nó không thẳng, vì nó được tính ra: ở đây phải có thể có ít nhất 15 phần trăm ammonia. Muốn vậy cần 53 bar ở 400 °C, 105 ở 450, và 192 ở 500.

Chỗ còn lại là một mảnh nhỏ, và các nhà máy đứng trong đó. Một nghiên cứu về ba tầng xúc tác nối tiếp lấy 350 đến 500 °C và 150 đến 300 bar làm khoảng thường gặp [@cheema2018]. Những nhà máy mới hơn, với chất xúc tác tốt hơn, làm việc ở 60 đến 180 bar [@wikipediahaberprocess2026].

Một bức hình như thế là công cụ để suy nghĩ. Khi có người đưa ra ý mới, hãy hỏi nó dời cạnh nào của cửa sổ. Một chất xúc tác tốt hơn dời cạnh trái. Một loại thép tốt hơn nâng cạnh trên. Không ý nào dời được cạnh dưới, trừ khi bạn chịu lấy ít ammonia hơn. Cạnh ấy thuộc về tự nhiên.

::: figure fig:hab-check-side {fig=t4-04-check-close-a-side width=1}
Cho @chk:hab-window. Bốn cạnh và ba mẩu tin.
:::

::: check chk:hab-window
1. Với từng thẻ trong @fig:hab-check-side: cạnh nào của cửa sổ dời đi, và dời về phía nào?
2. Lấy chất xúc tác của thẻ A. Nó làm việc từ 350 °C trở lên. Ở đó áp suất có thể hạ đến đâu, nếu phải có thể có 15 phần trăm? Hãy dùng các con số trong @fig:hab-operating-window hoặc bản chuyển động.
3. Một người bạn nói: "Người ta nung nó để có nhiều ammonia hơn." Câu này đúng ở chỗ nào, và sai ở chỗ nào?
4. Vì sao ống trong ở cái tháp của Bosch được phép làm bằng thép mềm có ít carbon, tuy carbon làm cho thép cứng?
:::
