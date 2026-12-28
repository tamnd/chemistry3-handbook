---
title: Khi cánh cửa hẹp
source: content/O3-physical-organic-chemistry/09-the-curtin-hammett-principle/03-when-the-door-is-narrow.md
source_hash: d0e7fc5a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy xây tường bịt cánh cửa lại. 90 vị khách ở phòng A chỉ ra được qua cổng, và 10 vị khách ở phòng B chỉ ra được bằng cầu trượt. Sau vài phút, cầu trượt vắng người, còn cổng thì hoạt động suốt đêm. Cuối cùng, 90 người đứng ngoài cổng và 10 người đứng dưới cầu trượt. Tốc độ của hai lối ra quyết định người ta ra về *lúc nào*, chứ không quyết định ra *ở đâu*. Bây giờ thì đầu người mới có vai trò.

Vậy có hai giới hạn. Khi cửa rộng, các ngọn đèo quyết định, và khi cửa đóng, các phần quyết định.

::: figure fig:cuh-two-limits {fig=o3-09-two-limits width=1}
Hai giới hạn và trường hợp ở giữa, với câu hỏi mà mỗi trường hợp trả lời.
:::

## Ở giữa hai giới hạn {#sec:cuh-between}

Ở giữa thì xảy ra điều gì? Hãy lấy một mô hình có các con số. Hai hình dạng là 10 trên 1, nên $K = 0{,}10$. Lối ra của A có hằng số 0,10 mỗi giây, và lối ra của B có 10 mỗi giây. Nếu cửa rộng, tỉ số các sản phẩm là $0{,}10 \times 10/0{,}10 = 10$, nghiêng về B. Nếu cửa đóng, nó là 0,10, nghiêng về A. Hai giới hạn cách nhau một trăm lần.

Gọi $k_\mathrm{d}$ là hằng số của cánh cửa, theo chiều từ hình dạng hiếm sang hình dạng phổ biến. Khi ấy đường từ A sang B là $K k_\mathrm{d}$, bằng một phần mười, vì cân bằng phải giữ được. Chúng ta bắt đầu với các hình dạng ở cân bằng, rồi để mọi thứ chạy đến cùng.

::: derivation der:cuh-any-door (Tỉ số lúc cuối, với cánh cửa bất kì) {lean="none: hai phương trình cân bằng tuyến tính, giải trên trang"}
*Một.* Hãy theo dõi một hình dạng trong suốt lần chạy. Gọi $a$ là nồng độ của A cộng dồn qua mọi thời gian, $a = \int_0^\infty [\mathrm{A}]\,\mathrm{d}t$, và $b$ là số tương tự cho B. Lúc cuối, các sản phẩm là $k_\mathrm{A}a$ và $k_\mathrm{B}b$.

*Hai.* Lúc cuối không còn B. Lượng có lúc đầu, $[\mathrm{B}]_0$, và lượng đi vào qua cánh cửa, $Kk_\mathrm{d}\,a$, đã đi ra qua cánh cửa hoặc qua lối ra:
$$ [\mathrm{B}]_0 + Kk_\mathrm{d}\,a = (k_\mathrm{d} + k_\mathrm{B})\,b. $$

*Ba.* Với A cũng thế, lúc đầu có $[\mathrm{A}]_0$: $[\mathrm{A}]_0 + k_\mathrm{d}\,b = (Kk_\mathrm{d} + k_\mathrm{A})\,a$.

*Bốn.* Lần chạy bắt đầu ở cân bằng, nên $[\mathrm{B}]_0 = K[\mathrm{A}]_0$. Giải hai phương trình để tìm $b/a$ rồi nhân với $k_\mathrm{B}/k_\mathrm{A}$:
$$ \frac{[\mathrm{P_B}]}{[\mathrm{P_A}]} = K\,\frac{k_\mathrm{B}}{k_\mathrm{A}} \times \frac{k_\mathrm{d}(1 + K) + k_\mathrm{A}}{k_\mathrm{d}(1 + K) + k_\mathrm{B}}. $$ {#eq:cuh-any-door}

*Năm.* Hãy nhìn hai đầu. Nếu $k_\mathrm{d}$ lớn hơn nhiều so với cả hai lối ra, phân số bằng 1, và @eq:cuh-principle trở lại. Nếu $k_\mathrm{d} = 0$, phân số là $k_\mathrm{A}/k_\mathrm{B}$, và tỉ số là $K$: chính là các phần.
:::

::: example ex:cuh-narrow-door (Bốn cánh cửa)
*Mô hình. $K = 0{,}10$, $k_\mathrm{A} = 0{,}10$ và $k_\mathrm{B} = 10$ mỗi giây. Tỉ số lúc cuối là bao nhiêu với các cánh cửa 1, 10, 100 và 1000 mỗi giây?*

*Lời giải.* Với $k_\mathrm{d} = 1$, phân số là $(1{,}1 + 0{,}1)/(1{,}1 + 10) = 0{,}108$, và tỉ số là 1,1. Các cửa khác làm tương tự:

| Cánh cửa $k_\mathrm{d}$, 1/s | đóng | 1 | 10 | 100 | 1000 | rộng |
| --- | --- | --- | --- | --- | --- | --- |
| P~B~ trên P~A~ | 0,10 | 1,1 | 5,3 | 9,2 | 9,9 | 10 |

*Nhìn lại.* Phải so cánh cửa với lối ra *nhanh hơn*, 10 mỗi giây. Một cánh cửa nhanh gấp mười lần lối ra ấy đã cho 9,2 trong số 10 trọn vẹn. Bài viết tổng quát cũng có quy tắc áng chừng này: gấp mười lần là đủ [@wikipediacurtinhammett2026].
:::

::: figure fig:cuh-door-wide-to-closed {fig=o3-09-door-from-wide-to-closed width=1 interactive=door-by-door}
Mô hình. Tỉ số lúc cuối theo tốc độ của cánh cửa. Bên trái các phần quyết định, bên phải các ngọn đèo quyết định. Trên trang web, bạn chọn cánh cửa rồi theo dõi cả hai hình dạng và cả hai sản phẩm theo thời gian.
:::

Đây là câu trả lời cho điều bạn đoán ở đầu chương. Khi cánh cửa hẹp lại, lối ra của phòng *đầy* được lợi. Cầu trượt đã đưa hết vài vị khách trong phòng của nó ra ngoài, còn người mới thì đến quá chậm.

## Tỉ số trôi đi {#sec:cuh-drift}

Làm sao bạn nhận ra một cánh cửa hẹp, nếu bạn chỉ thấy các sản phẩm? Hãy theo dõi tỉ số trong lúc phản ứng chạy.

::: figure fig:cuh-middle-case-in-time {fig=o3-09-middle-case-in-time width=1}
Mô hình, với các con số của @ex:cuh-narrow-door. Tỉ số của toàn bộ sản phẩm đã tạo thành, theo thời gian. Cửa nào cũng bắt đầu ở 10, và chỉ cửa rộng ở lại đó.
:::

@fig:cuh-middle-case-in-time có một điều bất ngờ. Mọi đường cong bắt đầu ở cùng một điểm, 10 trên 1. Ở khoảnh khắc đầu tiên, các hình dạng vẫn còn cân bằng, dù cánh cửa thế nào, vì trước đó chúng đã cân bằng rồi. Phần nhân với tốc độ là đúng, và B thắng. Rồi B cạn dần. Với cửa rộng, nó được bù ngay, và không có gì thay đổi. Với cánh cửa 1 mỗi giây, tỉ số giảm xuống 6,5 sau một phần mười giây, xuống 1,8 sau một giây và xuống 1,1 lúc cuối.

Vậy một tỉ số *trôi đi* nói rằng cân bằng của các hình dạng bị xáo trộn, hoặc trong bình có một thứ khác đang thay đổi. Một tỉ số đứng yên thì phù hợp với cửa rộng. Nó không chứng tỏ điều đó, vì hai con đường xuất phát từ cùng một hình dạng cũng có tỉ số không đổi.

::: pitfall pit:cuh-one-late-sample (Một mẫu duy nhất lúc cuối)
Một tỉ số chỉ được đọc một lần, lúc cuối, không thể cho bạn biết mình đang ở giới hạn nào. Hãy lấy mẫu ở 5 %, 50 % và 100 %.
:::

## Bấm giờ cho cánh cửa {#sec:cuh-time-the-door}

Ba phép đo cho cánh cửa một con số, hoặc so nó với các lối ra.

::: figure fig:cuh-how-to-time-the-door {fig=o3-09-how-to-time-the-door width=1}
Ba cách hỏi xem cánh cửa nhanh đến đâu: làm hai pic nhập thành một, thay đổi lượng chất tham gia, và bắt đầu với một hình dạng tinh khiết khi lạnh.
:::

**Làm hai pic nhập lại.** Trong máy phổ NMR, hai hình dạng cho hai pic khi chúng đổi qua lại chậm, và một pic khi chúng đổi nhanh. Ở nhiệt độ mà hai pic bằng nhau nhập thành một, hằng số là $\pi\,\Delta\nu/\sqrt{2}$ (@law:exh-melting-rate). Với hai pic cách nhau 100 Hz, đó là 222 mỗi giây. Một phản ứng có chu kì bán huỷ một giờ có $1{,}9 \times 10^{-4}$ mỗi giây. Cánh cửa nhanh gấp một triệu lần, và bạn có thể yên tâm dùng nguyên lí.

**Thay đổi chất tham gia.** Lối ra thường cần thêm một chất tham gia, còn cánh cửa thì không. Khi chất ấy nhiều gấp đôi, cả hai lối ra chạy nhanh gấp đôi, còn cánh cửa vẫn như cũ. Nếu tỉ số các sản phẩm không nhúc nhích, cửa rộng. Nếu nó dời về phía các phần, cửa hẹp. Đây là phép thử rẻ nhất, vì nó không cần cái máy nào để bấm giờ.

**Bắt đầu với một hình dạng.** Đôi khi người ta có được một hình dạng ở dạng tinh khiết, chẳng hạn là một tinh thể được hoà tan khi lạnh. Nếu các sản phẩm giống như khi đi từ hỗn hợp, các hình dạng đã quên điểm xuất phát trước khi chúng phản ứng. Nếu không giống, các lối ra đã nhanh hơn cánh cửa.

::: check chk:when-the-door-is-narrow
1. @fig:cuh-check-wide-or-narrow có ba lần chạy. Ở lần nào cửa rộng? Ở lần nào cửa hẹp? Ở lần nào bạn không nói được?
2. Trong một lần chạy, tỉ số là 4 trên 1 khi có ít chất tham gia và vẫn 4 trên 1 khi chất ấy nhiều gấp mười. Từ đó suy ra điều gì?
3. Hai lối ra có 0,002 và 0,05 mỗi giây, và cánh cửa có 3 mỗi giây. Tỉ số lệch khỏi giới hạn cửa rộng bao nhiêu phần trăm? Lấy $K = 0{,}10$.
4. Hãy viết nốt câu này: "Phần của các hình dạng quyết định sản phẩm, nếu ______".
:::

::: figure fig:cuh-check-wide-or-narrow {fig=o3-09-check-wide-or-narrow width=1}
Mô hình. Tỉ số P~B~ trên P~A~ trong ba lần chạy, mỗi lần ở nhiều thời điểm.
:::
