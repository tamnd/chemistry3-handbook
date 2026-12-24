---
title: Sáu bước
source: content/T1-chemical-engineering-principles/03-the-balance/03-six-steps.md
source_hash: fdf8e439
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một bài toán với hai dòng và năm con số. Việc đầu tiên bạn làm là gì? Đa số người ta tìm một công thức rồi thay số vào. Với bài nhỏ, cách ấy có khi được. Với cả một nhà máy, nó kết thúc bằng một trang đầy những con số chẳng thuộc về cái gì.

Đây là một cách tốt hơn. Nó có sáu bước, lúc nào cũng như nhau. Phép tính đầu tiên nằm ở bước *cuối cùng*.

::: figure fig:mbl-six-steps {fig=t1-03-six-steps width=1 interactive=mbl-six-steps-on-the-syrup}
Sáu bước trên một tấm thẻ. Hãy chép ra một mẩu giấy và để cạnh bạn trong suốt chương này. Trong bản chuyển động, tấm thẻ được điền dần từng bước cho một bài toán.
:::

## Tấm thẻ {#sec:mbl-the-card}

1. **Vẽ.** Mỗi thiết bị một hộp, mỗi dòng một mũi tên. Cho mỗi mũi tên một số thứ tự và một cái tên.
2. **Chọn đường bao.** Vẽ nét chấm và khép kín. Chỉ những mũi tên mà nó cắt mới nằm trong phép cân bằng.
3. **Chọn cơ sở.** Một lượng hoặc một khoảng thời gian, ghi ở đầu trang.
4. **Ghi những gì đã biết.** Đặt mỗi con số cạnh mũi tên của nó, và cho mỗi số còn thiếu một chữ cái.
5. **Đếm.** Có đủ bao nhiêu phương trình cho bấy nhiêu chữ cái không? Mục sau nói về bước này.
6. **Giải và kiểm tra.** Bắt đầu từ mối nối. Rồi thử lại đáp số bằng một phép cân bằng mà bạn *chưa* dùng.

@fig:mbl-six-steps có một hình nhỏ cho mỗi bước. Vì sao vẽ trước tiên? Một bài văn đưa ra các con số theo thứ tự người ta viết, và hiếm khi đó là thứ tự bạn cần. Bản vẽ đặt mỗi con số vào chỗ của nó. Khi một con số không có chỗ trong bản vẽ của bạn, thì hoặc bản vẽ thiếu một mũi tên, hoặc chẳng ai cần con số ấy.

## Si-rô, từng bước một {#sec:mbl-syrup}

Bây giờ đến câu hỏi ở phần *Dự đoán*. 1000 kg nước mía có 15 phần trăm đường, và được đun cô lại đến 65 phần trăm. Nhà máy lớn làm việc này trong một bình kín gọi là nồi cô đặc.

::: example ex:mbl-syrup (Từ nước mía đến si-rô)
*1. Vẽ.* Một hộp là nồi cô đặc. Dòng 1 là nước mía, dòng 2 là si-rô, dòng 3 là hơi nước.

*2. Đường bao* đi quanh hộp và cắt cả ba mũi tên.

*3. Cơ sở:* 1000 kg nước mía.

*4. Đã biết:* nước mía là 1000 kg với 15,0 phần trăm đường. Si-rô có 65,0 phần trăm. Hơi nước là nước nguyên chất. *Còn thiếu:* khối lượng $m_2$ của si-rô và khối lượng $m_3$ của hơi nước.

*5. Đếm.* Có hai chữ cái. Có hai chất, đường và nước, nên viết được hai phép cân bằng. Vừa đủ.

*6. Giải.* Đường là mối nối, vì nó chỉ rời đi theo một mũi tên: 150 kg đi vào, và 150 kg nằm trong si-rô. Đó là 65,0 phần trăm của si-rô, nên
$$ m_2 = \frac{\qty{150}{kg}}{\qty{0.65}{}} = \qty{230.8}{kg} . $$
Toàn bộ khối lượng cho hơi nước:
$$ m_3 = \qty{1000}{kg} - \qty{230.8}{kg} = \qty{769.2}{kg} . $$

*Kiểm tra* bằng nước, thứ ta chưa dùng. Vào: 85 phần trăm của 1000 kg, tức 850 kg. Ra: 35 phần trăm của 230,8 kg, tức 80,8 kg, và 769,2 kg hơi nước. Cộng lại là 850,0 kg. Kết quả khớp.
:::

::: figure fig:mbl-syrup-sheet {fig=t1-03-syrup-sheet width=1}
Nồi cô đặc với đường bao và bảng các dòng. Hàng nào cũng khớp: số dưới dòng 1 bằng tổng các số dưới dòng 2 và dòng 3.
:::

Còn lại khoảng 230 kg si-rô. Bạn đoán 500 à? Đa số người ta cũng đoán như bạn. Phần trăm tăng lên khoảng bốn lần, nên khối lượng phải giảm đi cũng chừng ấy lần, vì đường vẫn là chỗ đường ấy. @fig:mbl-syrup-in-widths cho thấy điều đó mà không cần con số nào.

::: figure fig:mbl-syrup-in-widths {fig=t1-03-syrup-in-widths width=1}
Vẫn phép cân bằng ấy, vẽ thành các dải. Dải đường rộng bằng nhau ở hai bên. Gần hết dải nước rộng rẽ lên trên và rời đi.
:::

## Lúc đầu chậm, về cuối dốc {#sec:mbl-steep-end}

Bạn lấy 100 kg nước ra khỏi 1000 kg nước mía. Nó đậm lên được bao nhiêu? Một phần sáu thì dễ tính: 150 kg trong 900 kg là 16,7 phần trăm. Chẳng hơn 15 là mấy. Bạn lấy tiếp 100 kg nữa: 18,8 phần trăm. Chậm thật.

::: figure fig:mbl-strength-against-water-lost {fig=t1-03-strength-against-water-lost width=1 interactive=mbl-evaporate-slider}
Phần đường theo lượng nước đã rời đi, cho 1000 kg nước mía có 15 phần trăm. Trong bản chuyển động, bạn lấy bớt nước ra và theo dõi thanh si-rô.
:::

Nhưng hãy nhìn phía bên phải của @fig:mbl-strength-against-water-lost. Từ 700 đến 769 kg, tức 69 kg nước cuối cùng, phần đường nhảy từ 50 lên 65 phần trăm. Cũng là một kilôgam nước, vì sao lúc đầu nó làm được ít thế mà về cuối lại làm được nhiều thế? Vì phần đường là lượng đường chia cho *tất cả*, mà về cuối thì "tất cả" còn ít. Công thức nói điều đó trong một dòng. Nếu $m_3$ là lượng nước đã rời đi,
$$ w_2 = \frac{\qty{150}{kg}}{\qty{1000}{kg} - m_3} . $$ {#eq:mbl-strength}

Đoạn cuối của việc đun cô là đoạn cần một bàn tay cẩn thận. Chỉ quá vài kilôgam nước là si-rô đã đặc đến mức máy bơm không bơm nổi.

## Phép cân bằng mà bạn chưa dùng {#sec:mbl-unused-balance}

Bước kiểm tra không phải để trang trí. Hãy xem bài sau đây, ở đó bước kiểm tra thật sự có việc để làm.

::: example ex:mbl-sea (Nước ngọt từ biển)
*Câu hỏi.* Một nhà máy tách 1000 kg nước biển có 35 g muối trong mỗi kilôgam. Nó cho ra nước ngọt có 0,5 g/kg và nước muối đặc có 65 g/kg. Được bao nhiêu nước ngọt? Con số 35 g/kg là giá trị trung bình của các đại dương [@wikipediaseawater2026]. Các con số khác là của chúng tôi.

*Vẽ, đường bao, cơ sở.* Một hộp, một mũi tên vào, hai mũi tên ra. Cơ sở là 1000 kg nước biển.

*Còn thiếu:* nước ngọt $m_2$ và nước muối đặc $m_3$. Hai chữ cái, hai chất.

*Giải.* Không chất nào chỉ rời đi theo một mũi tên, nên không có mối nối. Ta cần cả hai phương trình. Toàn bộ khối lượng, và muối tính bằng gam:
$$ m_2 + m_3 = 1000 , \qquad \qty{0.5}{}\,m_2 + 65\,m_3 = \qty{35000}{} . $$
Phương trình thứ nhất cho $m_3 = 1000 - m_2$. Thay vào phương trình thứ hai thì được $65{\,}000 - 64{,}5\,m_2 = 35{\,}000$. Vậy
$$ m_2 = \frac{\qty{30000}{g}}{\qty{64.5}{g/kg}} = \qty{465.1}{kg} , $$
và nước muối đặc là 534,9 kg.

*Kiểm tra* bằng nước. Vào: $1000 - 35 = 965$ kg. Trong nước ngọt: 464,9 kg. Trong nước muối đặc: $534{,}9 \times 0{,}935 = 500{,}1$ kg. Cộng lại 965,0 kg. Kết quả khớp.

*Nhìn lại.* Có 0,23 kg muối đi theo nước ngọt và 34,77 kg đi theo nước muối đặc. Hơn một nửa nước biển quay trở lại.
:::

::: figure fig:mbl-check-with-the-other-substance {fig=t1-03-check-with-the-other-substance width=1}
Bảng của nước biển. Hàng muối và hàng tổng đã dùng để tìm đáp số. Hàng nước chưa dùng, nên nó thử lại được đáp số.
:::

Vì sao phép cân bằng *chưa dùng* lại quan trọng đến thế? Giả sử bạn viết phần kiểm tra là "vào: 1000, ra: 465,1 và 534,9". Tổng là 1000, trông rất ổn. Nhưng chính bạn *làm ra* số 534,9 bằng cách lấy 1000 trừ 465,1. Cách kiểm tra này khớp với mọi con số, kể cả một con số sai. Một cách kiểm tra không bao giờ báo sai thì không phải là kiểm tra. Trong @fig:mbl-check-with-the-other-substance, hàng dùng để thử được đánh dấu.

::: figure fig:mbl-check-first-sum {fig=t1-03-check-first-sum width=1}
Câu hỏi tự kiểm tra. Ba cái hộp. Ở mỗi hộp, bạn cân bằng chất nào trước, và ở hộp nào không có mối nối?
:::

::: check chk:mbl-six-steps
1. Trả lời câu hỏi của @fig:mbl-check-first-sum.
2. Từ 1000 kg của vẫn thứ nước mía ấy, người ta lấy ra 500 kg nước. Khi đó nó có bao nhiêu phần trăm đường? Hãy đoán trước, rồi dùng @eq:mbl-strength.
3. Một người bạn giải bài, tìm được 40 kg và 60 kg, rồi viết "kiểm tra: 40 + 60 = 100". Bạn hỏi gì?
4. Theo bạn, trong sáu bước thì bước nào hay bị bỏ qua nhất? Lần gần đây nhất, *bạn* đã bỏ qua bước nào?
:::
