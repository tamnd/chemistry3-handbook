---
title: Ba dụng cụ, ba kích thước
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/07-three-tools-three-sizes.md
source_hash: de667d94
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong phòng thí nghiệm có một cái chai nhỏ đựng những hạt vàng trong nước, gần như cùng một kích thước. Đó là một mẫu chuẩn, bán cho mọi người để thử máy của mình. Một bài báo năm 2012 liệt kê các dụng cụ khác nhau nói gì về hai chất lỏng như thế [@wohlleben2012]. Bạn sẽ viết kích thước nào lên nhãn?

| Dụng cụ | Nó nhìn vào cái gì | Vàng nhỏ | Vàng lớn hơn |
| --- | --- | --- | --- |
| kim dò độ cao (AFM) | từng hạt trên một tấm phẳng | 8,5 nm | 24,9 nm |
| kính hiển vi electron, nhìn xuyên qua hạt (TEM) | ảnh của từng hạt | 8,9 nm | 27,6 nm |
| tia X ở góc nhỏ (SAXS) | phần kim loại, mọi hạt cùng lúc | 9,1 nm | 24,9 nm |
| kính hiển vi electron, nhìn từ trên xuống (SEM) | ảnh của từng hạt | 9,9 nm | 26,9 nm |
| đường bay của hạt mang điện qua không khí (DMA) | lực cản trong không khí | 11,3 nm | 28,4 nm |
| sự nhấp nháy của ánh sáng ở 173° (DLS) | điệu nhảy trong nước | 13,5 nm | 28,6 nm |
| sự nhấp nháy của ánh sáng ở 90° (DLS) | điệu nhảy trong nước | | 26,5 nm |

Với vàng nhỏ, các con số đi từ 8,5 đến 13,5 nm. Với vàng lớn hơn, vẫn một dụng cụ là sự nhấp nháy cho hai kích thước ở hai góc. Có ai sai không? Ngay cả điều đó cũng không. Các dụng cụ trả lời những câu hỏi khác nhau.

## Ba trung bình của một hỗn hợp {#sec:stl-three-means}

Có hai điều tạo ra sự khác nhau. Điều thứ nhất bạn đã biết: cái kim chạm vào kim loại, còn điệu nhảy thì cảm thấy kim loại cùng lớp áo của nó và phần nước đi theo. Điều thứ hai là về đám đông. Không thứ bột nào chỉ có hạt một cỡ.

::: definition def:stl-polydispersity (Độ đa phân tán) {lean="none: một định nghĩa"}
**Độ đa phân tán** cho biết các kích thước trong một đám đông không đều đến mức nào. Người ta cho nó bằng độ lệch chuẩn của các đường kính chia cho trung bình của chúng. Đến khoảng 0,1 thì người ta nói đó là các hạt "một cỡ".
:::

Bây giờ hãy lấy trung bình. Một người đếm hạt trong một bức ảnh cho mỗi hạt một lá phiếu. Một người cân thì cho mỗi hạt số phiếu bằng khối lượng của nó, tức là $d^3$. Ánh sáng cho nó $d^6$ phiếu. Viết trên một hàng:
$$ d_n = \frac{\sum N d}{\sum N} , \qquad d_m = \frac{\sum N d^4}{\sum N d^3} , \qquad d_I = \frac{\sum N d^6}{\sum N d^5} . $$ {#eq:stl-means}

Ở đây $N$ là số hạt có kích thước $d$. Trung bình cuối có luỹ thừa bậc năm ở dưới mẫu, vì sự nhấp nháy lấy trung bình của $D$, mà $D$ đi theo $1/d$.

::: example ex:stl-means (Một hạt trong một nghìn)
Trong một chất lỏng, cứ mỗi hạt 200 nm thì có 1000 hạt 20 nm. Ba dụng cụ nói gì?

*Theo số hạt.* $(1000 \times 20 + 200)/1001 = 20{,}2$ nm.

*Theo khối lượng.* Một hạt lớn có thể tích của 1000 hạt nhỏ, nên hai loại nặng bằng nhau. Trung bình là $(20 + 200)/2 = 110$ nm.

*Theo ánh sáng.* Hạt lớn gửi ra $10^6$ lần lượng ánh sáng của một hạt nhỏ, và 1000 lần lượng của tất cả các hạt nhỏ cộng lại. Trung bình là 198 nm.

*Nhìn lại.* 20, 110 và 198 nm, mà không ai mắc lỗi. Một phiếu số liệu viết "kích thước: 198 nm (DLS)" là đúng, và 999 trong số 1000 hạt lại nhỏ bằng một phần mười con số ấy. Con số của dụng cụ là một trung bình, và chữ viết sau nó cho biết là trung bình của cái gì.
:::

::: figure fig:stl-three-means {fig=p8-10-three-means width=1}
Hỗn hợp của ví dụ trên. Hàng trên đếm các hạt, hàng giữa cân chúng, còn hàng dưới hỏi chúng gửi ra bao nhiêu ánh sáng. Dấu đánh cho biết trung bình của mỗi hàng. Tính toán.
:::

## Sự chuyên chế của hạt lớn {#sec:stl-tyranny}

Luỹ thừa bậc sáu có hai mặt cay đắng. Vài mảnh lớn che khuất mọi hạt nhỏ. Và một loại hạt nhỏ thứ hai có thể nấp bên cạnh một loại lớn hơn một chút, đến mức không ai nghe nói về nó.

::: figure fig:stl-few-large {fig=p8-10-a-few-large-ones width=1}
Sự nhấp nháy nói gì về các hạt 20 nm khi một phần nhỏ khối lượng nằm trong những cục rộng gấp mười. Một phần trăm là đủ để kết quả lớn gấp năm lần. Tính toán.
:::

Một phần trăm khối lượng nằm trong các cục 200 nm biến 20 nm thành 110 nm. Vì thế những người đo theo cách này dùng cốc thật sạch, lọc nước, và sợ bụi. Nhìn chất lỏng dưới một góc lớn cũng giúp được, vì các mảnh lớn gửi phần lớn ánh sáng của mình gần như thẳng về phía trước.

Tác giả của bảng ở trên cũng đã thử mặt thứ hai. Ông trộn các hạt latex có hai kích thước. Khi loại thứ hai chiếm 5 phần trăm khối lượng, sự nhấp nháy không cho thấy nó, trừ một trường hợp. Một máy li tâm, trong đó các hạt chạy lần lượt từng loại, tìm ra các phần với sai số khoảng một phần trăm [@wohlleben2012].

Quy tắc cho một phiếu số liệu gồm ba câu hỏi. *Dụng cụ nào? Trung bình nào? Đám đông rộng đến đâu?* Nếu thiếu một câu trả lời thì "kích thước" chỉ là một nửa con số.

## Hạt trong không khí {#sec:stl-grains-in-air}

Các định luật của chương này cũng đúng trong chất khí. Độ nhớt của không khí chỉ bằng một phần năm mươi của nước, và nó hầu như không đẩy thứ gì lên. Vậy mọi thứ rơi nhanh hơn, và mọi thứ nhảy múa nhiều hơn.

Nhưng những hạt nhỏ nhất cần thêm một ý nữa. Với một quả cầu lớn, không khí là một chất liền mạch. Với một quả cầu 0,1 µm, nó là một đám đông phân tử với nhiều khoảng trống, vì một phân tử không khí bay 67 nm rồi mới đụng một phân tử khác. Một quả cầu như thế lách qua được. Lực cản chia cho
$$ C = 1 + K\left(\qty{1.165}{} + \qty{0.483}{}\,\mathrm{e}^{-\qty{0.997}{}/K}\right) , \qquad K = \frac{2\ell}{d} , $$ {#eq:stl-slip}
với $\ell = 67{,}3$ nm cho không khí trong phòng. Các con số này đo bằng những quả cầu latex [@kim2005slip].

::: example ex:stl-air (Từ trần nhà xuống sàn)
Không khí trong một căn phòng đóng kín đứng yên. Một quả cầu có khối lượng riêng của nước bắt đầu ở 2 m phía trên sàn. Nó ở lại trong không khí bao lâu, nếu nó rộng 10; 2,5 hoặc 1 µm? Độ nhớt là $1{,}83\times10^{-5}$ Pa s.

*Với 1 µm.* $K = 0{,}135$, và $C = 1{,}16$. Vậy
$$ u = \qty{1.16}{} \times \frac{1000 \times \qty{9.81}{} \times (\qty{1.0}{}\times10^{-6})^2}{18 \times \qty{1.83}{}\times10^{-5}} = \qty{3.4}{}\times10^{-5}\ \mathrm{m/s} , $$
và $2{,}0/(3{,}4\times10^{-5}) = 5{,}8\times10^{4}$ s, khoảng 16 giờ.

*Với các hạt kia.* 2,5 µm cần 2,8 giờ và 10 µm cần 11 phút.

*Nhìn lại.* Không căn phòng nào lặng như căn phòng này. Một người đi qua nó làm không khí chuyển động nhiều xentimét mỗi giây, nhanh gấp một nghìn lần một hạt như thế rơi. Vậy một hạt 1 µm đi theo không khí, và thứ đưa nó ra khỏi phòng là một cửa sổ mở hoặc một bức tường. Vì thế những người lo về bụi nói đến không khí trong lành, chứ không nói đến việc chờ đợi.
:::

::: figure fig:stl-in-air {fig=p8-10-grains-in-air width=1}
Thời gian cho 2 m không khí lặng theo kích thước, cho các quả cầu có khối lượng riêng của nước. Đường mảnh bỏ qua sự lách. Đây là mô hình không khí lặng, không phải một căn phòng thật. Tính toán.
:::

Bụi làm gì với con người, và người ta đo nó ở nơi làm việc ra sao, là chuyện của Tập E5, không phải của sách này.

::: check chk:stl-tools (Tự kiểm tra)
1. Trong một chất lỏng, các hạt 10 nm và các hạt 100 nm có *khối lượng* bằng nhau. Cứ một hạt lớn thì có bao nhiêu hạt nhỏ? Trung bình theo số hạt là bao nhiêu?
2. Một phiếu số liệu viết "kích thước trung bình 40 nm". Bạn hỏi ba câu nào?
3. Với vàng lớn hơn, mọi dụng cụ khớp nhau trong khoảng 15 phần trăm, còn với vàng nhỏ thì không. Hãy nêu một lí do vì sao một lớp áo hay một lớp nước tạo ra sự khác nhau này.
4. Một giọt sương mù 10 µm và một giọt 1 µm bắt đầu ở trần nhà. Giọt nhỏ hơn cần thời gian gấp mấy lần? Vì sao con số hơi nhỏ hơn 100?
:::
