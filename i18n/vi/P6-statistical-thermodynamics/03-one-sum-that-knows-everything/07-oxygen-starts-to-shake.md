---
title: Oxygen bắt đầu dao động
source: content/P6-statistical-thermodynamics/03-one-sum-that-knows-everything/07-oxygen-starts-to-shake.md
source_hash: 44126674
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @ex:prt-oxygen, ta đã làm một cột của một bảng. Bây giờ bạn làm cả bảng, và làm theo chiều ngược lại nữa. Bạn bắt đầu từ một dây đốt và kết thúc ở bậc của một liên kết.

Chất khí chảy qua một cái ống có dây đốt điện. Các tác giả đo công suất của dây đốt, dòng khí, và khí ấm lên bao nhiêu. Chia công suất cho tích của hai số kia, ta được nhiệt dung ở áp suất cố định. Khí ấy không lí tưởng, nên họ trừ đi một phần nhỏ. Họ làm việc này với hai phương trình khác nhau và in cả hai kết quả.

::: lab lab:prt-oxygen-starts-to-shake (Cân một liên kết bằng dây đốt) {kind=data data=P6/oxygen-heats-1947}

Tất cả công việc là làm với các con số. Bảng lấy từ bài báo năm 1947 [@wacker1947, p. 655], theo đơn vị của bài, là calo. Trong đơn vị ấy, các tác giả lấy $R = 1{,}98714$. Dòng cuối không phải là số đo. Những người khác đã tính nó từ phổ, và các tác giả in ra để so sánh.

| Nhiệt độ tính bằng °C | −30 | 40,04 | 90 |
| -------------------------------------------- | ------: | ------: | ------: |
| Nhiệt dung, phương trình thứ nhất, cal/(mol K) | 6,972 | 7,038 | 7,113 |
| Nhiệt dung, phương trình thứ hai, cal/(mol K) | 6,973 | 7,040 | 7,114 |
| Tính từ phổ, cal/(mol K) | 6,9765 | 7,0396 | 7,1209 |

Bậc của liên kết lấy từ phổ là $\varepsilon/k = 2239$ K [@huberherzberg2026].

1. *Bỏ đi phần không dao động.* Chia mỗi giá trị đo được cho 1,98714 rồi trừ đi $\tfrac72$. Phần còn lại lớn bao nhiêu, tính bằng $R$?
2. *Đếm.* Ở mỗi nhiệt độ, tỉ lệ phân tử ở bậc thứ hai là bao nhiêu, nếu bậc là 2239 K?
3. *Hai trạng thái.* Đặt bậc ấy vào @eq:prt-hump, rồi so sánh với phần còn lại.
4. *Một cái thang.* Làm lại với @eq:prt-ladder-heat. Ba điểm có nói được oxygen là cái nào trong hai cái không?
5. *Lật ngược lại.* Giả sử bạn không biết bậc. Hãy tìm nó từ từng nhiệt độ trong ba nhiệt độ: thử các giá trị từ 2000 K đến 2500 K cho đến khi công thức cho đúng phần còn lại đo được.
6. *Bạn chắc đến đâu?* Các tác giả ước lượng sai số xác suất chừng 0,07 %, tức là 0,0025 $R$. Hãy dời mỗi phần còn lại lên và xuống chừng ấy, rồi tìm lại bậc. Nhiệt độ nào tốt nhất cho việc này?

:::

Hãy làm xong phần của mình trước đã. @fig:prt-oxygen có các điểm và đường cong.

::: example ex:prt-oxygen-back (Bậc tìm từ nhiệt dung ở 90 °C)
Hai giá trị là $7{,}113/1{,}98714 = 3{,}5795$ và $7{,}114/1{,}98714 = 3{,}5800$. Trung bình trừ đi $\tfrac72$ là 0,0798. Ta tìm $x$ sao cho
$$ \frac{x^2\,\mathrm{e}^{x}}{(\mathrm{e}^{x}+1)^2} = \qty{0.0798}{}. $$
Với $x = 6$, vế trái là 0,0888, và với $x = 6{,}3$ là 0,0726. Vậy $x$ nằm ở giữa, và thử thêm vài lần thì được 6,16. Khi ấy
$$ \frac{\varepsilon}{k} = \qty{6.16}{}\times\qty{363.15}{K} = \qty{2237}{K}. $$

*Nhìn lại.* Phổ nói 2239 K. Kết quả gần đến thế là nhờ may, vì chỉ riêng sai số của nhiệt dung đã đẩy nó đi 17 K về mỗi phía.
:::

| Nhiệt độ tính bằng K | 243,15 | 313,19 | 363,15 |
| ------------------------------------------- | ------------: | ------------: | ------------: |
| Phần còn lại tính bằng $R$, trung bình của hai phương trình | 0,0088 | 0,0423 | 0,0798 |
| Bậc suy ra, hai trạng thái, K | 2228 | 2216 | 2237 |
| Bậc suy ra, thang, K | 2228 | 2217 | 2242 |
| Khi dời phần còn lại 0,0025 $R$, K | 2150 đến 2331 | 2190 đến 2242 | 2220 đến 2254 |

**Bậc.** Cả ba nhiệt độ đều cho bậc của phổ, trong phạm vi sai số của chúng. Bậc tính cho hai trạng thái và cho cái thang gần như bằng nhau, nên bạn không cần biết cái nào đúng.

**Hai trạng thái hay một cái thang?** Các điểm không nói được. Ở 363 K, hai công thức chênh nhau 0,0007 $R$, còn sai số thì lớn hơn ba lần thế. Đây chính là chồng đầu tiên trong bài thực hành trên giấy của bạn: khi lạnh, không ai thấy được bậc thứ ba. Muốn phân biệt chúng, bạn phải lên một nhiệt độ cao hơn nhiều. Ở đó, cái thang đi tiếp đến trọn một $R$, còn cái bướu của hai trạng thái không bao giờ vượt quá 0,44.

**Dòng cuối của bảng.** Giá trị tính từ phổ ở 90 °C là 7,1209, tức là 3,5835 $R$. Cái thang của ta cho 3,5802. Vậy những người tính ra nó có trong tổng của họ nhiều hơn là các bậc đều nhau cho dao động và $\tfrac72R$ cho phần còn lại. Chúng tôi không tra xem họ đã thêm gì. Trung bình của hai phương trình thấp hơn giá trị của họ 0,10 % và thấp hơn giá trị của ta 0,01 %. Đó không phải là lí do để tự hào. Phép tính tốt hơn là của họ, còn sự khớp nhau sít sao của ta một phần là do may.

**Nhiệt độ tốt nhất.** Nhiệt độ cao nhất. Khi lạnh, phần còn lại nhỏ, nên cùng một sai số lại là một phần lớn của nó. Nhiệt dung ở −30 °C đo được tốt như hai số kia, thế mà nó xác định bậc kém hơn năm lần.

**Sai số của ai?** Trước khi dùng một sai số, hãy xem nó từ đâu ra. Các tác giả có hai ước lượng. Một là 0,06 %, tính từ mọi thứ có thể sai trong bộ dụng cụ. Hai là 0,07 %, và nó lấy từ việc so sánh với phổ. Với câu hỏi của ta, chỉ ước lượng thứ nhất là dùng được. Nếu bạn lấy độ lớn của sai số *từ* sự khớp nhau, bạn không thể dùng nó để chứng minh sự khớp nhau. Ở đây hai ước lượng gần như bằng nhau, nên không có gì thay đổi.

**Đây có phải là một phép thử không?** Với *chân của cái bướu* thì phải. Thừa số được đưa vào, bậc đến từ ánh sáng, nhiệt dung đến từ một dây đốt, và không có gì được chỉnh cho khớp. Với $\tfrac72R$ thì chỉ là nửa phép thử. Ta đã nhận nó như điều cho trước. Nhưng nếu nó sai một phần trăm thì ba phần còn lại sẽ cho ba bậc khác nhau.

## Sáu con số không phải là sáu điểm {#sec:prt-lab-six}

Bảng có sáu giá trị đo. Thật muốn vẽ sáu điểm. Nhưng hai dòng ấy lấy từ *cùng một* phép đo, xử lí bằng hai phương trình cho chất khí. Hiệu của chúng cho biết việc xử lí chắc đến đâu. Nó không cho biết dây đốt chắc đến đâu. Vậy ở đây có ba điểm, và mỗi điểm có sai số mà các tác giả ước lượng. Nếu ai đó cho bạn xem một độ phân tán nhỏ, hãy hỏi cái gì đã được lặp lại.
