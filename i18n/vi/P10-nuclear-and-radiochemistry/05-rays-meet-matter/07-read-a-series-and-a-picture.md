---
title: Đọc một dãy số và một bức ảnh
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/07-read-a-series-and-a-picture.md
source_hash: 9df2c2b0
translator: agent:vi-2026-12
reviewed_by: ""
---

**Hai bài thực hành trên giấy.** Bạn cần trang này, một cây bút chì, một cây thước kẻ và một máy tính bỏ túi. Ở đây không có nguồn nào, không có máy đếm và không có buồng mây nào, và cũng không ai cần chúng. Chưa có người nào làm thử trang này, và chưa có người nào được đào tạo về an toàn đọc nó. Bài thứ nhất mất khoảng một giờ, bài thứ hai nửa giờ. Cả hai thời gian đều là ước đoán.

## Bình phương và lớp giảm nửa {#sec:rys-lab-series}

@law:rys-inverse-square và @law:rys-attenuation là hai đường cong cùng đi xuống. *Từ một nhúm số đếm, bạn có phân biệt được đường nào là đường nào không, và bạn biết các con số chắc đến đâu?* Trước hết hãy viết ra một dự đoán: lớp giảm nửa của tôi sẽ đúng trong khoảng ______ phần trăm.

::: lab lab:rys-distance-and-lead (Khoảng cách và chì) {kind=data data=P10/rys-counts materials=none}

**Các số đếm là tự nghĩ ra.** Một chương trình đã tính tốc độ thật rồi thêm sự ngẫu nhiên vào. Đó là một mô hình của những gì một máy đếm ở trường sẽ chỉ với một nguồn nhỏ phát photon 662 keV. Máy đếm chạy 60 phút trong căn phòng trống và được 1460 số đếm. Sau đó nó chạy năm phút ở mỗi điểm.

| Khoảng cách, cm | Số đếm trong 5 phút | | Chì ở 20 cm, mm | Số đếm trong 5 phút |
| ---: | ---: | --- | ---: | ---: |
| 10 | 10 189 | | 0 | 2676 |
| 14 | 5298 | | 4 | 1693 |
| 20 | 2657 | | 8 | 1050 |
| 28 | 1319 | | 12 | 709 |
| 40 | 756 | | 16 | 492 |
| | | | 20 | 337 |

1. Hãy tính nền cho một phút. Rồi trừ nó khỏi mỗi tốc độ đếm. Đó là tốc độ đếm thực.
2. Độ không chắc của $N$ số đếm là $\sqrt N$. Hãy viết độ không chắc của mỗi tốc độ đếm thực bên cạnh nó. Nền đã được biết rõ đến mức bạn có thể bỏ qua độ không chắc của nó.
3. *Khoảng cách.* Hãy nhân mỗi tốc độ đếm thực với bình phương của khoảng cách. Theo định luật thì cả năm tích bằng nhau. Chúng có bằng nhau, trong phạm vi độ không chắc của chúng, không?
4. *Chì.* Hãy lấy logarit tự nhiên của mỗi tốc độ đếm thực và vẽ nó theo bề dày. Đặt thước kẻ qua các điểm, sao cho số điểm nằm trên và số điểm nằm dưới xấp xỉ nhau.
5. Hãy đọc lớp giảm nửa của chì từ đường thẳng của bạn. Nó bằng $\ln 2$ chia cho độ dốc.
6. Hãy xoay thước kẻ đến hết mức mà các thanh sai số cho phép, một lần dốc hơn và một lần thoải hơn. Hai lớp giảm nửa mà bạn được là hai đầu mút của độ không chắc của bạn.

:::

### So sánh {#sec:rys-lab-series-compare}

Hãy tự làm phần của bạn trước.

Nền là $1460/60 = 24{,}3$ số đếm mỗi phút. Phần còn lại suy ra từ đó:

| Khoảng cách | Tốc độ đếm thực mỗi phút | Tốc độ × khoảng cách² | | Chì | Tốc độ đếm thực mỗi phút | ln |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 10 cm | 2013 ± 20 | 201 000 ± 2000 | | 0 mm | 511 ± 10 | 6,24 |
| 14 cm | 1035 ± 15 | 203 000 ± 3000 | | 4 mm | 314 ± 8 | 5,75 |
| 20 cm | 507 ± 10 | 203 000 ± 4000 | | 8 mm | 186 ± 6 | 5,22 |
| 28 cm | 239 ± 7 | 188 000 ± 6000 | | 12 mm | 117 ± 5 | 4,77 |
| 40 cm | 127 ± 5 | 203 000 ± 9000 | | 16 mm | 74 ± 4 | 4,31 |
| | | | | 20 mm | 43 ± 4 | 3,76 |

::: figure fig:rys-lab-result {fig=p10-05-lab-two-lines width=1}
Các số đếm tự nghĩ ra, đã trừ nền. Bên trái, tốc độ đếm thực theo khoảng cách, cả hai thang chia theo bậc mười, kèm đường của định luật bình phương. Bên phải, tốc độ đếm thực theo bề dày của chì, kèm đường thẳng tốt nhất. Các điểm xám ở bên phải là tốc độ đếm trước khi trừ nền.
:::

- **Bình phương.** Bốn trong năm tích khớp nhau. Tích ở 28 cm nằm thấp hơn quá hai lần độ không chắc. Có gì sai với nó không? Không. Sự ngẫu nhiên làm thế với một điểm trong hai mươi điểm, và ở đây ta có mười một điểm. *Đừng vứt nó đi.* Bạn sẽ đếm lại một lần nữa, nếu có thể.
- **Lớp giảm nửa.** Đường thẳng tốt nhất cho 5,6 ± 0,1 mm. Chương trình đã đưa vào 5,5 mm, giá trị của Bảng E cho một chùm hẹp. Với thước kẻ, bạn sẽ được từ 5,2 đến 6,1.
- **Nếu bạn quên nền.** Khi ấy đường bị cong ở đầu dưới, và đường thẳng tốt nhất cho 6,5 mm. Nền hầu như không quan trọng ở điểm đầu tiên, còn ở điểm cuối thì nó chiếm một phần ba tổng số đếm.

**Bạn có thể kết luận gì?** Hai định luật khớp với các điểm, nhưng chính chúng đã được đưa vào. *Bài này có thể cho thấy bạn đọc một đường thẳng có giỏi không. Nó không thể cho thấy thiên nhiên đi theo đường ấy.* Muốn vậy bạn cần số đếm từ một máy đếm thật, và một người đã qua đào tạo để lấy chúng.

## Ai đã đi qua đây? {#sec:rys-lab-tracks}

@fig:rys-lab-photo là toàn bộ bức ảnh mà bạn đã thấy một phần ở @sec:rys-tracks. Nó cho thấy một mặt sàn 45 cm nhân 45 cm trên một ngọn núi, nhìn chếch, và các hạt đến từ trên trời và từ không khí [@cloudylabs2014].

::: figure fig:rys-lab-photo {fig=p10-05-lab-read-the-tracks width=1}
Sáu vết với các chữ cái, từ A đến F. Những chữ mà tác giả đã viết vào ảnh được che đi, để bạn tự quyết định. Ảnh: Cloudylabs, CC BY-SA 3.0, có sửa đổi.
:::

::: lab lab:rys-read-the-tracks (Ai đã đi qua đây?) {kind=data data=P10/rys-tracks materials=none}

1. Hãy kẻ một bảng, mỗi chữ cái từ A đến F một hàng, với bốn cột: *độ dài*, *độ dày*, *chỗ gãy khúc*, *ai*.
2. Hãy đo từng độ dài bằng thước kẻ, dọc theo vết. Rồi chia cho độ dài của A. Ảnh được nhìn chếch, nên một vết ở phía trên thật ra dài hơn vẻ ngoài của nó.
3. Ở cột độ dày, hãy viết: dày, mảnh, hoặc một chuỗi giọt rời.
4. Ở cột chỗ gãy khúc, hãy viết: không có, vài chỗ, hoặc nhiều chỗ.
5. Hãy điền cột cuối bằng *alpha*, *một hạt nặng khác*, *electron* hoặc *không thể quyết định*. Mỗi lần hãy nêu một lí do lấy từ ba cột đầu.
6. Hãy nhìn những cái móc nhỏ dọc theo vết B. Ai đã tạo ra chúng?

:::

### So sánh {#sec:rys-lab-tracks-compare}

| Vết | Độ dài, A = 1 | Độ dày | Chỗ gãy khúc | Tác giả đã viết gì |
| :-- | ---: | --- | --- | --- |
| A | 1 | dày nhất | không có | alpha |
| B | 8 đến 9 | dày | không có | proton, với các electron ở hai bên |
| C | 2 đến 2,5 | mảnh | nhiều chỗ | electron năng lượng thấp |
| D | 3 | một chuỗi giọt | không có | electron năng lượng cao, hoặc một muon |
| E | 2 | mảnh | vài chỗ | không viết gì |
| F | 1 | một chuỗi giọt | vài chỗ | không viết gì |

- **A và B.** Dày và thẳng nghĩa là mang điện và nặng. A ngắn và dày nhất, đúng như bạn chờ đợi ở điện tích +2. B băng qua gần hết mặt sàn. Nó có điện tích +1, nên trả ít hơn ở mỗi nguyên tử.
- **Những cái móc.** Đó là những electron mà B va trúng mạnh đến mức chúng tự để lại những vết ngắn của mình (@sec:rys-pull-in-passing).
- **C và D.** Cả hai đều mảnh. C bị hất qua hất lại, vậy nó nhẹ và chậm. D đi thẳng một mạch. Một electron có nhiều năng lượng làm được thế, và một muon, người họ hàng nặng hơn của electron, cũng vậy. Từ bức ảnh này, *không ai phân biệt được hai thứ ấy,* và tác giả cũng không thử.
- **E và F.** Tác giả không đặt tên cho chúng. E trông giống một electron có năng lượng vừa phải. F có thể là một mẩu của một vết dài hơn đi chếch xuống. Ở đây "không thể quyết định" là một câu trả lời đầy đủ, và tốt hơn một lời đoán có gắn tên.

**Bạn có thể kết luận gì?** Từ một vạch, bạn biết được độ lớn của điện tích và một lời mách về khối lượng. Bạn không biết được tên của hạt nhân. Muốn thế, người ta cần thêm độ dài, năng lượng, và nhiều vết.

### Đổi một thứ {#sec:rys-lab-tracks-change}

- Hãy che nửa dưới của bức ảnh. Bạn sẽ nói những hạt nào hay đến từ trên trời nhất? Bây giờ bỏ tay ra. Một hạt alpha và một proton đã làm thay đổi câu trả lời của bạn đến đâu?
- Hãy đưa trang này cho một người chưa đọc chương này, chỉ kèm bốn cụm từ của bước 5. Hai người bất đồng ở đâu, và lỗi tại cột nào?
