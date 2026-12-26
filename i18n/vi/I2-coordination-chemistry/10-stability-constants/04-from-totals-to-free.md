---
title: Từ lượng cho vào đến lượng tự do
source: content/I2-coordination-chemistry/10-stability-constants/04-from-totals-to-free.md
source_hash: 5653e23f
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi phần đều phụ thuộc vào ammonia *tự do*. Nhưng không ai cho "ammonia tự do" vào cốc. Người ta cho ammonia vào, rồi kim loại lấy mất một ít. Còn lại bao nhiêu?

## Một cái vòng, và cách ra khỏi nó {#sec:stb-circle}

Lấy 0,010 mol/L nickel và 0,10 mol/L ammonia. Đoán nhanh thì thế này: mỗi ion nickel có sáu chỗ, tức là 0,060 mol/L, vậy còn 0,040 mol/L tự do.

Thử xem. Khi có 0,040 mol/L tự do, số trung bình là 3,13 chứ không phải 6. Vậy nickel giữ 0,031 mol/L, cộng với lượng tự do thì được 0,071. Nhưng người ta đã cho vào 0,10. Lời đoán không khớp với chính nó.

::: figure fig:stb-where {fig=i2-10-where-is-the-ammonia width=1}
Ammonia ở đâu. Tất cả những gì đã cho vào thì hoặc tự do, hoặc bị giữ. Muốn biết bị giữ bao nhiêu, phải có số trung bình, mà muốn biết số trung bình thì phải có lượng tự do.
:::

Trông như một cái vòng. Muốn tìm phối tử tự do thì cần $\bar n$, và muốn tìm $\bar n$ thì cần phối tử tự do. Nhưng một cái vòng gồm hai điều kiện chính là một phương trình:

$$[\ce{L}] + c_\mathrm{M}\,\bar n([\ce{L}]) = c_\mathrm{L}$$

Một ẩn, và cả hai số hạng bên trái đều tính được với bất cứ giá trị nào bạn muốn thử. Với sáu bước, không có công thức đơn giản nào cho ra đáp số. Bạn cũng không cần. Bạn cần biết rằng *có* một đáp số, và chỉ một.

::: law law:stb-one-solution (Một đáp số)
Giả sử mọi $\beta_n$ đều dương. Khi đó vế trái của $[\ce{L}] + c_\mathrm{M}\,\bar n([\ce{L}]) = c_\mathrm{L}$ luôn tăng khi $[\ce{L}]$ tăng. Với mỗi $c_\mathrm{L} > 0$, có đúng một nồng độ tự do khớp với nó.
:::

Vì sao nó luôn tăng? Số hạng thứ nhất chính là $[\ce{L}]$. Số hạng thứ hai cũng chỉ có thể tăng, vì càng nhiều phối tử tự do thì bước nào cũng tiến tới, và số trung bình đi lên. (@exr:stb-one-answer có phần chứng minh. Nó ngắn, và trong đó có một điều bất ngờ.) Ở $[\ce{L}] = 0$, vế trái bằng 0, và nó lớn đến bao nhiêu cũng được. Một đường cong đi lên từ 0 mà không bao giờ quay xuống thì cắt mỗi độ cao đúng một lần.

::: figure fig:stb-one-crossing {fig=i2-10-one-crossing width=1}
Ammonia tự do và ammonia bị giữ, chồng lên nhau, với 0,010 mol/L nickel. Mép trên là tổng của chúng. Nó cắt đường 0,10 mol/L một lần, ở 0,0646 mol/L ammonia tự do.
:::

Vậy nhà hoá học không bao giờ phải hỏi trong nhiều nghiệm thì nghiệm nào là thật. Trong toán học, một phương trình bậc bảy có thể có bảy nghiệm. Chỉ một trong số đó là cốc dung dịch.

## Chia đôi khoảng {#sec:stb-halving}

Bây giờ là một phương pháp không cần ý tưởng gì, chỉ cần kiên nhẫn. Đáp số nằm giữa 0 và 0,10. Hãy thử điểm giữa. Tổng quá cao thì đáp số ở phía dưới, quá thấp thì ở phía trên. Nửa khoảng đã bị loại. Làm lại lần nữa.

::: figure fig:stb-halve {fig=i2-10-halve-the-gap width=1}
Tám lần thử cho 0,010 mol/L nickel và 0,10 mol/L ammonia. Mỗi lần thử chia đôi đoạn mà đáp số phải nằm trong đó. Sau lần thứ tám, đoạn này chỉ còn rộng 0,0004 mol/L.
:::

Bước nào cũng được lợi như nhau: hai lần. Mười bước thành 1000 lần, tức là thêm ba chữ số. Phương pháp này chậm, và nó không thể thất bại. Định luật ở trên cho biết vì sao.

::: example ex:stb-from-totals (Nickel 0,010 và ammonia 0,10 mol/L)
*Câu hỏi.* Còn bao nhiêu tự do, và trong dung dịch có những ion nào?

*Chia đôi* cho $[\ce{NH3}] = 0{,}0646$ mol/L.

*Các phần* ở nồng độ này, theo @der:stb-share-of-each, từ 0 đến 6 ammonia: 0,0, 0,9, 10,7, 37,0, 37,0, 13,4 và 0,9 phần trăm.

*Số trung bình.* $\bar n = 0{,}009 + 2 \times 0{,}107 + 3 \times 0{,}370 + 4 \times 0{,}370 + 5 \times 0{,}134 + 6 \times 0{,}009 = 3{,}54$.

*Thử lại.* Bị giữ: $0{,}010 \times 3{,}54 = 0{,}0354$. Tự do cộng bị giữ: $0{,}0646 + 0{,}0354 = 0{,}1000$. Đúng bằng lượng đã cho vào.

*Kết quả này nói gì?* Cứ mỗi ion nickel có mười phân tử ammonia, vậy mà trong một trăm ion chỉ một ion có đủ sáu. Ion có ba và ion có bốn đông như nhau, và cộng lại chúng chiếm ba phần tư.
:::

Đừng bỏ bước thử lại. Nó chỉ mất một dòng, và nó tìm ra chỗ sai trong các phần, trong số trung bình lẫn trong phép chia đôi.

::: figure fig:stb-free-total {fig=i2-10-free-against-total width=1 interactive=free-against-total}
Trong lượng ammonia đã cho vào, bao nhiêu vẫn tự do, với ba lượng nickel. Đường mảnh là trường hợp nickel không lấy gì cả. Trên màn hình, bạn kéo lượng nickel và lượng ammonia, các phần sẽ thay đổi theo. Đây là các con số để đọc, không phải dung dịch để pha.
:::

Khi có ít nickel, gần như toàn bộ ammonia vẫn tự do, và lời đoán nhanh "tự do bằng lượng tôi cho vào" là tốt. Với 0,0010 mol/L nickel, trong 0,10 còn 0,096 tự do. Khi có nhiều nickel, lời đoán ấy tồi. Vậy câu cần hỏi luôn là: *phối tử có nhiều hơn kim loại hẳn không?* Nếu có, bạn xong việc mà khỏi phải chia đôi.

Từ phương trình còn suy ra một điều nữa làm nhiều người bất ngờ. Thêm nước vào. Không có gì bị lấy đi, cả hai lượng chất vẫn như cũ. Nhưng khi cả hai nồng độ chỉ còn một phần mười, $\bar n$ giảm từ 3,54 xuống 1,82. (Ta tính với cùng các hằng số, coi như muối ammonium vẫn đặc như trước.) Một phức chất có thể rã ra chỉ vì nó loãng.

::: check chk:stb-more-or-less
Hãy nhìn bốn dòng của @fig:stb-check-totals. Với mỗi dòng, hãy nói lời khẳng định ở đó có đúng không, mà không dùng phép chia đôi.
:::

::: figure fig:stb-check-totals {fig=i2-10-check-more-or-less width=1}
Cho @chk:stb-more-or-less. Bốn dung dịch của nickel với ammonia, mỗi dung dịch kèm một lời khẳng định.
:::

## Các hằng số từ đâu ra {#sec:stb-how-measured}

Chúng ta đã đi từ các hằng số đến lượng tự do. Người đo thì đi ngược lại. Họ biết đã cho vào những gì, họ đo lượng tự do, rồi tính $\bar n$ theo @def:stb-mean-number. Làm như vậy cho nhiều dung dịch thì có một đường cong. Các hằng số là những con số làm cho đường tính ra nằm đúng trên đường đo được.

Vậy mọi thứ phụ thuộc vào một tài khéo: đo phối tử tự do mà không làm xáo trộn hỗn hợp.

Năm 1931, Bjerrum dùng chất khí. Trên một dung dịch ammonia, trong không khí có ammonia, và áp suất của nó tỉ lệ với ammonia *tự do* trong nước. (Đó là định luật Henry, @law:mix-henry.) Ammonia đang bị ion đồng giữ thì không có áp suất. Ông cho không khí đi qua dung dịch rồi đi qua acid, acid bắt lấy ammonia, và ông đo xem nó đã bắt được bao nhiêu. Với một trong những dung dịch loãng, việc này có thể tốn 250 lít không khí [@bjerrum1931].

Năm 1941, ông công bố một cách nhanh hơn, và nó trở thành cách thường dùng [@wikipediastability2026]. Phần lớn phối tử nhận proton cũng như nhận ion kim loại. Vậy acid là bạn ghép thứ hai của phối tử, và điện cực thuỷ tinh cho biết còn lại bao nhiêu acid. Nếu bạn biết phối tử giữ proton của nó chặt đến đâu, bạn có thể từ pH tính ra lượng tự do.

::: figure fig:stb-glass-electrode {fig=i2-10-glass-electrode-finds-beta width=1}
Kẽm(II) với en. Điểm: mười lăm dòng đầu của một bảng năm 1945, mỗi điểm lấy từ một số pH. Đường: tính từ ba hằng số, $\log K$ là 5,92, 5,15 và 1,86. Đường cong dừng chờ ở số hai, vì en thứ ba được giữ lỏng hơn hẳn [@bjerrum1945].
:::

Hãy nhìn đoạn nằm ngang. Đường cong lên đến hai, nghỉ, rồi lại lên. Không cần tính gì, bạn cũng thấy hằng số thứ ba cách xa hằng số thứ hai. Và hãy đếm: có mười lăm điểm mà chỉ có ba hằng số, nên đường này đã có thể trượt khỏi phần lớn các điểm. Nó không trượt, và đó là bằng chứng cho các bước.
