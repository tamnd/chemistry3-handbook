---
title: Một bảng ô trên giấy
source: content/P7-electrochemistry/09-the-way-to-the-electrode/06-a-grid-on-paper.md
source_hash: 3b6ccd7e
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì, một tờ giấy kẻ ô và một máy tính bỏ túi. Chúng tôi tính các đáp số bằng một chương trình. Chưa có người nào làm thử.

## Câu hỏi

@sec:way-one-rule đã hứa rất nhiều. Một quy tắc cho trẻ con, "lấy trung bình của hai ô bên cạnh", mà làm được việc của một phương trình có hai đạo hàm. Sau tám bước thì nó tốt đến đâu? Và sai số của nó từ đâu ra?

::: lab lab:way-grid-on-paper (Tám bước với bút chì) {kind=activity materials=none}

Hãy kẻ một bảng có mười một cột: kim loại và các hộp từ 1 đến 10. Ở mọi hàng, kim loại có số 0. Ở hàng đầu tiên, mọi hộp khác có số 1.

1. **Đoán.** Sau tám bước, hộp nào là hộp đầu tiên còn đầy hơn một nửa? Hãy viết số của nó ra.
2. **Tự đi.** Điền thêm tám hàng. Mỗi hộp trở thành trung bình của hai hộp đứng cạnh nó *ở hàng trên*. Giữ ba chữ số sau dấu phẩy. Với hộp 10, bạn có thể lấy 1 làm ô bên phải.
3. **Tìm quy luật.** So sánh hộp 1 ở hàng 1 và 2, hàng 3 và 4, cứ thế tiếp. Bạn thấy gì?
4. **Độ dốc.** Độ tăng chính xác sát kim loại sau $n$ bước là $\sqrt{2/(\pi n)}$ cho mỗi hộp. Hãy tính nó cho cả tám hàng. Lấy hộp 1 của bạn chia cho nó.
5. **Vẽ.** Vẽ tám tỉ số theo số thứ tự của bước. Rồi vẽ hàng cuối theo số của hộp.
6. **Biến nó thành kim loại thật.** Chọn $D = \qty{7e-10}{m^2/s}$ và hộp rộng 10 µm. Một bước dài bao lâu? Hàng cuối ứng với lúc nào, và ở đâu thì chất lỏng còn đầy một nửa so với ở xa?

:::

::: figure fig:way-paper-grid {fig=p7-09-paper-grid width=1}
Tờ giấy cho bài thực hành, với hai hàng đầu. Kim loại ở bên trái giữ số 0.
:::

## So sánh

Bạn hãy tự làm trước đã.

| bước | hộp 1 | hộp 2 | hộp 3 | hộp 4 | hộp 5 | hộp 6 | hộp 7 | hộp 8 | độ tăng chính xác | tỉ số |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0,500 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0,798 | 0,627 |
| 2 | 0,500 | 0,750 | 1 | 1 | 1 | 1 | 1 | 1 | 0,564 | 0,886 |
| 3 | 0,375 | 0,750 | 0,875 | 1 | 1 | 1 | 1 | 1 | 0,461 | 0,814 |
| 4 | 0,375 | 0,625 | 0,875 | 0,938 | 1 | 1 | 1 | 1 | 0,399 | 0,940 |
| 5 | 0,313 | 0,625 | 0,781 | 0,938 | 0,969 | 1 | 1 | 1 | 0,357 | 0,876 |
| 6 | 0,313 | 0,547 | 0,781 | 0,875 | 0,969 | 0,984 | 1 | 1 | 0,326 | 0,959 |
| 7 | 0,273 | 0,547 | 0,711 | 0,875 | 0,930 | 0,984 | 0,992 | 1 | 0,302 | 0,907 |
| 8 | 0,273 | 0,492 | 0,711 | 0,820 | 0,930 | 0,961 | 0,992 | 0,996 | 0,282 | 0,969 |

::: figure fig:way-paper-grid-against-exact {fig=p7-09-paper-grid-against-exact width=1}
Trái: hàng cuối của tờ giấy là các vòng tròn rỗng, và đường nồng độ chính xác là một đường liền. Phải: độ tăng sát kim loại, chia cho độ tăng chính xác, qua tám bước. Nó đung đưa và tiến dần về 1. Tất cả đều là hình tính ra.
:::

**Đường nồng độ thì tốt.** Ở hàng cuối, không hộp nào lệch khỏi đường cong chính xác quá 0,03. Hộp 3 là hộp đầu tiên đầy hơn một nửa, còn hộp 2 chỉ thiếu một chút.

**Độ dốc thì đung đưa.** Hộp 1 cứ hai bước mới đổi một lần. Lí do nằm trong quy tắc. Ở mỗi bước, hạt *nào* cũng nhảy. Một hạt từ hộp số chẵn sẽ ở hộp số lẻ sau một bước, ở hộp số chẵn sau hai bước, và cứ thế. Vậy có hai đám đông, như ô trắng và ô đen của bàn cờ vua, và chúng không bao giờ trộn vào nhau. Hộp 1 nghe tin từ đám này ở các bước lẻ và từ đám kia ở các bước chẵn.

**Một cách chữa.** Cho một nửa số hạt đứng yên, và mỗi bên một phần tư nhảy sang. Khi ấy tỉ số là 0,665; 0,783; 0,839; 0,872; 0,894; 0,909; 0,921 và 0,930. Nó leo lên mà không đung đưa. Nhưng mỗi bước như vậy chỉ dài bằng một nửa thời gian, nên bút chì của bạn phải đi xa hơn.

**Kim loại thật.** Một bước là $h^2/(2D) = 10^{-10}/(1{,}4\times10^{-9}) = 0{,}071$ s. Hàng cuối ứng với 0,57 s. Mức một nửa nằm ở khoảng 19 µm.

## Ta chắc đến đâu?

- Bước đầu tiên là bước tệ nhất, vì ở đó đường nồng độ thật dốc hơn bề rộng một hộp cho phép thấy. Bảng ô rất kém với những thứ nhỏ hơn hộp của nó. Đây cũng là căn bệnh ở lúc đầu của một phép đo thật.
- Các số chính xác lấy từ @eq:way-slope và từ hàm sai số trong một chương trình. Nếu muốn kiểm tra, bạn hãy dùng hai hàng cuối của bảng: tỉ số trung bình của chúng là 0,94, và cứ mỗi cặp hàng thì nó tốt thêm.
- Làm tròn đến ba chữ số không gây hại gì trong tám bước.

## Thay đổi một điều

- Đặt một kim loại thứ hai vào chỗ hộp 8. Sau bao nhiêu bước thì hộp 1 biết có nó? So sánh với một lá kim loại có mặt sau.
- Cho kim loại giữ hộp của nó ở 0,5 thay vì 0. Những số nào trong bảng dùng lại được mà không phải tính mới?
- Chuyện gì xảy ra nếu bạn sốt ruột và cho hơn một nửa số hạt nhảy sang *mỗi* bên? Hãy thử với quy tắc "trái cộng phải trừ số cũ".

**Đáp án của chúng tôi.** Mỗi bước, tin tức đi được một hộp. Hộp 7 cũng thay đổi ngay ở bước 1, và hộp 1 biết tin ở bước 7: 0,266 thay cho 0,273. Với kim loại ở 0,5, hãy lấy mỗi số trong bảng, chia đôi rồi cộng 0,5, vì quy tắc đối xử như nhau với mọi phần của lượng chất. Trong trò chơi thứ ba, hộp 1 đi qua 0; 1; −1; 3; −6, và một hộp chứa ít hơn không có gì là lời cảnh báo. Bước đã quá dài so với hộp. @exr:way-error-of-the-grid tìm ra ranh giới.
