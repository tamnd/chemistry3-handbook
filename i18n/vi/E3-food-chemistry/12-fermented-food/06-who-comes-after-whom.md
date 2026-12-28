---
title: Ai đến sau ai
source: content/E3-food-chemistry/12-fermented-food/06-who-comes-after-whom.md
source_hash: a6ff1251
translator: agent:vi-2026-12
reviewed_by: ""
---

Bắp cải thái nhỏ, một ít muối và một cái thùng đậy kín. Không ai cho giống khởi động vào. Bốn tuần sau là dưa bắp cải, chua và giòn, và trong đó một loài vi khuẩn chiếm đa số. Ngày đầu, hầu như không tìm thấy nó. Nó đã thắng bằng cách nào?

## Lúc đầu là một đám đông {#sec:mbc-a-crowd}

Trên lá bắp cải có nhiều loài vi khuẩn sống. Vài loài trong đó làm ra lactic acid. Trong một nghiên cứu, lúc đầu có 2500 con loại này trong một mililít nước dưa, và ba ngày sau là 250 triệu [@gaudioso2022].

::: example ex:mbc-doublings (Chúng đã nhân đôi bao nhiêu lần?)
*Số vi khuẩn trong một mililít đi từ $10^{3{,}4}$ đến $10^{8{,}4}$ trong 72 h. Nó đã nhân đôi bao nhiêu lần, và mỗi lần nhân đôi mất bao lâu?*

Nó tăng $10^{8{,}4-3{,}4} = 10^5$ lần. Nếu nó đã nhân đôi $n$ lần thì $2^n = 10^5$, và

$$ n = \frac{5}{\lg 2} = \frac{5}{\qty{0.301}{}} = \qty{16.6}{} . $$

Trung bình, một lần nhân đôi mất $72/16{,}6 = \qty{4.3}{h}$.

*Kiểm tra.* Nhân đôi mười lần thì được khoảng một nghìn lần, và $10^3 \times 10^3$ sẽ cần hai mươi lần. 16,6 nằm dưới số ấy, đúng như phải thế. Có những vi khuẩn mọc nhanh hơn và có những vi khuẩn mọc chậm hơn. Con số này là trung bình của tất cả.
:::

Muối kéo nước có đường ra khỏi lá đã thái, và nó chặn nhiều vi khuẩn không ưa muối. Vật nặng ở trên và nước dưa giữ cho không khí ở ngoài. Vậy những loài thắng trước là những loài không cần không khí, chịu được một ít muối và mọc nhanh.

## Nhóm nào cũng tự làm hỏng chỗ của mình {#sec:mbc-each-group}

::: figure fig:mbc-who {fig=e3-12-who-comes-after-whom width=1}
Bắp cải trong năm tuần. Ở trên là pH: các chấm đặc đo ở một nhà máy [@gaudioso2022]. Ở dưới là ba nhóm vi khuẩn, tính bằng phần của cả đám đông: một mô hình mà chúng tôi vẽ theo lời kể của hai nghiên cứu [@gaudioso2022; @zabat2018].
:::

*Những ngày đầu.* Nhiều loài vi khuẩn mọc cạnh nhau. Trong nghiên cứu ấy, có một họ vi khuẩn mà không ai muốn thấy trong thức ăn. Nó chiếm 24 % ở ngày thứ nhất và 10 % ở ngày thứ hai. Acid đã đẩy nó ra.

*Những tuần đầu.* *Leuconostoc mesenteroides* mọc nhanh. Nó không đi con đường nào trong hai con đường đơn giản. Từ một glucose, nó làm ra mỗi thứ một phân tử:

$$ \ce{C6H12O6 -> C3H6O3 + C2H5OH + CO2} $$ {#eq:mbc-mixed}

Một lactic acid, một cồn, một carbon dioxide. Khí đuổi chỗ không khí cuối cùng ra. Acid hạ pH từ 5,7 ở ngày thứ nhất xuống 3,8 ở ngày thứ bảy.

*Đoạn cuối.* Bây giờ thì quá chua cho chính Leuconostoc. *Lactiplantibacillus plantarum* thay chỗ nó. Loài này chậm hơn, và nó chịu được nhiều acid hơn. pH xuống 3,6 và ở yên đó từ tuần thứ ba [@gaudioso2022].

::: definition def:mbc-succession (Sự kế tiếp của vi sinh vật) {lean="none: một định nghĩa"}
**Sự kế tiếp của vi sinh vật** là một dãy các nhóm nối nhau, trong đó mỗi nhóm làm thức ăn đổi khác theo cách khiến nhóm sau sống ở đó tốt hơn chính nó.
:::

Không nhóm nào tính trước điều này. Nhóm thứ nhất không nhường chỗ cho nhóm thứ hai. Nó làm ra chất thải, và chất thải ấy chặn kẻ làm ra nó sớm hơn là chặn kẻ khác.

Nhưng vì sao acid chặn được một tế bào? Hãy nhìn phần chưa tách (@eq:mbc-unsplit). Ở pH 5,7, chỉ 1,4 % lactic acid không có điện tích. Ở pH 3,6 thì là 65 %. Phân tử không có điện tích lọt qua lớp màng của tế bào. Bên trong, pH ở gần 7. Ở đó nó tách ra, H⁺ ở lại bên trong, và tế bào phải tốn năng lượng để bơm H⁺ ra ngoài. Một tế bào chỉ kiếm được hai ATP từ một phân tử đường thì không trả nổi khoản ấy lâu.

## Vì sao nó kết thúc {#sec:mbc-why-it-ends}

Sự kế tiếp kết thúc khi không còn ai sống được bằng những gì có ở đó. Trong bắp cải, đường ít dần, acid nhiều dần, và ở pH 3,6 thì cả nhóm cuối cùng cũng ngừng mọc.

"Kết thúc" không có nghĩa là "xong mãi mãi". Nếu không khí vào, nấm mốc hay nấm men có thể mọc trên mặt. Nó dùng hết acid, pH lên, và những loài khác có thể đến. Cái thùng kín và độ chua của thức ăn phải đi cùng nhau. Mất một trong hai thì một dãy mới bắt đầu.

Vì vậy, quy tắc không làm theo đứng ở ngay đầu chương này. Chúng tôi cố ý bỏ ra ngoài lượng muối, độ ấm và số ngày. Chỉ cần một trong số đó thay đổi một chút là nhóm khác có thể thắng, và không ai nhìn thấy sự khác nhau ấy.

## Cũng dãy ấy trong các thức ăn khác {#sec:mbc-same-row}

Hãy xem lại cả chương với khái niệm này, và bạn sẽ thấy một dãy trong gần như mọi thức ăn.

| Thức ăn | Trước hết | Rồi đến | Nhóm đầu để lại gì |
| ------------- | ---------------- | -------------------- | ------------------------ |
| Phô mai có lỗ | vi khuẩn lactic | vi khuẩn propionic | lactate |
| Nước tương | nấm mốc | vi khuẩn lactic, rồi nấm men | đường và amino acid; rồi pH thấp hơn |
| Giấm | nấm men | vi khuẩn giấm | cồn |
| Bắp cải | nhiều loài | Leuconostoc, rồi plantarum | pH thấp hơn, không còn không khí |

Trong nhà máy, dãy ấy không để cho may rủi. Với sữa chua, bia và nhiều loại phô mai, người ta cho giống khởi động vào, nhiều đến mức không loài nào khác đến lượt.

::: check chk:mbc-row
1. Trong @fig:mbc-who, nhóm ở giữa giảm sau tuần thứ hai, dù vẫn còn một ít đường. Vì sao?
2. pH sẽ ra sao nếu có nấm mốc mọc trên mặt?
3. Vì sao nhà máy sữa dùng giống khởi động, dù sữa tự nó cũng chua?
4. Một gam glucose đi con đường của @eq:mbc-mixed. Bao nhiêu mol khí được làm ra?
:::

**Nhìn lại.** Trong một cái thùng không có giống khởi động, các nhóm đến nối nhau. Mỗi nhóm làm chỗ ấy đổi khác cho đến khi nó không còn hợp với chính mình. Dãy kết thúc khi acid quá mạnh với nhóm cuối cùng. Đến đây bạn đã có cả ba cái lọ của đầu chương: một ca làm trong sữa, ba ca trong nước tương, một ca trong bia.
