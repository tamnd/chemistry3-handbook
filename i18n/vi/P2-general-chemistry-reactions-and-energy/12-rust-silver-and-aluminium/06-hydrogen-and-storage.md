---
title: Điện trong bồn chứa
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/06-hydrogen-and-storage.md
source_hash: c93e4a91
translator: agent:vi-2026-12
reviewed_by: ""
---

Vào một đêm nhiều gió, các tua bin gió làm ra nhiều điện hơn mức người ta dùng. Vào buổi tối sau một ngày lặng gió thì lại quá ít. Bạn không thể nhét electron vào túi mà cất đi. Ở @sec:ele-full-of-charge bạn đã thấy chỉ một điện tích nhỏ cũng gây ra chuyện gì. Nhưng một thứ đứng *trên cao* thì cất được. Một nhà máy tách nước trong lúc gió thổi, giữ hydrogen trong bồn, rồi cho nó đi xuống trở lại khi người ta cần. Đây là việc của nhà máy chứ không phải của căn bếp, vì hydrogen lẫn với không khí chỉ cần một tia lửa rất nhỏ là nổ.

Hai cái ống trong một cái chậu thì quá chậm. Trong [máy điện phân]{.idx} ở @fig:cor-electrolyser, hai kim loại đều xốp và áp sát vào một màng ngăn, một lớp mỏng chỉ cho ion hydrogen đi qua. Ion chỉ phải đi một quãng ngắn, và hai chất khí vẫn ở riêng.

::: figure fig:cor-electrolyser {fig=p2-12-electrolyser width=0.9}
Một máy điện phân có màng ngăn, không theo tỉ lệ. Nước nhường electron ở bên trái. Hydrogen của nó đi qua màng ở dạng ion, còn electron đi vòng qua nguồn điện, và chúng gặp nhau ở bên phải.
:::

::: example ex:cor-hydrogen (Một kilôgam hydrogen)
Bao nhiêu năng lượng đi vào 1 kg hydrogen?

Đó là $1000/2{,}016 = \qty{496}{mol}$, và mỗi phân tử nhận hai electron, vậy
$$ Q = 2 \times \qty{496}{mol} \times \const[5]{F} = \qty{9.57e7}{C}, $$
tức là 26 600 A h. Ở điện áp nhỏ nhất 1,23 V, đó là 32,7 kWh. Ở 1,8 V thì là 47,9 kWh.
:::

Vậy mọi chuyện phụ thuộc vào điện áp. Điện tích thì đã cố định bởi phép đếm electron, như với nhôm.

## Thêm dòng điện thì thêm vôn {#sec:cor-overvoltage}

Sao không cho bình làm việc ở 1,23 V và trả mức ít nhất? Bạn biết câu trả lời từ Chương 6. Ở trạng thái cân bằng, hai chiều nhanh như nhau và chẳng có gì được làm ra. Muốn có tốc độ thì phải rời cân bằng, và ở đây bạn trả cho việc ấy bằng vôn. Phần trả thêm này gọi là [quá thế]{.idx}, và @fig:cor-overvoltage cho thấy nó tăng lên ra sao.

::: figure fig:cor-overvoltage {fig=p2-12-overvoltage width=0.85}
Điện áp theo dòng điện qua mỗi xentimét vuông màng ngăn. Chấm tô kín là nơi các bình năm 2022 làm việc, các chấm rỗng là mục tiêu [@doe2026]. Đường cong là một mô hình đơn giản mà chúng tôi vẽ qua chấm tô kín, không phải kết quả đo.
:::

Phần trả thêm gồm hai khoản. Khoản thứ nhất là cái giá ở hai bề mặt, chủ yếu ở phía oxygen. Ở đó bốn electron phải ra đi và hai nguyên tử phải tìm được nhau. Khoản này vọt lên ngay rồi hầu như không tăng nữa: trong mô hình của chúng tôi, dòng điện lớn gấp mười thì tốn thêm 0,06 V. Chất xúc tác tốt hơn làm khoản này nhỏ đi. Khoản thứ hai là điện trở thông thường. Dòng điện gấp đôi thì tốn gấp đôi.

Vậy nhà máy có quyền lựa chọn. Nó có thể làm chậm mà mất ít, hoặc làm nhanh mà mất nhiều. Nhà máy làm chậm thì cần nhiều bình hơn để có cùng lượng hydrogen, mà bình thì tốn tiền. Điểm của năm 2022 nằm ở 2,0 A cho mỗi xentimét vuông và 1,9 V. Mức ít nhất bằng 65 phần trăm của số ấy. Bạn thấy đấy, một con số về hiệu suất của một bình như thế chẳng nói được mấy nếu không ai cho biết dòng điện.

## Đi và về {#sec:cor-there-and-back}

Buổi tối, ta muốn lấy điện lại. Trong pin nhiên liệu, hydrogen và oxygen lại đi xuống cái thang, mỗi thứ ở kim loại của mình, và electron đi qua những ngọn đèn của ta. Bây giờ chính những vôn trả thêm ấy lại bị hụt đi. Một pin có thể cho 1,23 V thì cho ít hơn ngay khi bạn lấy dòng điện ra. @fig:cor-store-and-return ghép hai chặng đường lại.

::: figure fig:cor-store-and-return {fig=p2-12-store-and-return width=1}
Từ 100 kWh điện sang hydrogen rồi quay về. Hydrogen được tính theo lượng nhiệt nó toả ra khi cháy thành hơi nước. Các phần là 61 phần trăm cho cả một nhà máy điện phân năm 2022 [@doe2026], và 60 phần trăm cho một pin nhiên liệu tốt [@doe2015].
:::

Nhân hai phần ấy với nhau: $0{,}61 \times 0{,}60 = 0{,}37$. Trong 100 kWh của đêm nhiều gió, buổi tối bạn nhận lại 37. Một nghiên cứu về lưới điện cũng cho 37 phần trăm trong trường hợp thường gặp, và 48 phần trăm nếu cả hai máy đều tốt hết mức có thể [@lu2022]. Chúng tôi chưa tính công nén khí vào bồn, nên một nhà máy thật có thể còn kém hơn.

Như thế có phải là lỗ không? Còn tuỳ bạn so với cái gì. Nếu không làm vậy mà tua bin phải đứng im suốt đêm ấy thì 37 vẫn hơn là không có gì. Mà cái bồn là một thứ đơn giản. Muốn cất nhiều gấp đôi thì nhà máy cần một cái bồn to hơn, chứ không cần thêm bình. Cho một đêm thì ắc quy tốt hơn, cho một tháng tối trời thì có thể cái bồn thắng.

Cũng có cách dùng hydrogen mà chẳng cần quay về. Hãy nhìn phương trình này:
$$ \ce{Fe2O3(s) + 3H2(g) -> 2Fe(s) + 3H2O(g)} $$
Ở nhiệt độ phòng nó hơi lên dốc, chừng 56 kJ, nhưng hơi nước là chất khí và entropy của nó lớn. Trong lò nóng thì nó xảy ra. Nó lấy oxygen ra khỏi quặng mà không cần chút carbon nào, và khói là hơi nước. Đó cũng là gỉ sắt đang trên đường về nhà.

Vòng tròn của chương này khép lại ở đây. Sắt tự rơi xuống thành gỉ, trong một giọt nước có hai đầu. Bạn có thể làm nó chậm lại bằng một lớp phủ, hoặc cho nó một kim loại chịu rơi trước. Và nếu chịu trả giá thì bạn đi lên lại được. Cái giá gồm hai phần. Phần thứ nhất là số electron, và không ai thay đổi được. Phần thứ hai là số vôn, và ở đó vẫn còn giành thêm được nhiều.

::: check chk:storage
1. Một bình làm hydrogen làm việc ở 1,6 V thay cho 1,9 V. Nó tiết kiệm được bao nhiêu phần năng lượng?
2. Một nhà máy làm ra lượng hydrogen gấp đôi mỗi giờ cũng trong những bình cũ. Vì sao bây giờ mỗi kilôgam tốn nhiều điện hơn?
3. Trong pin nhiên liệu, hydrogen ở anode hay ở cathode?
4. Bạn cất 100 kWh và nhận lại 37. 63 kia đi đâu?
:::
