---
title: Nhiệt của một cái pin đang làm việc
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/04-the-heat-of-a-working-cell.md
source_hash: b096157a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ắc quy làm việc nặng thì ấm lên. Bao nhiêu trong hơi ấm ấy thuộc về phản ứng, và bao nhiêu thuộc về sự vội vàng? Chỉ phần thứ hai là bạn tiết kiệm được.

## Những vôn bị thiếu {#sec:ent-volts-missing}

Cho pin phát dòng điện $I$, và gọi $U$ là điện áp ở hai đầu của nó trong lúc làm việc. Mỗi giây có điện tích $I$ đi qua, và phản ứng cho $-\Delta H/(zF)$ jun với mỗi culông. Sợi dây mang đi $U$ jun với mỗi culông. Phần thiếu ở lại thành nhiệt.

::: derivation der:ent-heat-of-a-cell (Nhiệt trong mỗi giây) {lean="none: định luật thứ nhất cho một giây"}
*Phản ứng hoá học cho* mỗi giây $I\cdot\dfrac{-\Delta H}{zF} = I\,E_\mathrm{tn}$.

*Sợi dây lấy* mỗi giây $I\,U$.

*Định luật thứ nhất.* Pin giữ nguyên nhiệt độ, nên phần còn lại phải đi ra thành nhiệt: $I\,(E_\mathrm{tn} - U)$.

*Tách ra.* Thay $E_\mathrm{tn} = E - T\,\mathrm{d}E/\mathrm{d}T$ vào, lấy từ @eq:ent-thermoneutral:
$$ I\,(E_\mathrm{tn} - U) = I\,(E - U) - I\,T\,\frac{\mathrm{d}E}{\mathrm{d}T}. $$ {#eq:ent-two-parts}
:::

::: law law:ent-heat-of-a-cell (Nhiệt của một cái pin đang làm việc) {lean="none: một định luật của tự nhiên; đó là định luật thứ nhất của nhiệt động lực học cho một cái pin"}
Một cái pin giữ nguyên nhiệt độ và phát dòng điện $I$ ở điện áp $U$ thì cho ra nhiệt
$$ \dot q = I\,(E_\mathrm{tn} - U) $$ {#eq:ent-heat-of-a-cell}
vào căn phòng trong mỗi giây. Khi dòng điện bị đẩy ngược qua pin, nhiệt là $I\,(U - E_\mathrm{tn})$. Giá trị âm nghĩa là pin lấy nhiệt.
:::

Định luật này không hỏi bên trong xảy ra chuyện gì. Nó cần hai điện áp và một dòng điện, và nó đúng với mọi loại pin, miễn là một phản ứng duy nhất tạo ra cả dòng điện.

::: figure fig:ent-where-the-heat-is-made {fig=p7-06-where-the-heat-is-made width=1}
Các vôn của một cái pin đang làm việc nằm lại ở đâu. Hai phần là cái giá của sự vội vàng: ở các ranh giới và ở trong nước. Phần thứ ba là entropy của phản ứng, và nó đổi dấu khi dòng điện quay ngược. Hình vẽ, không theo tỉ lệ.
:::

@eq:ent-two-parts có hai phần khác nhau, và bạn nên tách bạch chúng:

- $I\,(E - U)$ là *cái giá của sự vội vàng*. Nó không bao giờ âm. Bạn trả nó cho một ranh giới phải làm nhanh (Chương 7), cho các ion phải đi bộ (Chương 1), và cho một đám đông đang thưa dần (Chương 9). Dòng điện nhỏ hơn làm nó nhỏ đi, và một cái pin tốt hơn cũng vậy.
- $-I\,T\,\mathrm{d}E/\mathrm{d}T$ là entropy của phản ứng. Không kĩ sư nào đổi được nó. Dòng điện quay ngược thì nó đổi dấu.

## Lạnh trước, ấm sau {#sec:ent-cool-first}

Lấy một pin chì có điện trở trong 0,010 ôm. (Điện trở này do chúng tôi tự nghĩ ra, và chúng tôi coi như mọi sự vội vàng đều nằm trong một điện trở này.) Khi ấy cái giá của sự vội vàng là $0{,}010\,I^2$, và phần entropy là $-0{,}0617\,I$, cả hai tính bằng oát. Một phần tăng theo bình phương của dòng điện, phần kia tăng theo chính dòng điện. Vậy lúc đầu entropy thắng, và về sau nó không còn cơ hội nào.

::: figure fig:ent-heat-with-current {fig=p7-06-heat-with-current width=1}
Nhiệt của một pin chì theo dòng điện, với điện trở trong 0,010 ôm. Dưới 6,2 A, pin lấy nhiều nhiệt hơn nó sinh ra. Một mô hình, số tính ra.
:::

::: example ex:ent-lead-with-current (Một cái pin, ba dòng điện)
*1 A.* $0{,}010 - 0{,}062 = \qty{-0.052}{W}$. Pin lấy nhiệt.

*6,2 A.* Hai phần ngang nhau. Pin như thế không ấm lên cũng không lạnh đi.

*50 A.* $25 - 3{,}1 = \qty{21.9}{W}$. Nếu pin nặng đến mức cần 1 kJ cho mỗi kelvin, thì mỗi phút nó ấm thêm 1,3 K.
:::

Ở 50 A, đó vẫn là một phần nhỏ bên cạnh 71 W công mà sợi dây nhận. Nhưng một khối ắc quy có nhiều cái pin, và những cái ở giữa chỉ có hàng xóm cũng ấm. Vì thế các khối lớn phải được làm mát, và Tập T15 sẽ tính việc đó.

::: figure fig:ent-slow-and-fast {fig=p7-06-slow-and-fast width=1}
Cùng một điện tích, một ampe giờ, lấy ra từ pin chì trong bài bằng ba dòng điện. Công và nhiệt của mỗi trường hợp. Tổng lúc nào cũng như nhau, vì phản ứng là một. Tính từ mô hình.
:::

@fig:ent-slow-and-fast nói lại điều đó một lần nữa. *Tổng* của công và nhiệt không phụ thuộc vào dòng điện. Dòng điện chỉ quyết định tổng ấy chia ra thế nào.

## Hơi ấm của một pin nhiên liệu {#sec:ent-fuel-cell}

Một cái pin có hydrogen và oxygen có 1,229 V lúc nghỉ và 1,481 V khi không có nhiệt. Giả sử nó làm việc ở 0,70 V. Với mỗi ampe, nó cho sợi dây 0,70 W và cho căn phòng $1{,}481 - 0{,}70 = \qty{0.78}{W}$.

Hãy tách phần nhiệt ra. Entropy chiếm $1{,}481 - 1{,}229 = \qty{0.25}{W}$, và không ai tiết kiệm được phần này. Sự vội vàng chiếm 0,53 W, và một cái pin tốt hơn tiết kiệm được một phần của nó.

::: figure fig:ent-fuel-cell-heat {fig=p7-06-fuel-cell-heat width=1}
Từng jun cho một culông trong một pin hydrogen, ở ba điện áp làm việc. Màu đậm: công. Ở giữa: cái giá của sự vội vàng. Màu nhạt: entropy của phản ứng. Cả chiều cao là 1,481 V. Tính cho 25 °C và nước lỏng.
:::

Người ta nói một cái pin như thế có "47 phần trăm". Người khác nói 57 phần trăm cho cùng cái pin ấy. Cả hai đều đúng. Những người đầu chia 0,70 cho 1,481, tức là toàn bộ nhiệt của phản ứng. Những người sau chia cho 1,229, tức là công lớn nhất. Hễ đọc một hiệu suất, hãy hỏi cái gì nằm dưới vạch chia.

## Điều vôn kế không nói được {#sec:ent-cannot-tell}

Bây giờ bạn biết nhiệt của cả cái pin. Trong hai điện cực của nó, cái nào ấm lên?

Các vôn không nói điều đó. Vôn kế thấy hai ranh giới cùng một lúc, và độ dốc của nó là entropy của *cả* phản ứng. Các bảng đúng là có ghi độ dốc cho một điện cực, so với một điện cực hydrogen ở cùng nhiệt độ. Nhưng ở đó đã có người quyết định rằng điện cực hydrogen có thế bằng 0 ở *mọi* nhiệt độ (@def:sit-hydrogen-scale). Vậy một nửa câu trả lời là một thoả thuận.

Hai điện cực quả thật có hai lượng nhiệt, và chúng là thật. Bạn sẽ phải đo chúng bằng một nhiệt kế ở mỗi điện cực. Đó là kiểu chuyện cũ của tập này: *cả cái pin* là một sự thật, còn một nửa của nó thì cần thêm một ý nữa.

::: check chk:the-heat-of-a-working-cell
1. Một cái pin có $E_\mathrm{tn} = \qty{1.13}{V}$ làm việc ở 1,00 V với 2,0 A. Mỗi giây nó cho bao nhiêu nhiệt?
2. Vì sao trong mô hình của chúng ta, cái giá của sự vội vàng tăng theo *bình phương* của dòng điện?
3. Pin chì trong bài có một điện trở trong khác, 0,005 ôm. Từ dòng điện nào trở lên thì nó cho nhiệt?
4. Một cái pin được nạp rồi phóng, với cùng một dòng điện nhỏ. Lúc phóng, phần entropy của nó sinh ra 5 kJ nhiệt. Lúc nạp thì phần ấy đã làm gì? Còn cái giá của sự vội vàng?
:::
