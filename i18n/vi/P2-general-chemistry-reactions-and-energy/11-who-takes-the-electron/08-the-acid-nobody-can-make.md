---
title: Dung dịch acid không ai pha được
source: content/P2-general-chemistry-reactions-and-energy/11-who-takes-the-electron/08-the-acid-nobody-can-make.md
source_hash: b5342580
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, một máy tính bỏ túi và giấy kẻ ô, hoặc một bảng tính trên máy tính. Một chương trình đã gõ các con số từ ảnh chụp trang sách in, và lần gõ thứ hai, cũng do một chương trình, cho kết quả y như vậy. Chưa có người nào so chúng với trang giấy.

## Câu hỏi

Mỗi số vôn trên cái thang là của những dung dịch 1 mol/L. Nghe thì dễ: cân acid, thêm nước cho đủ, đọc đồng hồ. Nhưng @sec:the-potential-table còn để ngỏ một điều. Bảng không nói về một dung dịch 1 mol/L có thật. Trong dung dịch thật, các ion chen chúc nhau, và quanh mỗi ion có nhiều ion trái dấu hơn ion cùng dấu. Điều đó giữ chúng lại một chút. Bảng nói về một dung dịch trong đó không ion nào cảm thấy ion nào, và không cái chai nào đựng một chất lỏng như thế.

Năm 1954, Roger Bates và Vincent Bower đã cho biết số vôn của nó, chính xác đến một phần trăm milivôn [@bates1954]. Làm sao đo được một chất lỏng không tồn tại?

@fig:ele-bower-cell cho thấy pin của họ. Ở bên trái hydrogen nhường electron, ở bên phải silver chloride nhận, và cả hai đứng trong cùng một dung dịch hydrochloric acid. Vì vậy nó không cần cầu muối, mà có cầu muối thì lại thêm sai số của chính cái cầu.

::: figure fig:ele-bower-cell {fig=p2-11-bower-cell width=0.8}
Pin của Bates và Bower, vẽ đơn giản đi. Phản ứng là $\ce{1/2 H2 + AgCl -> Ag + H+ + Cl-}$, với một electron. Đây là hình vẽ, không phải ảnh chụp.
:::

::: lab lab:ele-bates-bower (Những số vôn của năm 1954) {kind=data data=bates-bower-1954}

Đừng dựng pin này. Hydrogen lấy từ bình có thể nổ trong không khí. Mọi việc ở đây đều làm với các con số.

Lượng chất tính bằng mol cho một kilôgam nước, gọi là [nồng độ molan]{.idx} $m$. Với acid loãng như thế này, nó gần như cùng con số với mol/L, và nó không thay đổi khi pin ấm lên. Hydrogen ở áp suất 1 atm.

| $m$, mol/kg | $E$ ở 0 °C, V | $E$ ở 25 °C, V | $E$ ở 60 °C, V |
| --- | --- | --- | --- |
| 0,001 | 0,56330 | 0,57909 | 0,59525 |
| 0,002 | 0,53131 | 0,54418 | 0,55628 |
| 0,005 | 0,48931 | 0,49840 | 0,50517 |
| 0,01 | 0,45787 | 0,46412 | 0,46694 |
| 0,02 | 0,42669 | 0,43019 | 0,42909 |
| 0,05 | 0,38588 | 0,38579 | 0,37969 |
| 0,07 | 0,37094 | 0,36957 | 0,36174 |
| 0,1 | 0,35505 | 0,35233 | 0,34275 |

Đây là những giá trị đã làm trơn. Các tác giả đo rất nhiều pin, riêng ở 25 °C là 81 pin, rồi tính bảng này từ các đường của họ.

**Việc của bạn.** Dùng cột 25 °C.

1. **Định luật.** Pin tạo ra một $\ce{H+}$ và một $\ce{Cl-}$ cho mỗi electron. Hãy chứng tỏ rằng phương trình Nernst cho $E = E^\circ - 2 \times \qty{0.05916}{V} \times \log m$, nếu các ion không tác dụng lên nhau.
2. **Cách dễ.** Vẽ $E$ theo $\log m$ và kẻ một đường thẳng. Đọc nó ở $\log m = 0$, tức là 1 mol/kg. Độ dốc có đúng như định luật đòi hỏi không?
3. **Bỏ phần logarit đi.** Tính $y = E + \qty{0.11832}{V} \times \log m$ cho mỗi hàng. Nếu định luật ở bước 1 đúng thì cả tám số phải bằng nhau. Chúng có bằng nhau không?
4. **Đi về phía acid loãng.** Trong một lượng nước vô tận, các ion ở xa nhau, và ở đó $y$ là $E^\circ$. Vẽ $y$ theo $m$. Bạn có đọc được nó ở $m = 0$ không?
5. **Một trục tốt hơn.** Vẽ $y$ theo $\sqrt{m}$. Kẻ một đường thẳng qua cả tám điểm, rồi một đường qua bốn dung dịch loãng nhất. Mỗi đường cắt trục ở đâu?
6. **Giá trị của bạn.** Viết $E^\circ$ và nó có thể sai bao nhiêu. Hãy làm việc này trước khi đọc tiếp.
:::

## So sánh

Hãy tự làm phần của mình trước.

**Cách dễ.** Đường thẳng của bước 2 có độ dốc −0,113 V chứ không phải −0,118 V, và nó cho 0,238 V. Ở bên trái của @fig:ele-bower-emf trông nó rất đẹp. Không điểm nào cách nó quá 1 mV. Vậy mà nó sai đến 16 mV, vì nó giấu một chỗ cong nhỏ trong một thang dài.

**Phần còn lại.** Khi bỏ logarit, $y$ đi từ 0,22413 V ở dung dịch loãng nhất đến 0,23401 V ở dung dịch đặc nhất. Vậy acid đặc hơn thì tỏ ra như thể nó có ít ion hơn số người ta đã cân vào. Bên phải của hình cho thấy cái khó của bước 4. Đường cong dốc nhất ở ngay cạnh trục, nơi không có số đo nào.

::: figure fig:ele-bower-emf {fig=p2-11-bower-emf width=1}
Tám pin ở 25 °C. Bên trái: số vôn theo logarit, với một đường thẳng kéo dài đến 1 mol/kg. Bên phải: số vôn đã bỏ phần logarit, trên một thang mịn hơn 25 lần [@bates1954, Table 2].
:::

**Căn bậc hai.** Vì sao $\sqrt{m}$ lại tốt hơn? Peter Debye và Erich Hückel đã tính xem đám đông các ion làm gì. Trong dung dịch loãng, tác dụng ấy tăng theo căn bậc hai của nồng độ molan. Trong @fig:ele-bower-extrapolation, đúng là các dung dịch loãng nằm gần như trên một đường thẳng. Cả tám điểm cho 0,2236 V, bốn điểm loãng nhất cho 0,2226 V và ba điểm loãng nhất cho 0,2225 V. Bỏ dần các dung dịch đặc thì giá trị giảm dần, vậy là vẫn chưa đến đích.

::: figure fig:ele-bower-extrapolation {fig=p2-11-bower-extrapolation width=1}
Vẫn tám pin ấy, vẽ theo căn bậc hai của nồng độ molan. Bên phải: phần trong khung đứt nét, với ba con đường đi tới trục. Ở đó, đường thẳng và đường cong qua bốn điểm cách nhau 0,2 mV.
:::

Lí thuyết của họ còn cho biết đường ấy cong thế nào: hãy đặt $\sqrt{m}/(1+\sqrt{m})$ lên trục. Bây giờ bốn dung dịch loãng nhất cho 0,22245 V và ba dung dịch loãng nhất cho 0,22240 V, gần như một. Bates và Bower dùng một dạng dài hơn của lí thuyết này và tìm được 0,22234 V.

**Độ không đảm bảo nào là trung thực?** Các đường thẳng của bảng tính hứa hẹn chưa đến 0,1 mV. Nhưng giá trị của bạn đã dịch đi 0,2 mV khi bạn đổi con đường đi tới trục, và không sai số nào của phép khớp đường cho bạn biết điều đó. Những người làm nghề cũng gặp cái khó ấy. Một bộ số liệu cũ hơn đã được ba nhóm xử lí, và họ được 0,22246; 0,22230 và 0,22254 V [@bates1954, Table 7]. Vậy "0,2224 V, sai vài phần mười milivôn" là một câu trả lời tốt. Trên thang ghi 0,222 V, và với mọi việc trong chương này thì thế là đủ.

**Bạn được gì?** Bây giờ bạn có thể quay lại hỏi từng dung dịch acid thật xem nó trông như có bao nhiêu ion. Ở 0,1 mol/kg, số vôn chỉ hợp với 0,080 mol/kg. Vì vậy @eq:ele-nernst dùng tốt cho dung dịch loãng, và sai một chút với các dung dịch trong phòng thí nghiệm của trường.

## Thay đổi một điều

- Làm lại các bước 3 và 5 ở 0 °C, khi hệ số là 0,10840 V thay cho 0,11832 V. Các tác giả có 0,23655 V.
- Ở 60 °C hệ số là 0,13221 V, và các tác giả có 0,19649 V. Trong ba nhiệt độ, nhiệt độ nào cho bạn giá trị tốt nhất?
- Ở 10 °C hệ số là 0,11237 V, và trong bài báo có một số bị in sai. Theo thứ tự của bảng chúng tôi, bài báo ghi 0,57019; 0,53701; 0,49351; 0,46091; 0,42853; 0,38636; 0,37089 và 0,35444 V. Số nào sai, và đáng lẽ nó là bao nhiêu? Gợi ý: lấy giá trị ở 25 °C trừ đi từng số. Hiệu phải thay đổi đều theo $\log m$.
- Bỏ dung dịch loãng nhất đi. Nó khó đo nhất, vì ở đó một chút chất bẩn cũng gây hại nhiều nhất. Giá trị của bạn dịch đi bao nhiêu?

## Câu trả lời của chúng tôi

Ở đây cũng vậy, hãy tự làm phần của mình trước.

**Ba nhiệt độ.** Đường thẳng qua bốn dung dịch loãng nhất cho các giá trị này.

| | 0 °C | 25 °C | 60 °C |
| --- | --- | --- | --- |
| $\sqrt{m}$ trên trục, V | 0,23678 | 0,22263 | 0,19687 |
| $\sqrt{m}/(1+\sqrt{m})$ trên trục, V | 0,23662 | 0,22245 | 0,19666 |
| Bates và Bower, V | 0,23655 | 0,22234 | 0,19649 |

Giá trị tốt nhất là ở 0 °C, hơn một chút. Với trục thứ nhất, bạn cao hơn 0,2; 0,3 và 0,4 mV, với trục thứ hai là 0,1; 0,1 và 0,2 mV. Trong nước ấm đường cong dốc hơn, nên đoạn cuối cùng đến trục cũng dài hơn.

**Chỗ in sai ở 10 °C.** Đó là 0,42853 V ở 0,02 mol/kg, và 0,42863 V thì hợp. Số vôn ở 25 °C trừ số vôn ở 10 °C là 3,21 mV ở 0,01 mol/kg và −0,57 mV ở 0,05. Nếu đi đều từ số này đến số kia thì ở giữa phải gần 1,56 mV, còn số in cho 1,66.

**Khi bỏ dung dịch loãng nhất.** Đường thẳng qua ba dung dịch tiếp theo, từ 0,002 đến 0,01 mol/kg, cho 0,2227 V với $\sqrt{m}$ và 0,2225 V với trục cong. Giá trị tăng lên nhiều nhất 0,1 mV. Vậy kết quả không phụ thuộc vào riêng dung dịch khó đo nhất.
