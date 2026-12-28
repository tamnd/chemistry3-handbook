---
title: Ánh sáng làm tác nhân
source: content/T3-green-chemistry/06-energy/04-light-as-a-reagent.md
source_hash: c6d4da23
translator: agent:vi-2026-12
reviewed_by: ""
---

Một photon không để lại muối. Nó không cần chai, và không ai phải mang nó ra ngoài. Ánh sáng có phải là tác nhân hoàn hảo không?

Nó có một điểm chung với tất cả các tác nhân khác. Người ta đếm nó theo mol, và mol thì có giá.

## Một mol ánh sáng {#sec:nrj-mole-of-light}

Ở 20 °C, chuyển động nhiệt có chừng 2,4 kJ cho mỗi mol phân tử ($RT$). Một photon của ánh sáng xanh lam, 450 nm, mang
$$ \frac{\qty{119627}{}}{450} = 266\ \text{kJ cho một mol} $$
đến một chỗ duy nhất (@eq:lin-photon). Chừng ấy gấp một trăm lần, mà chất lỏng quanh đó vẫn mát. *Đây* là điều ánh sáng làm được và thành bình thì không: đặt nhiều năng lượng vào một phân tử và để yên các phân tử bên cạnh.

::: figure fig:nrj-mole-of-light {fig=t3-06-mole-of-light width=1}
Năng lượng của một mol photon theo màu, do chúng tôi tính ra. Sóng ngắn là sóng đắt. Dấu chấm là cái đèn của @ex:nrj-lamp. Chuyển động nhiệt ở 20 °C sẽ là một đường ở 2,4 kJ, quá thấp để thấy ở đây.
:::

Hãy đọc đường cong của @fig:nrj-mole-of-light như một bảng giá. Ánh sáng đỏ 700 nm giá 171 kJ một mol, ánh sáng tím 400 nm giá 299. Ai làm được việc bằng ánh sáng đỏ thì mua mỗi photon với giá hơn một nửa một chút.

Nhưng không phải photon nào cũng làm được việc. [[quantum-yield>|Hiệu suất lượng tử]] $\Phi$ đếm số phân tử sản phẩm cho một photon đã hấp thụ. Tập A3 đã đếm các photon quay trở ra theo cùng cách ấy (@def:glw-quantum-yield). Nhiều phân tử hấp thụ một photon rồi lại mất nó dưới dạng nhiệt, và chẳng có gì xảy ra.

::: example ex:nrj-lamp (Cái đèn sau một kilôgam)
*Câu hỏi.* Một sản phẩm có khối lượng mol 150 g/mol. Phản ứng của nó cần một photon xanh lam 450 nm cho mỗi phân tử, nhân với số photon bị phí. Cái đèn biến một nửa dòng điện của nó thành ánh sáng, và toàn bộ ánh sáng đều bị hấp thụ. Một kilôgam tốn bao nhiêu kilôoát giờ, với $\Phi$ = 1; 0,1 và 0,01?

*Số mol.* $1000/150 = 6{,}67$ mol sản phẩm.

*Ánh sáng cho* $\Phi = 1$. $6{,}67\times 266$ kJ = 1,77 MJ.

*Điện.* Chia cho 0,50: 3,54 MJ. Một kilôoát giờ là 3,6 MJ, nên đây là 0,98 kWh.

*Các trường hợp khác.* Ở $\Phi = 0{,}1$ cần gấp mười lần số photon: 9,8 kWh. Ở 0,01 thì gấp một trăm lần: 98 kWh.

*Nhìn lại.* Ở $\Phi = 1$, ánh sáng tốn chưa đến một phần sáu việc sấy ở 10 phần trăm. Ở 0,01 là 350 MJ, và đó là dải dài nhất trong mọi bảng cân đối của chương này. Mà gần như toàn bộ chỗ ấy thành nhiệt trong bình, nên người ta phải trả lần thứ hai, để làm nguội.
:::

::: figure fig:nrj-lamp-account {fig=t3-06-lamp-account width=1}
Số kilôoát giờ cho một kilôgam theo hiệu suất lượng tử, tính cho ba hiệu suất của đèn. Cả hai trục đi theo bước mười lần, nên quy luật là một đường thẳng.
:::

Quy luật của @fig:nrj-lamp-account viết bằng kí hiệu, với hiệu suất $\eta$ của đèn, bước sóng $\lambda$ tính bằng nanômét và khối lượng mol $M$ tính bằng g/mol:
$$ W = \frac{\qty{119627}{}}{\lambda\,\Phi\,\eta\,M}\ \text{MJ cho một kilôgam.} $$ {#eq:nrj-lamp}

Cũng có một bất ngờ dễ chịu. Nếu photon chỉ khởi đầu một chuỗi phản ứng, thì một photon làm ra mười hay một trăm phân tử, và $\Phi$ lớn hơn 1. Khi ấy phần ánh sáng trên hoá đơn gần như không có gì. Vậy "một con đường dùng photon" có thể là con đường rẻ nhất hoặc đắt nhất. Tên gọi không cho biết là cái nào, còn $\Phi$ thì có.

## Ánh sáng vào sâu đến đâu? {#sec:nrj-how-deep}

Trong một cái bình trên hình vẽ, ánh sáng ở khắp nơi. Trong một cái bình thật thì không.

Một dung dịch hấp thụ ánh sáng tốt thì hấp thụ *sớm*. Mỗi lớp nuốt cùng một phần của những gì đến được nó (@sec:bee-law). Giả sử xentimét đầu tiên lấy 90 phần trăm. Khi ấy xentimét thứ hai lấy 90 phần trăm của phần còn lại, và sau nó chỉ còn 1 phần trăm.

::: figure fig:nrj-how-deep-light-goes {fig=t3-06-how-deep-light-goes width=1}
Phần ánh sáng còn lại ở mỗi độ sâu, tính cho một dung dịch hấp thụ 90 phần trăm trong mỗi xentimét. Bên trái là một cái ống 1 cm, bên phải là một cái bình 10 cm. Phần xám của bình là phần tối.
:::

Trong cái bình 10 cm, tám phần mười chất lỏng đứng trong bóng tối (@fig:nrj-how-deep-light-goes). Phần ấy vẫn được làm ấm, vẫn được khuấy, mà chẳng làm ra gì. Một cái nồi lớn hơn còn tệ hơn: thể tích của nó tăng nhanh hơn diện tích thành mà ánh sáng đi qua. Vì thế một con đường dùng photon, sáng rực trong cái ống trên bàn, không lớn lên bằng cách lấy một cái bình to hơn. Nó lớn lên nhờ *nhiều* ống mảnh hơn, nhờ bơm chất lỏng qua các ống, hoặc nhờ một cái đèn nằm bên trong.

Vậy người thiết kế một cái bình như thế có hai mong muốn kéo ngược nhau. Lớp mỏng thì để ánh sáng thoát ra phía sau. Lớp dày thì có phần tối. Trong @exr:nrj-best-width bạn tìm ra bề dày tốt nhất.

Vậy ánh sáng tiết kiệm được gì? Nó có thể tiết kiệm một cái bình nóng, một tác nhân để lại muối, hoặc cả một bước. Chương 3 đếm những thứ ấy. Cái mà tự nó không tiết kiệm được là nước ở phía sau phản ứng. Kilôgam ấy vẫn phải sấy khô.

::: figure fig:nrj-check-colour-or-yield {fig=t3-06-check-colour-or-yield width=1}
Cho câu hỏi 2. Số kilôoát giờ cho một kilôgam: hôm nay, và với hai cải tiến mà người ta chào bán. Các thanh vẽ đúng tỉ lệ và không ghi số.
:::

::: check chk:light-as-a-reagent
1. Một mol photon 600 nm là bao nhiêu kilôjun? Nó có làm được việc của @ex:nrj-lamp không, nếu phân tử chỉ hấp thụ ánh sáng xanh lam?
2. Trong @fig:nrj-check-colour-or-yield, một người bán chào một cái đèn 70 phần trăm thay cho 50. Một nhà hoá học chào hiệu suất lượng tử 0,2 thay cho 0,1. Thanh nào là của ai?
3. Một dung dịch hấp thụ 50 phần trăm ánh sáng trong mỗi xentimét. Sau 4 cm còn lại bao nhiêu? Cái bình này quá mỏng hay quá dày?
:::
