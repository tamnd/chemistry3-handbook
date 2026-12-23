---
title: Bột mì, với một lá phiếu có hạn
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/09-flour-with-a-limited-vote.md
source_hash: 8778415b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính và 24 kết quả của bột mì. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do chúng tôi tính bằng một chương trình.

## Câu hỏi

Trong @sec:odd-four-ways, một giá trị có trọn lá phiếu của nó hoặc không có gì. Trung bình cho 28,95 bỏ phiếu như mọi kết quả khác, còn nếu bạn gạch nó đi thì lá phiếu mất. Trung vị chỉ cho mỗi kết quả nói "cao hơn" hay "thấp hơn". Có cách nào ở giữa hai cách ấy không?

Có. Các nhà hoá học in bộ số bột mì này đầu tiên khuyên dùng nó, và NIST dùng nó cho bộ số này [@possolo2015, example E22]. Mỗi kết quả được kéo điểm giữa, nhưng chỉ đến một giới hạn. Kết quả nằm xa hơn giới hạn thì kéo mạnh bằng một kết quả nằm ngay ở giới hạn, không mạnh hơn. Chúng tôi gọi đó là lá phiếu có hạn (@fig:odd-lab-three-pulls). Trong sách, nó mang tên ước lượng Huber, theo nhà thống kê đã đề ra nó.

::: figure fig:odd-lab-three-pulls {fig=f3-10-lab-three-pulls width=1}
Sức kéo của một kết quả lên điểm giữa, theo khoảng cách của nó đến điểm giữa. Với trung bình, sức kéo lớn mãi không dừng. Với trung vị, chỉ có phía là đáng kể. Lá phiếu có hạn lúc đầu lớn dần, rồi giữ nguyên.
:::

Còn một câu hỏi thứ hai. Với trung bình, bạn có công thức cho độ không đảm bảo. Với một quy tắc mới như thế này thì bạn không có. Làm sao tìm được độ không đảm bảo của nó?

Hãy viết lời đoán trước. Trung bình của cả 24 là 4,28 µg/g, và trung vị là 3,39. Lá phiếu có hạn sẽ cho ______.

::: lab lab:odd-flour (Bột mì, với một lá phiếu có hạn) {kind=data data=tn1900-flour}

**Lấy số liệu.** 24 kết quả nằm ở đầu chương này. Chúng cũng có trong tệp `data/F3/tn1900-flour/extract/flour.csv` của sách này, và trong ví dụ E22 của NIST Technical Note 1900 [@possolo2015]. Nếu máy tính của bạn viết số thập phân bằng dấu phẩy, hãy đổi các dấu chấm thành dấu phẩy trước đã.

**Việc của bạn.**

1. **Bốn dòng.** Tính lại bảng của @sec:odd-four-ways. Nếu số của bạn khớp với số của chúng tôi thì danh sách đã được gõ đúng.
2. **Hai biên.** Bắt đầu từ trung vị, 3,385, với bề rộng $1{,}4826\,\text{MAD} = 0{,}526$. Đi xuống 1,5 bề rộng và đi lên 1,5 bề rộng. Đó là hai biên.
3. **Sức kéo.** Viết một cột thứ hai. Kết quả nào nằm giữa hai biên thì giữ nguyên. Kết quả nào nằm ngoài thì thay bằng biên ở gần nó. Lấy trung bình của cột này. Đó là điểm giữa mới của bạn (@fig:odd-lab-limited-vote).
4. **Lần nữa.** Đặt hai biên cách điểm giữa mới 1,5 bề rộng về mỗi phía. Bề rộng giữ nguyên. Trở lại cột *thứ nhất* và làm lại bước 3. Dừng khi điểm giữa không còn đổi ở chữ số thập phân thứ ba.
5. **Một giới hạn khác.** Con số 1,5 là một lựa chọn. Hãy làm lại với 1, 2 và 3 bề rộng.
6. **Bốc lại.** Bây giờ đến độ không đảm bảo. Hãy để máy tính bốc một danh sách mới gồm 24 số từ danh sách của bạn, từng số một, và số nào bốc xong cũng được trả lại trước lần bốc kế tiếp. Vậy có kết quả xuất hiện hai hay ba lần, và có kết quả vắng mặt. Trong một bảng tính có các kết quả từ A1 đến A24, mỗi ô của danh sách mới là `=INDEX($A$1:$A$24; RANDBETWEEN(1;24))`. Hãy làm 200 danh sách như thế, và tính trung bình và trung vị của từng danh sách. 200 trung bình phân tán thế nào, và 200 trung vị phân tán thế nào? Hãy vẽ cả hai bằng chấm hay bằng cột.
7. **Báo cáo.** Viết hai câu mà một người lạ dùng được: kết quả, độ không đảm bảo của nó, quy tắc, và các giá trị nằm xa đã được xử lí ra sao.

::: figure fig:odd-lab-limited-vote {fig=f3-10-lab-limited-vote width=1}
Bước 2 và bước 3. Trên: 24 kết quả với hai biên cách trung vị 1,5 bề rộng. Có bảy kết quả nằm ngoài. Dưới: chúng đứng trên biên, và trung bình của hàng này là điểm giữa mới. Dữ liệu: [@possolo2015, example E22].
:::

:::

Bạn không bao giờ sửa cột thứ nhất. Cột thứ hai là một công cụ để tính, và không ai nói rằng các số ấy đã được đo. Nhờ vậy nó khác với việc sửa lặng lẽ ở @pit:odd-silent-repair.

## So sánh

Hãy tự làm phần của bạn trước.

- **Lá phiếu có hạn.** Hai biên đầu tiên là 2,60 và 4,17. Bảy kết quả nằm ngoài, năm ở dưới và hai ở trên (@fig:odd-lab-limited-vote). Các điểm giữa là 3,385; 3,255; 3,219; 3,210 và cứ thế, rồi dừng ở 3,207. Lúc cuối, hai biên là 2,42 và 4,00, và sáu kết quả có lá phiếu bị giới hạn: 2,2; 2,2; 2,4; 2,4; 5,28 và 28,95. NIST có 3,21 µg/g từ một chương trình theo cùng quy tắc.
- **Một giới hạn khác.** Bảng này cho kết quả tính bằng µg/g.

| Giới hạn, tính bằng bề rộng | 1 | 1,5 | 2 | 3 | không giới hạn |
| --- | --- | --- | --- | --- | --- |
| Lá phiếu có hạn | 3,25 | 3,21 | 3,21 | 3,26 | 4,28 |

Từ 1 đến 3 bề rộng, kết quả chỉ đổi 0,05. Số này nhỏ so với độ không đảm bảo, như bạn sắp thấy. Vậy ở đây việc lựa chọn ít gây hại. Biết điều đó và viết nó ra là một việc tốt. @fig:odd-lab-choice có cả khoảng. Với một giới hạn rất nhỏ, bạn đến gần trung vị, và với một giới hạn vươn tới 28,95 thì bạn trở về trung bình.

::: figure fig:odd-lab-choice {fig=f3-10-lab-choice width=1}
Lá phiếu có hạn của bột mì với mỗi giới hạn. Trong khoảng tô nhạt, từ 1 đến 3 bề rộng, nó hầu như không phụ thuộc vào lựa chọn. Tính từ [@possolo2015, example E22].
:::

- **Bốc lại.** Số của bạn sẽ khác số của chúng tôi một chút, vì các danh sách là do may rủi. Chúng tôi bốc 4000 danh sách. Các trung bình phân tán 1,05, còn công thức cho trung bình đã hứa 1,08. Phần lớn chỗ chênh này có một lí do đơn giản: khi bốc thì chia cho 24, còn công thức chia cho 23, và điều này biến 1,08 thành 1,06. Các lá phiếu có hạn phân tán 0,14 (@fig:odd-lab-again). Đây là độ không đảm bảo mà chúng ta đi tìm, và NIST cũng có 0,14, bằng một cách khác.

::: figure fig:odd-lab-again {fig=f3-10-lab-again width=1}
Kết quả của 4000 danh sách mà một máy tính đã bốc từ 24 số. Trên: các lá phiếu có hạn làm thành một đám. Dưới: các trung bình của cũng những danh sách ấy làm thành nhiều đám, mỗi đám cho một số lần 28,95 được bốc. Độ cao của hai hàng có thang khác nhau. Dữ liệu: [@possolo2015, example E22].
:::

Hãy nhìn phần dưới của @fig:odd-lab-again. Các trung bình không làm thành hình chuông. Chúng đứng thành từng cụm, và mỗi cụm ứng với một số bản sao của 28,95. Trong 36 trên 100 danh sách, giá trị ấy vắng mặt, trong 38 nó có mặt một lần, trong 19 hai lần và trong 6 ba lần. Bạn tính được các phần này: một danh sách không có nó với khả năng $(23/24)^{24} = 0{,}36$. Vậy câu "4,28 với độ không đảm bảo 1,08" che giấu một điều. Con số ấy không phải là điểm giữa đàng hoàng của một đám. Nó là điểm giữa các danh sách có và không có một giá trị lạ.

Cách tìm độ không đảm bảo này có tên là [bootstrap]{.idx}. Nó dùng được cho mọi quy tắc mà máy tính làm theo được, kể cả quy tắc không có công thức. Nhưng nó chỉ biết danh sách của bạn. Nếu cả 24 kết quả đều quá cao thì bốc bao nhiêu lần cũng không cho bạn biết.

- **Trung vị.** Ở đây có một bất ngờ nhỏ. Trung vị của các danh sách phân tán 0,19, còn @sec:odd-four-ways cho 0,13. Con số 0,13 đến từ quy tắc cho hình chuông, $1{,}22 \times 0{,}53/\sqrt{24}$, mà bột mì này không phải là hình chuông. Xếp theo thứ tự, các kết quả ở giữa danh sách là 3,03; 3,03; 3,1; 3,37 và 3,4. Ngay dưới trung vị có một khoảng trống, nên trong một danh sách mới, trung vị có thể nhảy qua đó xuống 3,1. Chúng tôi tin 0,19 hơn. Lá phiếu có hạn dùng cả đám, nên nó yên hơn.
- **Báo cáo.** Của chúng tôi: "Đồng trong bột mì: 3,21 µg/g với độ không đảm bảo đo chuẩn 0,14 µg/g, từ cả 24 kết quả, với lá phiếu có hạn (giới hạn 1,5 bề rộng). Hai kết quả, 28,95 và 5,28, nằm rất xa, và không biết nguyên nhân. Trung bình của cả 24 sẽ là 4,28 với độ không đảm bảo 1,08."

**NIST còn làm thêm gì.** Họ cũng mô tả các kết quả bằng một đường cong có đuôi dày hơn hình chuông, nên những giá trị nằm xa không làm ai ngạc nhiên. Rồi một máy tính tìm xem những điểm giữa nào hợp với danh sách. Cách này cho 3,22 với độ không đảm bảo 0,15, và 95 trên 100 trường hợp nằm giữa 2,92 và 3,51. Trong 4000 lá phiếu có hạn của chúng tôi, 95 trên 100 nằm giữa 2,97 và 3,52. Hai con đường khác nhau dẫn đến gần như cùng một chỗ.

## Thay đổi một điều

- Viết 289,5 thay cho 28,95. Những kết quả nào của bước 1 và bước 4 thay đổi, và những kết quả nào không? Hãy nói trước khi tính.
- Viết 2,895 vào chỗ ấy, như ở cách thứ ba tại đầu chương này. Bây giờ lá phiếu có hạn dời đi bao xa?
- Lấy hai mươi đồng xu của @lab:odd-coins. Ở đó lá phiếu có hạn cho gì? Nó mô tả đám nào, và nó nói gì về đám kia? Khi có hai đám, không quy tắc nào cho một điểm giữa có thể giúp bạn.
