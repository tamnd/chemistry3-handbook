---
title: Phanh
source: content/P4-chemical-kinetics/10-chains/05-brakes.md
source_hash: 31fc3a6d
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lượng rất nhỏ của đúng chất cần có thể giữ yên một dây chuyền. Một lượng rất nhỏ của một chất không đúng thì chẳng làm gì cả. Cái gì tạo nên sự khác nhau?

Hãy nhìn lại danh sách năm 1907. Cái phanh tốt nhất ở đó không phải là sản phẩm. Đó là iodine. Bodenstein và Lind cho thêm một ít, và phản ứng cần thời gian dài gấp bốn đến mười hai lần (@fig:whl-list). Họ chỉ có thể ghi lại điều đó. Với bánh xe, bạn đoán được lí do. *Phải có chuyện gì đó xảy ra với các hạt mang.* Nhưng với hạt nào? Lúc đầu Bodenstein và Müller nghĩ rằng iodine bắt các nguyên tử hydrogen. Năm 1926 Müller tìm ra một lí do khác. Iodine và bromine cho iodine bromide, $\ce{I2 + Br2 <=> 2IBr}$, và vì thế có ít nguyên tử bromine hơn [@hinshelwood1929, trang 88].

Có hai cách ghì một bánh xe. Bạn có thể quay nó ngược lại, như hydrogen bromide. Hoặc bạn có thể lấy mất hạt mang, và khi ấy cả dây chuyền không còn. @fig:whl-takes cho thấy cách thứ hai.

## Lấy mất hạt mang {#sec:whl-take}

::: figure fig:whl-takes {fig=p4-10-brake-takes-the-carrier width=1}
Một chất chống oxi hoá trong dầu. Hạt mang lấy của nó một nguyên tử hydrogen và trở thành một phân tử, và phân tử ấy không còn là hạt mang nữa. Bây giờ chất chống oxi hoá là một gốc tự do, nhưng là một gốc lười: nó không đi tiếp với dây chuyền.
:::

::: definition def:whl-inhibitor (Chất ức chế) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **chất ức chế** là một chất làm phản ứng chậm lại ngay với một lượng nhỏ. Trong một dây chuyền, nó làm việc ấy bằng cách phản ứng với một hạt mang, và cái đi ra không đưa dây chuyền đi tiếp. Nó bị dùng hết trong việc này.
:::

(Người ta cũng dùng từ này cho enzyme, ở đó một phân tử chặn mất chỗ làm việc. P2 có một mục về chuyện ấy. Ở đây nói về dây chuyền.)

Vì sao một lượng rất nhỏ là đủ? Vì nó đấu với các hạt mang chứ không đấu với chất tham gia. Trong khí của năm 1907 có một hạt mang cho 860 000 phân tử bromine. Và một hạt mang mất đi không phải là một phân tử sản phẩm mất đi. *Đó là hai trăm vòng không bao giờ xảy ra.* Dây chuyền càng dài thì phanh càng mạnh.

O1 có dầu bị hỏng trong không khí (@sec:rad-oil), với vitamin E là cái phanh của nó (@def:rad-antioxidant). Năm 1924 Christiansen nói rằng nói chung một lượng rất nhỏ có thể tác dụng theo cách này, và ba năm sau Bäckström thử điều đó [@semenov1956, trang 494]. Ông lấy những phản ứng chạy được cả trong bóng tối và với ánh sáng. Với ánh sáng ông đếm được số vòng cho mỗi gói, và có đến mười nghìn vòng hay hơn nữa. Vậy đó là những dây chuyền. Nếu một cái phanh cắt đứt các dây chuyền thì chính những cái phanh ấy cũng phải ghì phản ứng trong bóng tối, và ghì với cùng mức độ. Đúng như thế [@hinshelwood1929, trang 170 và 171].

## Rồi nó chờ {#sec:whl-waits}

Có một điều lạ xảy ra với một dây chuyền có chất ức chế. Nó không chạy chậm từ đầu đến cuối. Trong một thời gian gần như không có gì, rồi nó chạy với tốc độ cũ, như thể chưa ai động đến nó (@fig:whl-trace).

::: figure fig:whl-trace {fig=p4-10-trace-stops-it width=1}
Sản phẩm theo thời gian của một dây chuyền tự đặt ra, khi không có phanh và khi có một lượng rất nhỏ chất phanh. Thời gian chờ là 30 phút. Sau đó đường này dốc bằng đường kia. Tính với các con số của @ex:whl-wait.
:::

Thời gian trước chỗ uốn trong @fig:whl-trace được gọi là *thời gian cảm ứng*. Trong thời gian này, các lần khởi đầu vẫn diễn ra như mọi khi. Mỗi hạt mang mới gặp một phân tử chất ức chế và bị bắt, và một phân tử chất ức chế mất đi. Khi phân tử cuối cùng đã bị dùng hết thì hạt mang tiếp theo được tự do.

Vậy thời gian chờ không liên quan gì đến tốc độ của dây chuyền. Nó đếm các *lần khởi đầu*:
$$ t_\mathrm{wait} = \frac{[\mathrm{In}]_0}{2r_\mathrm{i}}, $$ {#eq:whl-wait}
nếu một lần khởi đầu cho hai hạt mang và mỗi phân tử chất ức chế lấy một hạt trong số đó. Ở đây $t_\mathrm{wait}$ là thời gian chờ và $[\mathrm{In}]_0$ là lượng chất ức chế lúc đầu. @fig:whl-waiting vẽ đường thẳng này.

::: example ex:whl-wait (Ba mươi phút từ một lượng gần như bằng 0)
Một dây chuyền tự đặt ra trong dung dịch có $r_\mathrm{i}$ = $\qty{1.0e-9}{mol/(L.s)}$. Khi tự do, nó chạy với tốc độ $\qty{2.0e-7}{mol/(L.s)}$, nên độ dài dây chuyền là 200. Bạn cho vào $\qty{3.6e-6}{mol/L}$ một chất ức chế.

*Nó chờ bao lâu?* $3{,}6 \times 10^{-6}/(2 \times 1{,}0 \times 10^{-9})$ = 1800 s, tức là 30 phút.

*Lượng rất nhỏ này lớn chừng nào?* Nếu có 1 mol/L chất tham gia phản ứng thì đó là một phân tử trong 280 000.

*Trong lúc chờ, phản ứng chậm chừng nào?* Chúng tôi chọn cho "hạt mang gặp chất ức chế" cùng một hằng số như cho "hạt mang gặp hạt mang", $\qty{1.0e7}{L/(mol.s)}$. Lúc đầu số hạt mang chỉ bằng 0,6 phần trăm của số lúc tự do, và phản ứng chạy với 0,6 phần trăm tốc độ của nó. Khi chất ức chế ít đi, phần này tăng lên chậm chạp, rồi trong vài phút nó tăng đến tốc độ đầy đủ.
:::

::: figure fig:whl-waiting {fig=p4-10-waiting-time-counts width=0.8}
Thời gian chờ theo lượng chất phanh. Một đường thẳng đi qua 0. Độ dốc của nó là một chia cho tốc độ mà các hạt mang ra đời. Tính với @eq:whl-wait.
:::

Hãy lật ngược điều này lại, và cái phanh trở thành một dụng cụ đo. Bạn không thấy được một lần khởi đầu. Nhưng bạn đếm được một chất ức chế bị dùng hết nhanh chừng nào, và đó *chính là* số hạt mang đã ra đời. Một thời gian chờ nửa giờ với một lượng rất nhỏ đã biết đo được tốc độ ẩn $r_\mathrm{i}$, và với @eq:whl-chain-length bạn có độ dài dây chuyền. Không ai phải nhìn thấy một gốc tự do nào.

Điều này cũng giải thích chai dầu trong tủ bếp. Nó còn tốt trong nhiều tháng, rồi trong một thời gian ngắn thì hỏng. Dầu không đổi ý. Cái phanh của nó đã cạn. Từ bên ngoài bạn không thấy gì cả, nên một chai hôm nay còn thơm có thể đã gần hết thời gian chờ của nó.

## Có phải là một chất xúc tác mang dấu trừ? {#sec:whl-not-minus}

Người ta hay nói rằng một chất ức chế là một "chất xúc tác âm". Bài báo năm 1907 cũng có một từ như thế, *tự xúc tác âm*, cho sản phẩm làm chậm chính phản ứng của nó. Nhưng hãy so hai thứ ấy trong @fig:whl-wrong.

::: figure fig:whl-wrong {fig=p4-10-wrong-brake width=1}
Bên trái, một chất xúc tác: nó đi vào, giúp, rồi lại đi ra. Bên phải, một chất ức chế: nó đi vào, bắt một hạt mang và hết tác dụng. Cuối cùng thì cạn.
:::

Một chất xúc tác trở lại sau mỗi vòng, nên một ít chất ấy có thể làm việc mãi. Một chất ức chế dây chuyền thì bị tiêu hao. Nó cho bạn *thời gian*, và lượng của nó nói bao nhiêu thời gian. (Hydrogen bromide của năm 1907 là loại thứ ba. Nó không phải là cái bẫy, vì nó trả lại một nguyên tử bromine. Nó làm chậm mà không bao giờ làm dừng hẳn.)

::: check chk:brakes
1. Bạn lấy chất ức chế gấp đôi trong @ex:whl-wait, và số lần khởi đầu cũng gấp đôi. Thời gian chờ là bao lâu?
2. Vì sao một chất ức chế tốt cho một dây chuyền dài lại làm được rất ít với một phản ứng không có dây chuyền?
3. Sau thời gian chờ, đường trong @fig:whl-trace dốc bằng đường tự do. Bạn sẽ thấy gì nếu chất ức chế đã tiêu hao vẫn còn là một cái phanh?
4. @fig:whl-check-brake có ba lần chạy của cùng một dây chuyền, mỗi lần với một chất khác. Chất nào là cái bẫy, chất nào quay bánh xe ngược lại, và chất nào không làm gì?
:::

::: figure fig:whl-check-brake {fig=p4-10-check-brake width=1}
Dành cho câu hỏi 4 của phần tự kiểm tra. Lần chạy tự do là đường gạch trong mỗi hình. Tự đặt ra.
:::
