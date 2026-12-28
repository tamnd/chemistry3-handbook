---
title: Bước đầu của một dây chuyền
source: content/P9-photochemistry/10-bonds-that-break/04-first-step-of-a-chain.md
source_hash: ea523eb8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nửa số cặp đã khép lại, những phân tử khác đã được làm dịu, và chỉ còn ít gốc tự do. Câu chuyện hết ở đây chăng? Với một dây chuyền, đây là lúc bắt đầu.

## Ánh sáng chỉ ở cửa {#sec:ktn-door}

Chlorine (clo) là một chất khí màu vàng lục. Liên kết của nó tốn 243 kJ/mol [@cox1989], và ánh sáng đến 493 nm có chừng ấy. Một photon cho hai nguyên tử chlorine. Trong methane (metan) hoặc trong hydrogen, mỗi nguyên tử mở đầu một dây chuyền: nó lấy một nguyên tử hydrogen, còn lại một gốc mới, và gốc này lấy một nguyên tử chlorine của phân tử kế tiếp (@sec:rad-wheel). Người ta đã tìm thấy đến một triệu phân tử hydrogen chloride (hiđro clorua) cho một photon [@wikipediaquantumyield2026]. Hydrogen với chlorine nổ trong ánh sáng, và vì vậy chúng tôi chỉ kể về nó.

::: figure fig:ktn-door {fig=p9-10-light-only-at-the-door width=1}
Một photon và những gì đến sau nó. Ở cửa, photon mở một phân tử chlorine. Sau cánh cửa, mỗi vòng quay trao tiếp electron độc thân. Ở đó không cần ánh sáng, và màu của photon đã bị quên.
:::

Ở đây, ánh sáng có tiếng nói ở đâu, và ở đâu thì không?

*Nó quyết định có bao nhiêu dây chuyền bắt đầu.* Nhiều photon hơn, nhiều lần bắt đầu hơn.

*Nó không quyết định gì về một vòng quay.* Gốc ở vòng quay thứ 500 không biết dây chuyền của mình đã bắt đầu bằng ánh sáng tím, ánh sáng xanh lam hay bằng nhiệt. Giả sử photon lớn hơn mức cần, 342 kJ/mol ở 350 nm. Khi đó hai nguyên tử sinh ra với 99 kJ/mol thừa, và chúng bay nhanh. Sau vài lần va chạm, phần này đã thành nhiệt, và chúng giống mọi nguyên tử chlorine khác.

*Nó không trả tiền cho sản phẩm.* Năng lượng đi ra vẫn nằm trong các chất ban đầu suốt từ trước (@ex:qyd-a-million).

Vậy một dây chuyền có hai câu hỏi riêng. Ai mở cửa, và mở thường xuyên đến đâu? Đó là quang hoá học. Mỗi dây chuyền chạy bao lâu? Đó là động học, và P4 đã trả lời (@def:whl-chain-length).

## Sau khi ánh sáng đã tắt {#sec:ktn-after-the-light}

Nếu ánh sáng chỉ có tiếng nói ở cửa thì các dây chuyền phải chạy tiếp trong tối. Đúng là thế. Năm 1949, Ronald Norrish và George Porter in bản báo cáo đầu tiên về một cách quan sát những thứ như vậy. Một ánh chớp mạnh tạo ra nhiều gốc tự do cùng một lúc. Rồi trời tối, và người ta có thể xem các gốc làm gì [@norrish1949; @norrish1967]. Cũng chính Norrish ấy đã cho hai lối của ketone cái tên của chúng. Phương pháp này lớn lên từ đó ra sao, @sec:jum-norrish-and-porter kể lại.

::: figure fig:ktn-dark {fig=p9-10-dark-after-the-flash width=1}
Một ánh chớp dài một phần nghìn giây ở thời điểm 0, rồi bóng tối: một mô hình. Trên: các gốc tự do còn lại. Dưới: sản phẩm mà mỗi gốc của ánh chớp đã làm ra cho đến lúc ấy. Sản phẩm còn tăng rất lâu sau khi ánh sáng đã tắt.
:::

Điều gì kết thúc nó? Các gốc tìm thấy nhau từng đôi một. Lúc đầu có nhiều gốc, và các cặp thường gặp. Về sau, một gốc phải tìm rất lâu, và suốt thời gian ấy nó làm ra sản phẩm.

::: example ex:ktn-dark (Mười giây trong bóng tối)
*Câu hỏi.* Một ánh chớp để lại $n_0 = 1{,}0 \times 10^{-9}$ mol/L gốc tự do. Một gốc làm ra 1000 phân tử sản phẩm trong một giây. Các gốc kết thúc theo cặp với $k_\mathrm{e} = 1{,}0 \times 10^{9}$ L/(mol s). (Các con số là tự nghĩ ra, nhưng độ lớn của chúng thì thường gặp.) Mỗi gốc đã làm ra bao nhiêu sản phẩm sau mười giây trong tối?

*Các gốc.* Mỗi lần gặp nhau lấy đi hai gốc, vậy $n = n_0/(1 + 2k_\mathrm{e}n_0t)$. Đây là định luật bậc hai (@law:fad-any-order). Ở đây $2k_\mathrm{e}n_0 = 2{,}0$ trong một giây. Sau nửa giây còn lại một nửa số gốc, sau mười giây còn một trong 21.

*Sản phẩm.* Cộng những gì mỗi gốc làm ra trong lúc nó sống, 1000 trong một giây. Điều đó cho
$$ \frac{1000}{\qty{2.0}{}} \ln(1 + \qty{2.0}{}\,t) $$
cho mỗi gốc của ánh chớp, với $t$ tính bằng giây. Với mười giây, đó là $500 \times \ln 21 = 1522$ phân tử.

*Nhìn lại.* Ánh chớp kéo dài 0,001 s. Trong thời gian này, một gốc làm ra *một* phân tử. Tất cả các phân tử khác sinh ra trong tối. Và tổng này không có điểm cuối: logarit tăng mãi, chỉ là mỗi lúc một chậm hơn. Trong một bình thật, một thứ khác sẽ chặn những gốc cuối cùng, đó là thành bình hoặc một chút oxygen.
:::

## Vì sao điều này đáng kể với một chiếc ghế {#sec:ktn-counts-for-a-chair}

Dây chuyền là một cái đòn bẩy. Nếu mỗi photon làm đứt được thứ gì đó kéo theo một nghìn phân tử, thì một hiệu suất nhỏ ở cửa cũng đủ cho một hư hại lớn. Nó cũng cho bạn biết phải đứng ở đâu khi muốn chặn việc ấy. Bạn có thể gác cửa, hoặc bạn có thể bắt các gốc ở phía sau cửa. Và đóng cửa thì không chặn được những dây chuyền đang chạy.

Nhưng cái đòn bẩy có một mặt yếu. Khi có nhiều ánh sáng hơn, nhiều gốc sống cùng một lúc hơn, và chúng tìm thấy nhau sớm hơn. Vậy các dây chuyền ngắn lại, và tốc độ chỉ tăng theo căn bậc hai của ánh sáng (@law:whl-square-root-of-light). Ánh sáng gấp bốn lần cho sản phẩm gấp hai lần, *nếu* các dây chuyền kết thúc theo cặp. Trong một chất dẻo rắn, nhiều dây chuyền kết thúc theo cách khác, và khi đó định luật này không còn đúng nguyên như thế.

::: check chk:ktn-door
1. Hai bình có cùng một phản ứng dây chuyền nhận cùng một số photon. Một bình nhận ánh sáng 480 nm, bình kia 360 nm. Có bình nào làm ra nhiều sản phẩm hơn không?
2. Người ta tắt đèn, và sản phẩm còn tăng trong vài giây. Một người bạn nói: "Vậy chắc các phân tử đã tích trữ ánh sáng." Bạn trả lời gì?
3. Trong một dây chuyền kết thúc theo cặp, một ánh chớp mạnh gấp đôi để lại số gốc gấp đôi. Mỗi gốc làm ra nhiều sản phẩm hơn hay ít hơn?
4. Người ta thêm một chất bắt gốc, trung bình sau một mili giây nó lấy đi mỗi gốc. Khi đó một gốc trong ví dụ của ta làm ra bao nhiêu phân tử?
:::
