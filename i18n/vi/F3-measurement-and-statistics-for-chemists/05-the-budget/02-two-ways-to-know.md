---
title: Hai cách để biết
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/02-two-ways-to-know.md
source_hash: f333a1a5
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm chỗ còn để mở đang chờ năm con số. Tất cả phải tính bằng cùng một loại tiền, nếu không về sau bạn không cộng được. Ta dùng độ không đảm bảo đo chuẩn của @def:val-standard-uncertainty, tức khoảng cách điển hình đến giá trị thật, và tính nó bằng phần trăm của kết quả.

Lấy một con số như thế ở đâu? Với tay người bơm thì dễ, vì bạn đã theo dõi nó.

## Bạn có thể nhìn nó xảy ra {#sec:bud-type-a}

Trong bài thực hành ở Chương 3 bạn đã bơm cùng một ống tiêm 20 lần. Trong lần chạy mô phỏng của chúng tôi, các khối lượng phân tán với $s = 0{,}097$ g. Đó là phần của một lần bơm. Ở đây có năm lần bơm vào một cốc, và các sai số của chúng không liên quan gì đến nhau, nên bình phương của chúng cộng lại. Tổng phân tán với
$$ \sqrt{5} \times \qty{0.097}{g} = \qty{0.22}{g}, $$
tức 0,43 phần trăm của 50,7 g (@fig:bud-type-a).

::: figure fig:bud-type-a {fig=f3-05-type-a width=0.9}
Tay người bơm, theo dõi 20 lần. Hàng trên là khối lượng của 20 lần bơm riêng lẻ, như ở Chương 3. Hàng dưới là điều chúng cho biết trước về năm lần bơm vào một cốc. Khoảng vẽ ở đây rộng một độ không đảm bảo đo chuẩn về mỗi phía. Số mô phỏng.
:::

Để biết điều này bạn không cần đến năm lần bơm hôm nay. Bạn có thể dùng các số đọc cũ, miễn là công việc như nhau: cùng ống tiêm, cùng người, cùng sự cẩn thận.

Bây giờ hãy thử làm thế với các vạch.

## Bạn chỉ có thể hỏi người khác {#sec:bud-type-b}

Giả sử vạch 10 mL nằm hơi quá xa, và mỗi lần bơm có 10,2 mL. Thế thì cả năm lần đều dư. Bơm hai mươi lần thì cả hai mươi lần đều dư. Độ phân tán không rộng thêm chút nào. Đây lại là cái đẩy chung của @sec:sca-shared-push, và bạn thấy nó trong @fig:bud-five-fills-one-mark.

::: figure fig:bud-five-fills-one-mark {fig=f3-05-five-fills-one-mark width=0.95}
Hai ống tiêm, mỗi ống bơm năm lần. (a) Vạch nằm đúng chỗ. (b) Vạch cho vào dư 0,2 mL. Hai nhóm phân tán như nhau, và không số đọc nào ở (b) cho biết nó lệch. Các con số là do chúng tôi đặt ra.
:::

Vậy ở đây các số đọc của bạn im lặng. Phải có người khác nói cho bạn biết, và đó là nhà sản xuất. Ống tiêm bán để dùng trong y tế phải theo một tiêu chuẩn. Với ống tiêm trên 5 mL, thể tích đẩy ra được phép lệch khỏi vạch nhiều nhất 4 phần trăm, còn với ống nhỏ hơn là 5 phần trăm [@campino2018]. Thế là bạn đã biết một điều. Đó mới là một giới hạn, chưa phải độ không đảm bảo đo chuẩn, và mục sau sẽ biến cái này thành cái kia.

::: definition def:bud-types (Loại A và loại B) {lean="none: định nghĩa về từ ngữ, không có gì để chứng minh"}
Khi bạn tính độ không đảm bảo đo từ độ phân tán của các lần đọc lặp lại, đó là **đánh giá loại A của độ không đảm bảo đo**. Khi bạn tìm được nó bằng bất cứ cách nào khác, đó là **đánh giá loại B của độ không đảm bảo đo**.
:::

"Bất cứ cách nào khác" là một cánh cửa rộng. Bản hướng dẫn kể ra những gì có thể đi qua đó [@jcgm2008, 4.3.1]. Có các phép đo cũ, và kinh nghiệm với những vật liệu và dụng cụ như thế. Có số liệu của nhà sản xuất, giấy chứng nhận hiệu chuẩn, và độ không đảm bảo ghi cạnh một con số trong sổ tay tra cứu. @fig:bud-type-b cho thấy ba trong số đó.

::: figure fig:bud-type-b {fig=f3-05-type-b width=1}
Ba nơi có thể cho một độ không đảm bảo loại B: dung sai in trên thuỷ tinh, một giấy chứng nhận, và một dòng trong bảng. Mọi con số trong hình đều là ví dụ.
:::

Chữ cái A hay B nói về cách bạn biết, không nói về nguyên nhân. Nếu bạn có mười ống tiêm của mười hãng và cân một lần bơm của mỗi ống, các vạch sẽ phân tán ngay trước mắt bạn. Khi đó cùng một nguyên nhân lại thuộc loại A. Còn nếu bạn chưa bao giờ thử tay mình mà chỉ phỏng đoán, thì đó là loại B.

## Phỏng đoán có tốt bằng đo không? {#sec:bud-a-guess}

Loại A nghe như khoa học, loại B nghe như lời đồn. Hãy xem một ví dụ rồi hãy kết luận.

Hai người cần độ không đảm bảo của cùng một pipette. Ann hút đầy hai lần, cân nước rồi tính $s$. Bo đọc giấy chứng nhận, trên đó hãng đã thử pipette một trăm lần. Bạn tin số của ai? Theo @eq:sca-s-of-s, giá trị $s$ tính từ hai lần đọc có độ không đảm bảo khoảng 70 phần trăm của chính nó. Nó gần như vô dụng, dù Ann đã tự tay đo.

Bản hướng dẫn nói thẳng: đánh giá loại B "có thể đáng tin cậy như đánh giá loại A" [@jcgm2008, 4.3.2]. Bản ấy nói thêm rằng điều này càng đúng khi loại A chỉ dựa trên vài lần đọc. Và hai loại không phải là tên của hai thứ không chắc chắn khác nhau. Cả hai đều cho một khoảng cách điển hình, và khi đã có con số rồi thì không ai nhìn ra nó từ đâu đến (@fig:bud-one-line-two-sources).

::: figure fig:bud-one-line-two-sources {fig=f3-05-one-line-two-sources width=0.8}
Một độ không đảm bảo, tìm bằng hai cách. Khoảng bên trái đến từ mười lần cân, khoảng bên phải đến từ một giấy chứng nhận. Trong bảng thành phần chúng có giá trị như nhau. Các con số là do chúng tôi đặt ra.
:::

Nhưng còn cái cân nhà bếp của ta? Không có giấy tờ nào đi kèm, và ta cũng chưa thử nó. Vậy ta phải phỏng đoán, và ta đoán rằng nó đúng trong vòng 2 phần trăm. Có được phép làm thế không?

Được, nếu bạn nói ra. Hãy viết "phỏng đoán" bên cạnh dòng ấy, và nói bạn dựa vào đâu. Khi đó người đọc nào biết rõ hơn sẽ thay bằng con số tốt hơn. Điều bạn không được làm là để trống dòng ấy. Một dòng trống không nói "tôi không biết". Nó nói "bằng không", và đó là phỏng đoán liều nhất.

Vì vậy bảng thành phần có một cột mà nhiều người quên: *làm sao biết?* Đến đây bảng của chúng ta trông như sau.

| Dòng | Ta biết gì | Làm sao biết? | Loại |
| ---------------- | -------------------- | ------------------------------ | ---- |
| vạch của ống tiêm | trong vòng ±4 phần trăm | tiêu chuẩn cho ống tiêm | B |
| hệ số của cân | trong vòng ±2 phần trăm | ta phỏng đoán | B |
| tay người bơm | $s = 0{,}097$ g cho một lần bơm | 20 lần bơm, mô phỏng | A |
| bước số của cân | 0,1 g, ở điểm không và lúc cuối | đọc trên mặt cân | B |
| nhiệt độ | từ 17 đến 23 °C | ta phỏng đoán cho một căn phòng | B |

Tay người bơm là dòng duy nhất mà bạn tìm được bằng cách làm đi làm lại. Một báo cáo chỉ nêu độ phân tán sẽ thiếu bốn trong năm dòng.

::: check chk:two-ways-to-know
1. Trên một cái chai ghi "0,100 mol/L ± 0,5 %". Với bạn, đó là loại A hay loại B? Còn với những người đã đóng chai?
2. Bạn cân cùng một hòn đá mười lần và tính $s/\sqrt{10}$. Hãy kể một điều chưa chắc về khối lượng mà con số này không chứa.
3. Một người bạn nói: "Mình bỏ nhiệt độ ra, vì mình chẳng biết nó là bao nhiêu." Bạn trả lời thế nào?
4. Ở Chương 4 bạn đã trừ một điểm không bị lệch khỏi mỗi số đọc. Trong bảng thành phần có còn dòng nào cho điểm không nữa không?
:::
