---
title: Hai mẩu basalt, một mẩu không khớp
source: content/E4-geochemistry/05-trace-elements/06-two-basalts.md
source_hash: ffd9d1cb
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta có một quy tắc và hai hòn đá từ cùng một chuyến khảo sát. Một quy tắc có đọc được cả hai không?

## Mẩu khớp {#sec:ppm-one-that-fits}

Basalt 558-29-1 có sáu nguyên tố nằm trong bảng hệ số của ta. Chia cho chondrite, chúng là:

| | Ce | Nd | Sm | Eu | Yb | Lu |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Basalt 558-29-1 | 35,7 | 27,8 | 21,6 | 19,8 | 14,4 | 16,5 |
| Mô hình, 3 phần trăm | 53,4 | 44,9 | 36,2 | 36,2 | 17,6 | 15,7 |
| Mô hình, 7 phần trăm | 30,1 | 27,3 | 24,0 | 23,9 | 14,3 | 13,1 |
| Mô hình, 10 phần trăm | 22,7 | 21,1 | 19,1 | 19,1 | 12,6 | 11,7 |

Table: Một mẩu basalt và ba mô hình, tất cả đã chia cho chondrite. Basalt theo [@hertogen1985], mô hình tính bằng @eq:ppm-batch từ hòn đá có 2,7.

Mắt nói 7 phần trăm. Nhưng mắt hay thấy cái mình mong, nên ta muốn có một con số biết nói không. Với mỗi nguyên tố, lấy logarit của mô hình chia cho basalt. Nó bằng không khi hai bên khớp nhau, và nó tính "thừa" ngang với "thiếu". Bình phương nó, lấy trung bình của sáu bình phương, rồi khai căn. Đó là *khoảng cách* từ mô hình đến hòn đá. Khoảng cách 0,15 nghĩa là trung bình mô hình lệch khoảng 15 phần trăm.

::: example ex:ppm-distance (Khoảng cách ở 7 phần trăm)
*Câu hỏi.* Mô hình 7 phần trăm cách basalt 558-29-1 bao xa?

*Tính.* Sáu logarit là $\ln(30{,}1/35{,}7) = -0{,}17$, rồi −0,02; 0,10; 0,19; −0,01 và −0,23. Tổng các bình phương là 0,13. Trung bình là 0,0214, và căn của nó là 0,146.

*Kiểm tra.* Độ lệch riêng lẻ lớn nhất là 0,23, nhỏ nhất là 0,01. Khoảng cách phải nằm giữa hai số ấy, và gần những số lớn hơn, vì bình phương coi trọng số lớn.

*Điều này có nghĩa gì?* Mô hình lệch 15 phần trăm. Ở 3 phần trăm khoảng cách là 0,42, ở 5 phần trăm là 0,22, và ở 10 phần trăm là 0,27. Chỗ tốt nhất ở gần 7.
:::

::: figure fig:ppm-model-on-the-basalt {fig=e4-05-model-on-the-basalt width=1}
Các chấm tròn là basalt, các ô vuông là mô hình. Ở 7 phần trăm, các ô vuông đi xuyên qua các chấm, vài ô ở trên, vài ô ở dưới. Dữ liệu theo [@hertogen1985], mô hình tính ra.
:::

::: figure fig:ppm-misfit-against-share {fig=e4-05-misfit-against-share width=1}
Khoảng cách giữa mô hình và hòn đá với từng phần nóng chảy. Thung lũng rộng: từ 5 đến 9 phần trăm, khoảng cách luôn dưới 23 phần trăm. Số tính ra.
:::

Thung lũng trong @fig:ppm-misfit-against-share không có đáy nhọn. Vậy câu trả lời thành thật không phải là "6,9 phần trăm". Nó là "khoảng 5 đến 9 phần trăm, nếu đá mẹ đúng như ta đã nói".

## Một phép khớp không nói gì {#sec:ppm-what-it-does-not-say}

*Nếu đá mẹ đúng như ta đã nói.* Đây là chỗ yếu. Chính ta đã chọn lúc đầu là 2,7 lần chondrite. Nếu ai đó chọn 3,5 thì sao? Khi ấy cũng mẩu basalt này khớp nhất với 10 phần trăm nóng chảy, và khoảng cách vẫn nhỏ như trước. Với 2,2 thì là 5 phần trăm, và khoảng cách hầu như không lớn hơn. Một thứ đá giàu hơn mà nóng chảy nhiều hơn cho ra đúng mẩu basalt của một thứ đá nghèo hơn mà nóng chảy ít hơn.

::: figure fig:ppm-valley-of-pairs {fig=e4-05-valley-of-pairs width=1}
Mỗi ô vuông là một cặp: một hàm lượng ban đầu và phần nóng chảy khớp nhất với nó. Mọi cặp trên đoạn sẫm màu lệch khỏi basalt chưa đến 16 phần trăm. Hòn đá không chọn được giữa chúng. Tính cho basalt 558-29-1.
:::

Ta đưa sáu con số vào, mà chúng chỉ định rõ được *một* điều: sự kết hợp giữa hàm lượng ban đầu và phần nóng chảy. Muốn biết phần nóng chảy, bạn phải lấy hàm lượng ban đầu ở nơi khác, chẳng hạn từ một mẫu đá của lớp manti. Nhiều mô hình trong khoa học cũng thế. Khớp tốt nghĩa là một câu chuyện *có thể* đúng. Nó không nói rằng đó là câu chuyện duy nhất.

Ta còn đưa vào những gì mà chưa chứng minh?

- **Các hệ số.** Chúng là giá trị trung bình, và từng cặp đo riêng lẻ chênh nhau từ 2 đến 50 lần (@fig:ppm-crystal-over-melt).
- **Các khoáng vật.** Ta lấy 57, 28 và 15 phần trăm, và cho chúng nóng chảy theo đúng tỉ lệ ấy.
- **Đường đi.** Ta lấy một mẻ, và trên đường lên đáy biển không tinh thể nào rời khỏi khối nóng chảy. Những người đo các hòn đá này cho rằng olivine đã rời đi [@hertogen1985]. Điều đó làm cả sáu nguyên tố giàu thêm một chút và hầu như không đổi độ dốc.
- **Sự đồng đều.** Ta lấy một thứ đá, ở đâu cũng như nhau.

Mỗi điều trong số đó có thể sai một chút, và khoảng cách 15 phần trăm có đủ chỗ cho tất cả.

## Mẩu không khớp {#sec:ppm-does-not-fit}

Bây giờ đến hòn đá thứ hai, 556-2-1. Chia cho chondrite, nó có 9,6 cerium; 12,2 neodymium; 14,6 samarium; 14,8 europium; 15,8 ytterbium và 17,6 lutetium. Biểu đồ của nó *đi lên* về bên phải.

::: figure fig:ppm-does-not-fit {fig=e4-05-the-basalt-that-does-not-fit width=1}
Mọi mô hình từ thứ đá phẳng như chondrite đều dốc xuống về bên phải, dù phần nóng chảy là bao nhiêu. Mẩu basalt thì đi lên. Không phần nóng chảy nào biến được cái này thành cái kia. Dữ liệu theo [@hertogen1985], mô hình tính ra.
:::

Ở 7 phần trăm, khoảng cách là 65 phần trăm. Phần nóng chảy tốt nhất là 15,5 phần trăm, mà khoảng cách vẫn còn 37. Có cách hay hơn là thử mò. Hãy nhìn @eq:ppm-batch. Nếu hai nguyên tố bắt đầu với cùng một $C_0$, tỉ số giữa chúng trong khối nóng chảy là
$$ \frac{C_\mathrm{Ce}}{C_\mathrm{Yb}} = \frac{D_\mathrm{Yb} + F(1-D_\mathrm{Yb})}{D_\mathrm{Ce} + F(1-D_\mathrm{Ce})} . $$ {#eq:ppm-ratio}
Ytterbium có $D$ lớn hơn. Vậy với mọi $F$ dưới 1, tổng ở trên lớn hơn tổng ở dưới, và cerium luôn đi trước. Trong mô hình này, một biểu đồ đi lên *không thể* đến từ một thứ đá phẳng. Chọn phần nóng chảy nào cũng vô ích.

Điều này đáng giá hơn một phép khớp. Hòn đá thứ nhất khớp, và ta biết câu chuyện của mình có thể đúng. Hòn đá thứ hai không khớp, và ta biết trong câu chuyện có gì đó *sai* đối với nó. Biểu đồ thậm chí còn nói sai ở đâu. Các anh em nhẹ bị thiếu. Ai lấy những nguyên tố nhẹ ra khỏi đá? Bạn đã thấy ở @fig:ppm-what-the-crystals-keep: một khối nóng chảy làm việc đó. Vậy đá mẹ của mẩu basalt này đã từng cho đi một khối nóng chảy.

::: example ex:ppm-melted-before (Một thứ đá đã từng nóng chảy)
*Câu hỏi.* Trước hết, đá manti của ta mất 5 phần trăm trong một mẻ. Rồi phần còn lại nóng chảy lần nữa, cũng 5 phần trăm trong một mẻ. Cerium và ytterbium có bao nhiêu?

*Tính.* Sau lần nóng chảy đầu, tinh thể giữ $C_\mathrm{s} = D\,C$, với $C$ lấy ở 5 phần trăm: cerium có $0{,}0212\times38{,}5 = 0{,}815$ và ytterbium có $0{,}1272\times15{,}8 = 2{,}01$. Đó là hàm lượng ban đầu mới. Khối nóng chảy thứ hai có $0{,}815/0{,}0701 = 11{,}6$ và $2{,}01/0{,}171 = 11{,}8$.

*Kiểm tra.* Hòn đá mất nhiều cerium hơn ytterbium, vậy ở bên trái biểu đồ mới phải thấp hơn biểu đồ đầu. Đúng thế: 38,5 đã thành 11,6, còn 15,8 chỉ xuống 11,8.

*Điều này có nghĩa gì?* Độ dốc đã đi từ 2,4 xuống 1,0. Khoảng cách đến mẩu basalt giảm còn 24 phần trăm, trong khi với đá phẳng nó chưa bao giờ dưới 37. Câu chuyện về một lần nóng chảy trước đó chỉ đúng hướng, nhưng một mẻ thì chưa đủ.
:::

Nếu khối nóng chảy trước đó ra đi từng giọt một (@eq:ppm-fractional), nó còn lấy đi nhiều nguyên tố nhẹ hơn nữa. Với 4,1 phần trăm ra đi theo cách này rồi một mẻ 2,4 phần trăm, khoảng cách là 17 phần trăm, gần tốt bằng hòn đá thứ nhất. Chuyện đã xảy ra như thế chăng? Ta đã dùng thêm hai con số để khớp, nên phép khớp đương nhiên phải tốt lên. Vậy ta được phép nói gì? *Lớp manti dưới lỗ khoan 556 đã nghèo đất hiếm nhẹ từ trước khi mẩu basalt này sinh ra, đúng như khi một khối nóng chảy đã rời khỏi nó.* Những người đo hòn đá cũng gọi nguồn của nó là nguồn đã nghèo đi [@hertogen1985].

::: figure fig:ppm-melted-twice {fig=e4-05-melted-twice width=1}
Mẩu basalt thứ hai và ba câu chuyện. Đá phẳng thì lệch xa. Đá đã mất một mẻ từ trước thì đến gần hơn. Đá đã mất lần nóng chảy đầu theo từng giọt thì gần nhất. Mô hình tính ra.
:::

::: misconception mis:ppm-good-fit-is-proof (Khớp tốt là đã chứng minh)
*"Mô hình cho đúng các con số của hòn đá, vậy chuyện đã xảy ra như thế."* Ở @sec:ppm-what-it-does-not-say, cả một thung lũng mô hình cho cùng những con số ấy. Khớp được thì câu chuyện còn ở lại trong cuộc chơi. Nó chỉ bị loại khi bạn chọn gì cũng không khớp. Vậy hãy đi tìm phép đo có thể làm nó thất bại.
:::

::: check chk:ppm-two-basalts
1. Một mô hình cho gấp đôi giá trị đo được ở một nguyên tố, và một nửa ở một nguyên tố khác. Trung bình của hai độ lệch là bao nhiêu, một lần tính bằng phần trăm và một lần bằng logarit? Cách tính nào công bằng hơn?
2. Cerium của 558-29-1 đo được chính xác đến 3 phần trăm. Một thiết bị tốt hơn có đưa mô hình 7 phần trăm lại gần điểm này hơn không?
3. Một mẩu basalt thứ ba có 60 cerium và 15 ytterbium, đã chia cho chondrite. Nêu hai câu chuyện cho kết quả ấy, mỗi câu chuyện một từ.
4. Bạn phải biết thêm điều gì để chọn được một điểm trong thung lũng của @fig:ppm-valley-of-pairs?
:::
