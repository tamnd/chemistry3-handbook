---
title: Có bao nhiêu?
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/08-chains-and-branches/06-how-many.md
source_hash: e00353d2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn gọi tên được mọi alkane mà bạn có thể gặp. Một cái tên tốt còn làm được nhiều hơn điều bạn nhờ nó. Nếu mỗi phân tử có một tên thì hai hình vẽ cùng tên là một phân tử, và một danh sách tên không có chỗ lặp. Vậy tên là dụng cụ để đếm.

## Năm hexane, không có hexane thứ sáu {#sec:chn-five}

Làm sao tìm ra mọi alkane có sáu carbon? Vẽ bừa thì chẳng mấy chốc bạn có bốn hay năm cái, rồi không biết mình đã xong chưa. Phải có kế hoạch. Hãy bắt đầu với mạch dài nhất có thể có, và mỗi bước cho nó ngắn đi một carbon. Những carbon bị lấy ra quay lại làm nhánh (@fig:chn-hexane-search).

::: figure fig:chn-hexane-search {fig=f4-08-hexane-search width=1}
Đi tìm các hexane, từ mạch sáu carbon đến mạch ba carbon. Mỗi vị trí chỉ tính một lần, đếm từ đầu cho số nhỏ hơn.
:::

::: example ex:chn-five-hexanes (Mọi alkane có sáu carbon)
*Mạch sáu carbon.* Không còn thừa gì: hexane.

*Mạch năm carbon.* Còn thừa một carbon. Ở vị trí 1 hay 5, nó sẽ làm mạch dài thêm. Vị trí 4 chính là vị trí 2 đếm từ đầu kia. Vậy có hai: 2-methylpentane và 3-methylpentane.

*Mạch bốn carbon.* Còn thừa hai carbon. Nếu là một nhóm ethyl ở vị trí 2 thì chúng tạo ra một mạch năm carbon, mà những chất ấy ta đã có. Nếu là hai nhóm methyl thì cả hai ở 2, hoặc ở 2 và 3: 2,2-dimethylbutane và 2,3-dimethylbutane.

*Mạch ba carbon.* Còn thừa ba carbon, và chỉ carbon ở giữa mới mang được chúng. Nó có hai tay để trống. Ở đây không có gì.

*Tổng.* $1 + 2 + 2 = 5$, và @fig:chn-five-hexanes có đủ năm chất.
:::

::: figure fig:chn-five-hexanes {fig=f4-08-five-hexanes width=1}
Năm hexane. Chấm xanh lục là mạch chính, chấm xanh lam là các nhánh.
:::

Nếu bạn muốn dùng tay mà tìm ra năm chất ấy, @lab:chn-count-hexanes làm điều đó với đất nặn. Danh sách này đầy đủ vì kế hoạch không bỏ bước nào: alkane nào cũng có một mạch dài nhất, và ta đã xét mọi độ dài. Khi có người đưa cho bạn chất thứ sáu, hãy hỏi tên của nó (@fig:chn-sixth).

::: figure fig:chn-sixth {fig=f4-08-sixth-is-a-repeat width=1}
Hai hình vẽ trông như mới. Dải màu phủ lên mạch dài nhất, và tên thì đã có trong danh sách.
:::

## Hydrogen không để ý đến nhánh {#sec:chn-hydrogens}

Cả năm hexane đều có 14 hydrogen, có nhánh hay không cũng vậy. Ở Chương 5, bạn tìm ra $2n + 2$ từ bốn tay của mỗi carbon. Đây là một cách nhìn khác, và nó cho thấy vì sao nhánh không thay đổi gì.

::: derivation der:chn-two-n-plus-two (Alkane có 2n + 2 hydrogen)
*Bắt đầu.* Methane có một carbon và bốn hydrogen, mà $4 = 2 \times 1 + 2$.

*Một bước.* Lấy một alkane bất kì, chọn một hydrogen bất kì của nó và đặt một nhóm $\ce{CH3}$ vào chỗ ấy. Một hydrogen đi, ba hydrogen đến. Vậy phân tử thêm một carbon và hai hydrogen, tức là $\ce{CH2}$, dù bạn làm ở chỗ nào (@fig:chn-hydrogen-count).

*Mọi alkane.* Có phải alkane nào cũng làm được theo cách này không? Hãy đi lùi. Mạch không có vòng thì có đầu mút, mà đầu mút là một nhóm $\ce{CH3}$. Thay nó bằng một hydrogen, và còn lại một alkane ít hơn một carbon. Cứ thế, bạn về đến methane.

*Đếm.* Từ methane đến một alkane có $n$ carbon là $n - 1$ bước, mỗi bước hai hydrogen: $4 + 2(n - 1) = 2n + 2$.
:::

::: lean der:chn-two-n-plus-two
**Máy tính đã kiểm tra điều này.** Lean đi một con đường khác với bài viết. Nó cho các carbon nối với nhau theo bất cứ kiểu nào không có vòng, mỗi carbon bốn liên kết và mỗi hydrogen một liên kết. Liên kết nào cũng có hai đầu. Đếm mọi đầu ấy thì số hydrogen là $2n + 2$. Cách này không cần bước đi lùi nào. Lean cũng kiểm tra trường hợp có vòng: khi phải mở một liên kết mới hết vòng thì ít đi hai hydrogen, và mỗi vòng nữa lại bớt hai. Còn việc carbon có bốn liên kết và hydrogen có một thì được đưa vào như có sẵn, vì đó là điều rút ra từ thực nghiệm.
:::

::: figure fig:chn-hydrogen-count {fig=f4-08-hydrogen-count width=1}
Ba bước từ methane. Bước cuối đặt carbon mới vào giữa mạch, và số thêm vào vẫn như thế.
:::

Suy luận này dùng điều kiện không có vòng ở chỗ nào? Ở bước đi lùi. Vòng không có đầu mút, nên bạn không biết bắt đầu tháo từ đâu. Quả thật, một vòng có ít hơn hai hydrogen.

## Mười carbon, hai mươi carbon {#sec:chn-growth}

Năm hexane, chín heptane, 18 octane. @fig:chn-growth đi tiếp đến hai mươi carbon. Chúng tôi đếm bằng một chương trình ngắn. Hai nhà hoá học Henze và Blair đã tính ra cũng những con số ấy bằng tay vào năm 1931 [@henze1931]. Hai danh sách khớp nhau, trừ một lỗi in trong bài báo cũ. Ở @lab:chn-1931, bạn có thể tự tìm ra lỗi ấy.

::: figure fig:chn-growth {fig=f4-08-growth width=1}
Số alkane theo số carbon. Mỗi vạch của thang đo gấp mười lần vạch ngay dưới nó.
:::

::: example ex:chn-growth (Nó tăng nhanh thế nào?)
*Hai con số.* Có 75 alkane mười carbon và 366 319 alkane hai mươi carbon.

*Số lần gấp.* $366\,319 / 75 = 4884$ sau mười bước.

*Cho mỗi carbon.* Một số $f$ nhân mười lần thì được $f^{10} = 4884$, vậy $f = 4884^{1/10} = 2{,}34$.

*Nhìn ở cuối dãy.* Từ 19 đến 20 carbon, số lần gấp là $366\,319 / 148\,284 = 2{,}47$. Vậy càng về sau, dãy số tăng càng nhanh hơn một chút.
:::

Thế là đã rõ dự đoán của bạn ở trang đầu. Nó cũng cho biết vì sao không ai có một cái giá để đủ mọi chất ấy. Phần lớn trong 366 319 chất chưa từng được làm ra, và cũng chẳng ai có lí do gì để làm. Tên của chúng thì đã có sẵn. Hãy viết một cái tên đúng của một trong số đó rồi gửi cho một người lạ ở châu lục khác. Cả hai sẽ vẽ ra cùng một phân tử, dù chưa ai trong hai người từng thấy chất ấy.

Phép đếm này có một giới hạn. Nó đếm các cách nối nguyên tử, và không hỏi có đủ chỗ cho chúng hay không. Nếu quá nhiều nhánh chen chúc quanh một liên kết, phân tử có thể căng đến mức không tồn tại được. Phép đếm không biết gì về chuyện ấy.

## Một nhánh làm thay đổi điều gì {#sec:chn-boiling}

Các đồng phân là những chất khác nhau, và bạn đo được điều đó. @fig:chn-boiling có nhiệt độ sôi của năm hexane [@rossini1947]. Chúng có cùng các nguyên tử và cùng khối lượng, thế mà chất đầu và chất cuối cách nhau 19 độ.

::: figure fig:chn-boiling {fig=f4-08-boiling-of-hexanes width=1}
Nhiệt độ sôi của năm hexane ở áp suất một atmosphere, xếp hàng theo số nhánh.
:::

Trong nhóm này, nhiều nhánh hơn thì nhiệt độ sôi thấp hơn. Một phân tử duỗi dài nằm sát dọc theo láng giềng và chạm vào chúng suốt cả chiều dài. Một phân tử gọn thì chạm ít hơn, nên cần ít năng lượng hơn để kéo nó ra khỏi chất lỏng. Nhưng hãy nhìn hàng giữa: hai phân tử, mỗi phân tử một nhánh, mà cách nhau ba độ. Số nhánh chỉ cho ta một hướng để đoán, còn vị trí của nhánh cũng có tiếng nói.

Độ dài của mạch quan trọng hơn các nhánh. Nhà máy lọc dầu tách dầu thô dựa vào chính điều đó, và @fig:chn-fuels cho thấy trong những thứ bạn quen biết có bao nhiêu carbon.

::: figure fig:chn-fuels {fig=f4-08-candle-and-fuel width=1}
Số carbon trong phân tử của năm hỗn hợp [@wikipediafuels2026]. Đây là những khoảng thường gặp, và chúng chồng lên nhau.
:::

Mỗi thứ trong số này là hỗn hợp của hàng trăm chất, trong đó có cả những chất có vòng. Chữ "xăng" gọi tên một công dụng. Nó không có cấu trúc, và không thể cho nó một tên hệ thống nào.

Vậy sao một pentane lại là một octane được? Trụ bơm đếm mọi carbon, còn chai đếm mạch. Cả hai chữ lấy từ cùng một dãy số. Chính động cơ mới là bên để ý đến nhánh: phân tử có nhánh với mạch năm carbon chống kích nổ tốt, còn heptane không có nhánh thì chống rất kém. Trên trụ bơm chỉ có chỗ cho một từ, nên phải bỏ cấu trúc ra ngoài, và cấu trúc nằm trong cái tên.

::: check chk:chn-count
1. Để tìm mọi alkane có năm carbon, bạn phải xét những độ dài mạch nào? Hãy gọi tên tất cả.
2. Có người vẽ được bốn alkane $\ce{C5H12}$. Bạn biết ngay điều gì?
3. Một alkane có 30 hydrogen. Nó có bao nhiêu carbon? Để trả lời, bạn có cần biết về các nhánh không?
4. Khi đun ấm từ từ một hỗn hợp cả năm hexane, bạn chờ đợi chất nào sôi trước? Vì sao nghĩ "sôi hết chất ấy rồi mới đến chất khác" là sai?
5. Số alkane có 16 carbon là 10 359. Hãy ước lượng số alkane có 17 carbon với số lần gấp là 2,4, và so sánh với 24 894.
:::
