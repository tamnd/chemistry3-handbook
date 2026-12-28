---
title: Các lớp của một chất lỏng
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/03-shells-of-a-liquid.md
source_hash: ae48afe2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến một chất lỏng thật. Năm 1973, bốn người gửi neutron qua argon lỏng ở 85 K, cao hơn điểm đông đặc của nó khoảng một độ [@yarnell1973]. Năm 2025, những người khác lấy các con số ấy và tính lại $g(r)$, kèm một sai số cho mỗi khoảng cách [@sullivan2025]. Mục 4 kể người ta đi từ neutron đến đường cong này ra sao. Trước hết ta hãy đọc nó.

::: figure fig:rdf-parts {fig=p6-11-parts-of-the-curve width=1}
Hàm phân bố cặp của argon lỏng ở 85 K, đo được. Dải xám là sai số, hai độ lệch chuẩn về mỗi phía; nó hầu như không rộng hơn nét vẽ. Các con số lấy từ [@sullivan2025], giấy phép MIT, đã đổi đơn vị.
:::

## Đọc từ trái sang phải {#sec:rdf-read}

- *Số không, cho đến 0,31 nm.* Không nguyên tử nào khác đến gần như thế. Đây là kích thước của nguyên tử, nhìn từ bên ngoài.
- *Đỉnh thứ nhất, 3,13 ở 0,364 nm.* Ở đây có các láng giềng gần nhất. Chúng có mặt nhiều gấp ba lần so với ngẫu nhiên.
- *Thung lũng, 0,57 ở 0,519 nm.* Các láng giềng chiếm hết phần chỗ quanh nguyên tử, và lớp tiếp theo thì chưa có chỗ để vào.
- *Đỉnh thứ hai, 1,28 ở 0,70 nm.* Đây là láng giềng của các láng giềng. Đỉnh này thấp hơn và rộng hơn, vì chúng có nhiều cách ngồi.
- *Thêm những ngọn đồi, ngọn sau yếu hơn ngọn trước,* ở 1,01 và 1,33 nm.
- *Số một, từ khoảng 1,5 nm.* Chất lỏng thì hay quên. Cách bốn nguyên tử, một nguyên tử không còn ảnh hưởng gì nữa.

Hãy so với tinh thể và với chất khí (@fig:rdf-order-fades). Trong tinh thể, các đỉnh kéo dài mãi, vì mỗi nguyên tử có chỗ của mình. Trong chất khí có một ngọn đồi thấp, đó là lực hút của cặp, và sau nó không có gì. Chất lỏng có *một trật tự phai dần*. Đó là câu trả lời ngắn cho câu hỏi chất lỏng là gì.

::: figure fig:rdf-order-fades {fig=p6-11-order-that-fades width=1}
Ba mô hình argon, mô phỏng với đường cong của cặp ở Chương 10: tinh thể ở 50 K, chất lỏng ở 100 K, chất khí ở 150 K với 0,2 nguyên tử trong 1 nm³. Các đường cong đặt chồng từ dưới lên, mỗi đường có vạch số một của riêng nó.
:::

## Bao nhiêu láng giềng? {#sec:rdf-neighbours}

Trước Mục 1 bạn chưa hỏi câu này được. Láng giềng bắt đầu từ đâu và hết ở đâu? Đường cong cho một câu trả lời: hãy đếm cho đến thung lũng thứ nhất. @eq:rdf-count làm việc ấy.

::: example ex:rdf-first-shell (Láng giềng của một nguyên tử argon)
Argon lỏng ở 85 K có 21,25 nguyên tử trong 1 nm³. Một nguyên tử có bao nhiêu láng giềng ở giữa 0,38 và 0,42 nm, và bao nhiêu cho đến thung lũng?

Lớp ấy có phần chỗ $\tfrac43\pi\,(0{,}42^3 - 0{,}38^3) = 0{,}0805$ nm³. Sự ngẫu nhiên đặt vào đó 1,71 nguyên tử. Trong lớp này đường cong đi từ 2,7 xuống 1,5, trung bình là 2,05. Vậy có $2{,}05\times1{,}71 = 3{,}5$ nguyên tử.

Các lớp khác cũng làm như thế:

| từ, đến, nm | 0 đến 0,35 | 0,35 đến 0,38 | 0,38 đến 0,42 | 0,42 đến 0,46 | 0,46 đến 0,519 |
| -------------- | ------: | ------: | ------: | ------: | ------: |
| số láng giềng | 0,8 | 3,1 | 3,5 | 2,3 | 2,4 |

Table: Lớp thứ nhất của argon lỏng, từ đường cong đo được.

Tổng là 12,1.

*Nhìn lại.* Mười hai cũng là con số trong tinh thể argon, nơi các quả cầu xếp sít nhất mà quả cầu có thể xếp. Sự nóng chảy đã không lấy đi các láng giềng. *Nó đã lấy đi trật tự của những nguyên tử đứng sau chúng.*
:::

::: figure fig:rdf-first-shell {fig=p6-11-count-the-first-shell width=1}
Argon lỏng ở 85 K, đo được. Trái: số láng giềng cho mỗi nanômét, $4\pi r^2\rho\,g(r)$. Phần tô màu cho đến thung lũng là lớp thứ nhất. Phải: số láng giềng khi $r$ tăng dần.
:::

Một lời dặn cẩn thận. Thung lũng không xuống đến số không. Vậy lúc nào cũng có nguyên tử ra vào lớp thứ nhất, và "cho đến thung lũng" là một quy tắc mà người ta thoả thuận với nhau. Quy tắc khác cho con số khác. Khi một cuốn sách nói với bạn rằng một phân tử trong chất lỏng có bao nhiêu láng giềng, hãy tìm xem sách đã dừng ở khoảng cách nào. (Các nhà hoá học về phức chất đếm liên kết và nói đến số phối trí, @def:wer-coordination-number. Ở đó không ai cần một quy tắc để biết dừng ở đâu.)

Và 12,1 là một trung bình. Chúng tôi đã xem 500 nguyên tử của mô hình ở 100 K, ở một khoảnh khắc (@fig:rdf-not-all). Ở đó các con số đi từ 9 đến 16. Chưa đến một phần ba số nguyên tử có đúng mười hai láng giềng.

::: figure fig:rdf-not-all {fig=p6-11-not-all-have-twelve width=0.9}
Mô hình ở 100 K, mô phỏng: số láng giềng ở gần hơn 0,535 nm, cho từng nguyên tử trong 500 nguyên tử ở một khoảnh khắc.
:::

::: figure fig:rdf-shells {fig=p6-11-shells-in-colour width=1 interactive=shells-in-colour}
Một nguyên tử của mô hình ở 100 K với lớp thứ nhất, thứ hai và thứ ba của nó (mô phỏng). Ở lớp thứ hai và thứ ba, bạn chỉ thấy những nguyên tử ở phía sau nguyên tử đỏ, còn các nguyên tử xanh ở phía trước nó được vẽ thành vòng tròn. Trên trang web, bạn xoay hình và bỏ bớt các lớp.
:::

## Mô hình có tốt không? {#sec:rdf-model-test}

Chúng tôi dùng một mô hình cho những điều mà chưa ai đo hộ: từng nguyên tử ở đâu, và ở những nhiệt độ khác thì sao. Mô hình có 500 nguyên tử. Chúng hút và đẩy nhau theo đường cong của cặp mà Chương 10 lấy từ một *chất khí*, và chúng chuyển động theo các định luật cơ học. Không có gì về chất lỏng được đặt vào, ngoài khối lượng riêng của nó. Vì thế ta kiểm tra mô hình được (@fig:rdf-model-test).

::: figure fig:rdf-model-test {fig=p6-11-model-against-measurement width=1}
Argon lỏng ở 85 K. Các điểm: đo được. Đường liền: mô hình, mô phỏng với 500 nguyên tử ở cùng khối lượng riêng.
:::

*Hình dạng thì đúng.* Mô hình có cùng những ngọn đồi và thung lũng ấy. Đỉnh thứ nhất của nó cao 3,22, còn đỉnh đo được cao 3,13. Cho đến 0,519 nm, nó có 12,4 láng giềng, còn argon có 12,1.

*Vị trí thì hơi sai.* Hai ngọn đồi đầu của mô hình đứng ở 0,376 và 0,716 nm. Hai ngọn đo được ở 0,364 và 0,699 nm. Vậy các nguyên tử của mô hình to quá 2 đến 3 %. Một đường cong khớp theo chất khí đã giữ lại một sai số nhỏ, và chất lỏng làm lộ nó ra.

Còn một dấu hiệu nữa. Chương trình bắt đầu bằng một tinh thể rồi cho nó nóng chảy. Khi chúng tôi bắt đầu ở 85 K, tinh thể *không* chảy, và đường cong vẫn giữ những ngọn đồi cao của tinh thể. Chúng tôi phải làm nóng mô hình lên 300 K trước đã. Những nguyên tử hơi to quá thì có hơi ít chỗ quá ở khối lượng riêng này.

Chúng tôi dùng mô hình cho những gì không phụ thuộc vào 3 % ấy: số láng giềng phân tán ra sao, và khi nhiệt độ thay đổi thì đường cong đi về phía nào. Chúng tôi không dùng nó cho vị trí của một đỉnh.

## Nước thì khác {#sec:rdf-water}

Hãy làm như thế với nước. Benmore và các cộng sự đo nước bằng tia X, từ 20 °C xuống đến −29 °C, ở đó nước vẫn lỏng nếu không có gì quấy rầy nó [@benmorewater2019]. Tia X nhìn thấy các nguyên tử oxygen.

| | argon, 85 K | nước, 293 K |
| ----------------------------- | -----: | -----: |
| đỉnh thứ nhất ở | 0,364 nm | 0,280 nm |
| số láng giềng | 12,1 | 4,4 |
| đỉnh thứ hai ở | 0,699 nm | 0,454 nm |
| khoảng cách thứ hai chia khoảng cách thứ nhất | 1,92 | 1,62 |

Table: Hai chất lỏng đã đo. Với nước, phép đếm dừng ở 0,33 nm.

*Một phân tử nước có chừng bốn láng giềng, không phải mười hai.* Nó có thể có nhiều hơn, vì vẫn còn chỗ. Nhưng bốn liên kết hydrogen giữ nó, và chúng chỉ về bốn góc. Đỉnh thứ hai cũng kể câu chuyện ấy.

::: example ex:rdf-water-angle (Một góc từ hai khoảng cách)
Một phân tử nước ngồi ở giữa. Hai láng giềng của nó cách nó 0,280 nm. Cho hai đoạn nối đến chúng làm với nhau góc của tứ diện, 109,5°. Hai láng giềng ấy cách nhau bao xa?

Một nửa khoảng cách là $0{,}280\times\sin 54{,}7°= 0{,}229$ nm. Vậy chúng cách nhau 0,457 nm. Đỉnh thứ hai đo được ở 0,454 nm.

*Nhìn lại.* Với những quả cầu chỉ chạm nhau, khoảng cách thứ hai không liên quan gì đến một góc. Ở nước thì có. Đỉnh ấy rộng, nên nhiều góc khác xa 109,5°. Nhưng chỗ cao nhất của ngọn đồi nằm đúng nơi mà góc này đặt nó.
:::

::: figure fig:rdf-water {fig=p6-11-water-is-different width=1}
Trái: nước ở 293 K, đo được [@benmorewater2019], từ 0,24 nm trở đi, và argon ở 85 K, đo được [@sullivan2025]. Các khoảng cách đã chia cho khoảng cách của đỉnh thứ nhất. Phải: một phân tử nước với bốn láng giềng, hình vẽ.
:::

## Làm nóng chất lỏng {#sec:rdf-heat}

Khi chất lỏng ấm lên, các lớp thay đổi ra sao? Ở đây ta chỉ có mô hình, đi dọc theo đường mà argon sôi. Khối lượng riêng ở mỗi nhiệt độ là giá trị đo được [@nistgas2026].

| | 100 K | 110 K | 120 K | 130 K | 140 K |
| ------------------------- | ----: | ----: | ----: | ----: | ----: |
| số nguyên tử trong 1 nm³, đo được | 19,8 | 18,7 | 17,5 | 16,1 | 14,2 |
| chiều cao của đỉnh thứ nhất | 2,86 | 2,67 | 2,48 | 2,29 | 2,14 |
| vị trí của nó, nm | 0,377 | 0,378 | 0,379 | 0,380 | 0,382 |
| số láng giềng cho đến 0,535 nm | 12,3 | 11,8 | 11,1 | 10,2 | 9,0 |

Table: Mô hình argon nằm cạnh hơi của nó, từ 100 đến 140 K.

Hãy đoán trước khi đọc tiếp. Khối lượng riêng của chất lỏng giảm 28 %. Nếu mọi khoảng cách tăng như nhau thì chúng tăng 12 %, vì $1{,}39^{1/3} = 1{,}12$. *Nhưng đỉnh thứ nhất chỉ dời đi hơn 1 % một chút.* Các láng giềng gần nhất vẫn ở nguyên chỗ cũ. Chỉ có điều là số láng giềng ít đi. Một chất lỏng ấm không giãn đều ra. Nó có thêm những lỗ hổng, và một nguyên tử từng có mười hai láng giềng thì nay có chín.

Mọi ngọn đồi cũng thấp đi. Trật tự phai sớm hơn, và ở điểm tới hạn của argon, 150,7 K, chất lỏng và hơi là một.

::: figure fig:rdf-heat {fig=p6-11-heat-the-liquid width=1 interactive=heat-the-liquid}
Argon lỏng nằm cạnh hơi của nó, mô phỏng, ở năm nhiệt độ. Trên trang web, bạn chọn nhiệt độ và thấy đường cong, khối lượng riêng và số láng giềng.
:::

::: check chk:rdf-read
1. @fig:rdf-check-read có đường cong của một chất lỏng chưa biết. Các phân tử của nó to chừng nào, và lớp thứ nhất cách bao xa?
2. Chất lỏng A có thung lũng thứ nhất ở mức 0,05, chất lỏng B ở mức 0,6. Trong chất lỏng nào các láng giềng đổi chỗ thường xuyên hơn?
3. Trong thuỷ tinh, các nguyên tử đứng ở nơi chúng đã đứng trong chất lỏng. Đường cong của thuỷ tinh trông thế nào khi đặt cạnh đường cong của chất lỏng?
:::

::: figure fig:rdf-check-read {fig=p6-11-check-read-g width=0.9}
Cho câu hỏi thứ nhất. Đường cong do chúng tôi đặt ra.
:::
