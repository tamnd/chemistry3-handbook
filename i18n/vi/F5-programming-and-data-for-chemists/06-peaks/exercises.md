---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/06-peaks/exercises.md
source_hash: ae68562e
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi bài đều làm được bằng bút chì và một chiếc máy tính bỏ túi đơn giản. Nếu có máy tính, hãy kiểm tra đáp án bằng các chương trình trong `examples/F5`. Một cái chuông Gauss có độ cao $h$ và độ rộng $\sigma$ thì có diện tích $2{,}5066\,h\sigma$ và rộng $2{,}355\,\sigma$ ở nửa độ cao. Chỗ nào không ghi gì khác thì các con số là bịa ra.

## Những bước đầu tiên

::: exercise exr:pks-seven-strips {level=1 kind=computation}
Một tín hiệu được đọc 5 s một lần: 2, 10, 42, 70, 42, 10, 2 mV.

(a) Hãy cộng các dải tính từ số 0.

(b) Trước pic tín hiệu là 2 mV, sau pic nó cũng là 2 mV. Bạn lấy cái nền nào, và bây giờ diện tích là bao nhiêu?

(c) Một người bạn cộng bảy số đo rồi nhân tổng với 5 s. Ở câu (a) bạn ấy được 890 mV s. Bạn ấy đã tính thừa mảnh nào?
:::

::: exercise exr:pks-share-inside {level=1 kind=computation}
Từ đỉnh của một cái chuông đến một chỗ ở một bên có phần sau đây của cả diện tích: 34,1 phần trăm khi đến 1 $\sigma$; 43,3 khi đến 1,5 $\sigma$; 47,7 khi đến 2 $\sigma$; 49,4 khi đến 2,5 $\sigma$ và 49,9 khi đến 3 $\sigma$.

Một pic có đỉnh ở 60 s và $\sigma$ = 3,0 s. Bao nhiêu phần diện tích của nó nằm giữa hai giới hạn sau?

(a) 54 s và 66 s

(b) 57 s và 69 s

(c) 52,5 s và 67,5 s

(d) Muốn giữ được 99 phần trăm thì hai giới hạn đứng ở đâu? Khi ấy chúng phải cách đỉnh 2,58 $\sigma$.
:::

::: exercise exr:pks-read-the-tail {level=1 kind=computation}
Ở một phần mười độ cao, một pic đi từ 3,10 min đến 3,46 min. Đỉnh của nó ở 3,22 min.

(a) Độ bất đối xứng của nó là bao nhiêu?

(b) Một pic khác đi từ 4,80 đến 5,18 min, đỉnh ở 5,00 min. Có gì khác?

(c) Một phòng thí nghiệm có quy tắc: "Độ bất đối xứng trên 1,8 thì thay cột." Quy tắc nói gì về pic thứ nhất? Hãy nêu một thứ bạn sẽ xem lại trước khi vứt cái cột đi.
:::

::: exercise exr:pks-level-under-slope {level=1 kind=computation views=true}
@fig:pks-drag cho thấy một pic có $h$ = 40 mV và $\sigma$ = 3 s, trên cái nền leo từ 4 đến 10 mV trong 30 s.

(a) Tính diện tích thật của pic.

(b) Bạn được diện tích nào với nền bằng ở 4 mV, và với nền bằng ở 10 mV?

(c) Hãy kể cùng một chuyện theo ba cách: bạn thấy gì trên màn hình, chuyện gì xảy ra trong cuvet của máy dò, và bạn dùng công thức nào cho sai số.

(d) Bây giờ pic thấp đi mười lần, trên cùng cái nền ấy. Hãy tính lại ba diện tích. Nếu không biết sự thật thì bạn sẽ tin số nào?
:::

## Thêm một ý nữa

::: exercise exr:pks-quick-area {level=2 kind=derivation}
(a) Một cái chuông cao $h\,\mathrm{e}^{-t^2/2\sigma^2}$. Hãy chứng tỏ rằng độ rộng của nó ở nửa độ cao là $2\sqrt{2\ln 2}\,\sigma$, và diện tích của nó là $1{,}0645\,h\,w_{1/2}$.

(b) Tìm hệ số trong $A = k\,h\,w_{1/10}$, với độ rộng ở một phần mười độ cao.

(c) Với một pic có đuôi $\tau = \sigma$, công thức thứ nhất cho 96,3 phần trăm diện tích, còn công thức thứ hai cho 103,5. Vì sao cái này ở dưới còn cái kia ở trên?
:::

::: exercise exr:pks-two-feet {level=2 kind=derivation}
Một nền thẳng đi qua hai điểm của một cái chuông đứng trên mặt đất bằng.

(a) Hai chân ở −3 $\sigma$ và +3 $\sigma$. Hai giới hạn giữ 99,7 phần trăm, và ở đó cái chuông còn $\mathrm{e}^{-4{,}5}$ = 0,0111 độ cao. Còn lại bao nhiêu phần diện tích?

(b) Có người bắt đầu quá muộn, ở −2 $\sigma$, nơi cái chuông còn 0,1353 độ cao, và kết thúc ở +3 $\sigma$. Hai giới hạn giữ 97,6 phần trăm. Bây giờ còn lại bao nhiêu?

(c) Một chương trình có quy tắc: "Pic bắt đầu và kết thúc ở chỗ tín hiệu bằng 1 phần trăm độ cao." Hai chân cách đỉnh bao nhiêu $\sigma$? Hai giới hạn giữ 99,8 phần trăm. Còn lại bao nhiêu?
:::

::: exercise exr:pks-readings-in-four-seconds {level=2 kind=estimation}
Trong những cái cột chạy nhanh, một pic đi qua trong 4 s, từ chân này đến chân kia. Một máy dò cho mỗi giây một số đo.

(a) Hãy ước lượng $\sigma$, và bước đo theo đơn vị $\sigma$.

(b) Như vậy có đủ cho diện tích không, nếu không có nhiễu? Hãy dùng @ex:pks-step.

(c) Số đo cao nhất có thể thấp hơn đỉnh nhiều nhất bao nhiêu, nếu đỉnh rơi vào chính giữa hai số đo?

(d) Bạn chọn bước nào nếu cần cả độ cao, và khi đó pic có bao nhiêu số đo?
:::

::: exercise exr:pks-valley-or-bells {level=2 kind=context}
Một phòng thí nghiệm tìm một sản phẩm phụ. Pic của nó cao bằng một phần năm pic chính và rộng như pic chính. Luật của nước Xứ Pic, một nước bịa ra, nói rằng diện tích phải đúng đến 5 phần trăm.

(a) Trên một cái cột mới, $R_\mathrm{s}$ là 1,25. Nhát cắt ở thung lũng có đủ tốt không?

(b) Sau một năm, $R_\mathrm{s}$ là 0,9 và nhát cắt cho 90,7 phần trăm. Bạn nói gì với phòng thí nghiệm? Hãy nêu hai lối thoát.

(c) Sau một năm nữa, sản phẩm phụ chỉ còn là một cái vai (@fig:pks-valley-disappears). Có người kẻ một vạch thẳng đứng "ở chỗ cái vai bắt đầu". Vạch này theo quy tắc nào?

(d) Một người khác khớp hai cái chuông và được một diện tích tốt. Người ấy phải biết trước điều gì, và làm sao biết được?
:::

::: exercise exr:pks-three-units {level=2 kind=computation}
Bảy số đo ở @sec:pks-seven có diện tích 502 mV s.

(a) Hãy viết nó theo mV min và theo V s.

(b) Trên một bản ghi giấy ngày xưa, 1 cm ứng với 5 s theo hướng này và với 20 mV theo hướng kia. Pic có bao nhiêu xentimét vuông?

(c) Một mét vuông giấy nặng 80 g. Ngày trước có người đã cắt pic ra và đặt lên cân. Cân chỉ bao nhiêu?

(d) Cái kéo trượt ra ngoài 0,2 mm trên suốt mép cắt dài 13 cm. Sai số là bao nhiêu phần trăm?
:::

::: exercise exr:pks-blank-off {level=2 kind=data}
Một tín hiệu tính bằng mV được đọc 10 s một lần, trước hết với mẫu trắng rồi với mẫu.

| Thời gian, s | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| ---- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| mẫu trắng | 20 | 17 | 14,5 | 12,3 | 10,5 | 9 | 7,7 | 6,5 | 5,5 |
| mẫu | 20,05 | 17,5 | 17,5 | 20,8 | 22,5 | 17,5 | 10,7 | 7,0 | 5,55 |

(a) Tính cả hai diện tích từ số 0, rồi lấy diện tích này trừ diện tích kia.

(b) Tính diện tích với một nền thẳng từ số đo đầu đến số đo cuối của mẫu.

(c) Trừ mẫu trắng đi, từng số đo một, rồi vẽ phần còn lại. Đó có phải là một pic mà bạn tin không?

(d) Hôm sau, mọi số đo của mẫu trắng đều cao hơn 1 mV. Điều đó làm gì với đáp án câu (a), và bạn nhận ra nó bằng cách nào?
:::

## Xa hơn một bước

::: exercise exr:pks-more-strips {level=3 kind=derivation}
Có $N$ số đo nằm giữa hai giới hạn cố định. Thời gian giữa hai giới hạn là $W$, và mỗi số đo có độ không đảm bảo chuẩn $u$.

(a) Từ @der:pks-noise-of-an-area, hãy chứng tỏ rằng nhiễu của diện tích là $Wu/\sqrt{N}$.

(b) Máy dò cần thời gian cho mỗi số đo. Nếu nó đọc nhanh gấp đôi thì mỗi số đo chỉ còn nửa thời gian, và $u$ lớn gấp $\sqrt2$ lần. Nhiễu của diện tích thay đổi thế nào?

(c) Nền đứng trên hai trung bình, mỗi trung bình lấy từ $m$ số đo. Hãy chứng tỏ rằng phần này của độ không đảm bảo là $Wu/\sqrt{2m}$. Với $m$ nào thì nó lớn bằng phần đến từ các dải?

(d) Bạn được lấy tất cả 60 số đo, cho pic và cho hai chân cộng lại. Mỗi chân nên có bao nhiêu? Hãy thử 5, 10, 15 và 20.
:::

::: exercise exr:pks-amount {level=3 kind=data}
Lấy ba dung dịch chuẩn loãng hơn ở @sec:pks-real-answer. Với nền thẳng, 1 mg/mL ứng với diện tích 117 600 số đếm nhân phút, và độ dốc này biết đến khoảng 1 phần trăm.

(a) Một dung dịch chưa biết cho 35 000 số đếm nhân phút. Diện tích của nó biết đến 2 phần trăm. Nồng độ là bao nhiêu, với độ không đảm bảo của nó?

(b) Một dung dịch thứ hai cho 1200 số đếm nhân phút. Ở mẫu trắng, cũng hai giới hạn ấy và loại nền ấy cho −211. Trong dung dịch có furan không? Bạn viết gì?

(c) Một dung dịch thứ ba cho 300 000. Vì sao bạn không nên chia cho 117 600?
:::

::: exercise exr:pks-shoulder {level=3 kind=estimation views=true}
Sau một pic lớn $3\sigma$ có một pic nhỏ, cỡ bằng một phần mười và cùng độ rộng. Tín hiệu là 100,1 ở chỗ thứ nhất và 11,1 ở chỗ thứ hai.

(a) Có thung lũng không? Hãy dùng @fig:pks-valley-disappears, hoặc tính tín hiệu ở $2{,}2\sigma$ và $2{,}6\sigma$.

(b) Hãy tả cái vai theo ba cách nhìn: trên đường tín hiệu, trong cột với hai loại phân tử, và bằng một phương trình với hai cái chuông.

(c) Đi ra xa $3\sigma$ thì một cái chuông còn 0,0111 độ cao. Hãy tìm hai độ cao.

(d) Thật ra cả hai cái chuông đều rộng hơn bạn nghĩ 5 phần trăm. Khi đó tín hiệu ở chỗ thứ hai là 11,7. Bạn tìm được độ cao nào, và sai số lớn bao nhiêu?
:::

::: exercise exr:pks-limits-that-move {level=3 kind=context}
Một chương trình có hai giới hạn cố định cho một pic: 5,88 min đến 6,12 min. Thứ Hai, đỉnh ở 6,00 min, với $\sigma$ = 0,04 min.

(a) Hai giới hạn cách đỉnh bao nhiêu $\sigma$? Chúng giữ được bao nhiêu phần?

(b) Trong tuần, căn phòng ấm dần lên, và mỗi ngày pic đến sớm hơn một chút. Thứ Sáu, nó ở 5,94 min. Bây giờ hai giới hạn giữ được bao nhiêu phần? Đến 1,5 $\sigma$ ở một bên có 43,3 phần trăm, còn ở bên kia thì gần như đủ 50.

(c) Bản báo cáo cho thấy một chất cứ ít dần từng ngày. Tác hại là gì, và ai có thể nhận ra?

(d) Hãy đưa ra một quy tắc cho hai giới hạn dời theo pic. Khi nào quy tắc của bạn có thể sai?
:::

::: exercise exr:pks-three-peaks {level=3 kind=data}
Trong @fig:pks-problem-three, nền trôi dần. Đây là các diện tích tính từ số 0.

| Pic | hai giới hạn, min | diện tích tính từ số 0, mV min | nền ở giới hạn thứ nhất, mV | nền ở giới hạn thứ hai, mV |
| ---- | ---- | ---- | ---- | ---- |
| 1 | 1,8 và 4,2 | 38,50 | 10,54 | 9,10 |
| 2 | 4,8 và 7,2 | 26,23 | 8,83 | 8,11 |
| 3 | 8,4 và 11,6 | 30,75 | 7,97 | 8,29 |

Độ cao của nền lấy từ những chỗ yên bên cạnh mỗi pic.

(a) Hãy vẽ dưới mỗi pic một nền thẳng riêng, và tính ba diện tích.

(b) Có người kẻ một vạch qua cả bản ghi, từ 12 mV ở 0 min đến 9,2 mV ở 14 min. Hãy tính các diện tích với vạch này.

(c) Các diện tích thật là 15,04; 6,02 và 5,01 mV min. Vì sao các diện tích ở câu (a) của bạn đều hơi nhỏ?

(d) Trong ba pic, pic nào chịu thiệt nhất vì cái vạch ở câu (b), và vì sao không phải là pic thứ nhất?
:::

::: figure fig:pks-problem-three {fig=f5-06-problem-three-peaks width=1}
Dùng cho @exr:pks-three-peaks. Ba pic trên một cái nền trôi dần. Những chỗ yên được đánh dấu. Bản ghi này do máy tính tính ra.
:::

::: exercise exr:pks-two-people {level=3 kind=data}
Ann và Bo cùng xử lí năm bản ghi như nhau, mỗi người có quy tắc riêng cho nền (@fig:pks-problem-two). Các diện tích tính bằng mV min.

| Bản ghi | 1 | 2 | 3 | 4 | 5 |
| ---- | ---- | ---- | ---- | ---- | ---- |
| Ann | 41,1 | 40,8 | 41,0 | 41,2 | 40,9 |
| Bo | 47,9 | 48,1 | 47,7 | 47,8 | 48,0 |

(a) Tính trung bình và độ lệch chuẩn cho từng người. Ai làm chụm hơn?

(b) Hai trung bình chênh nhau bao nhiêu, tính theo đơn vị độ lệch chuẩn? Điều đó nói gì về "chụm" và "đúng"?

(c) Một dung dịch chuẩn 1,00 mg/L cho Ann 200,0 và cho Bo 206,9. Mỗi người chia cho dung dịch chuẩn của chính mình. Họ báo ra những nồng độ nào? Chỗ chênh có triệt tiêu không?

(d) Với một mẫu trắng, Ann tìm được 0,0 còn Bo được 6,9. Bo làm được gì mà không phải vẽ lại cái nền nào?
:::

::: figure fig:pks-problem-two {fig=f5-06-problem-two-people width=1}
Dùng cho @exr:pks-two-people. Bên trái là một trong các bản ghi, với cả hai cái nền. Bên phải là mười diện tích. Số bịa ra.
:::
