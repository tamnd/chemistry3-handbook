---
title: Một phân tử lấp đầy ô mạng
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/05-one-molecule-fills-the-cell.md
source_hash: 230b6113
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta trở lại với câu hỏi đầu tiên. Tệp của đường liệt kê 45 nguyên tử, còn ô mạng có 90. Bây giờ bạn đã biết cái câu làm ra phần còn lại. Hãy làm bằng tay điều mà máy tính làm.

## Phần phải được cho biết {#sec:rpt-asymmetric-unit}

::: definition def:rpt-asymmetric-unit (Đơn vị bất đối xứng) {lean="none: định nghĩa của một từ"}
**Đơn vị bất đối xứng** của một tinh thể là một phần nhỏ nhất mà từ đó các phép của nhóm không gian làm ra cả tinh thể. Không phép nào của nhóm đưa một điểm bên trong nó đến một điểm khác cũng bên trong nó. Danh sách nguyên tử trong một tệp là những gì có trong một [[asymmetric-unit|đơn vị bất đối xứng]].
:::

Vậy một tệp có ba phần: ô mạng, kí hiệu và đơn vị bất đối xứng. Phần còn lại là việc của máy. Nếu ai đó gửi cho bạn danh sách mà quên kí hiệu, bạn không dựng được tinh thể. Kí hiệu không phải là thứ trang trí cho tệp. Nó là một nửa thông tin, còn với muối thì gần như là tất cả.

::: figure fig:rpt-one-molecule-two-places {fig=m2-02-one-molecule-two-places width=1 interactive=one-molecule-two-places}
Ô mạng của sucrose ở 293 K [@cod3500015], không vẽ các nguyên tử hydrogen. Phân tử sẫm có trong danh sách. Phân tử nhạt do trục $2_1$ đi qua giữa ô làm ra từ phân tử ấy. Trục này làm đúng việc của trục đi qua gốc toạ độ, chỉ khác là bản sao rơi vào một ô khác.
:::

::: example ex:rpt-sucrose (Từ 45 nguyên tử đến 90, và một phép kiểm tra)
*Câu hỏi.* Ô mạng của sucrose có $a = 778{,}9$; $b = 874{,}3$; $c = 1088{,}3$ pm và $\beta = 102{,}76°$, thuộc nhóm $P2_1$ [@cod3500015]. Trong ô có bao nhiêu nguyên tử, và khối lượng riêng là bao nhiêu?

*Các phép.* $P2_1$ có hai phép trong mỗi ô: không làm gì, và @eq:rpt-two-one. Cả 45 nguyên tử đều nằm bên cạnh trục, nên mỗi nguyên tử có hai bản sao: 90 nguyên tử. Đó là hai phân tử.

*Một nguyên tử, bằng tay.* Nguyên tử oxygen đầu tiên trong danh sách nằm ở $(0{,}632;\ 0{,}349;\ 0{,}623)$. Phép xoắn đưa nó đến $(-0{,}632;\ 0{,}849;\ -0{,}623)$, và thêm bước của mạng thì đến $(0{,}368;\ 0{,}849;\ 0{,}377)$.

*Thể tích.* $V = a\,b\,c\,\sin\beta = 722{,}8\times 10^6$ pm³.

*Khối lượng.* Một phân tử ứng với 342,30 g/mol, hai phân tử ứng với 684,6. Vậy
$$ \varrho = \frac{2\times \qty{342.30}{}\ \mathrm{g/mol}}{\qty{722.8e6}{}\times \qty{6.022e-7}{}\ \mathrm{cm^3/mol}} = \qty{1.573}{}\ \mathrm{g/cm^3} . $$

*Nhìn lại.* Nếu quên phân tử thứ hai thì ta được 0,79 g/cm³, và đường sẽ nổi trên nước. Hãy thả một hạt đường vào cốc nước, và bạn thấy nó chìm. Vậy phép kiểm tra này đáng bỏ ra một phút.
:::

Trong tệp cũng có ghi một khối lượng riêng. Đừng vội tự hào khi con số của bạn khớp với nó. Các tác giả đã tính số của họ từ chính ô mạng ấy và danh sách ấy. Hai con số kiểm tra phép đếm của bạn, chứ không kiểm tra tinh thể. Muốn kiểm tra tinh thể thì cần một khối lượng riêng mà ai đó có được bằng cái cân.

## Một điểm nằm trên trục {#sec:rpt-special}

Với đường, mỗi dòng của danh sách cho số nguyên tử đúng bằng số phép. Không phải lúc nào cũng thế.

Hãy lấy một phép quay bậc 2 và đặt một quả bóng bên cạnh trục. Phép quay làm ra quả bóng thứ hai. Bây giờ hãy đẩy quả bóng thứ nhất từ từ về phía trục. Quả thứ hai tiến lại gần từ phía bên kia. Khi quả bóng nằm *trên* trục thì hai quả đã thành một (@fig:rpt-special-and-general).

::: figure fig:rpt-special-and-general {fig=m2-02-special-and-general width=1}
Một chữ thập gồm các mặt gương, nhìn từ trên xuống: tám phép. Quả bóng ở vị trí tổng quát có tám bản sao. Nằm trên mặt gương thì nó có bốn, và nằm trên trục thì có một. Số bản sao nhân với số phép giữ nó đứng yên lúc nào cũng bằng tám.
:::

Vị trí mà không có phép nào giữ yên, trừ phép "không làm gì", gọi là vị trí *tổng quát*. Vị trí nằm trên một trục, trên một mặt gương hay ở một tâm đối xứng gọi là vị trí *đặc biệt*. Phép xoắn và phép trượt gương không giữ yên điểm nào, vì chúng có phép đẩy. Vậy chúng không bao giờ làm ra vị trí đặc biệt.

Có một quy tắc để đếm. Cho ô mạng có $N$ phép, và $h$ phép trong số đó giữ yên điểm. Khi ấy điểm có
$$ m = \frac{N}{h} $$ {#eq:rpt-multiplicity}
bản sao trong ô mạng. Với vị trí tổng quát thì $h = 1$ và $m = N$.

::: derivation der:rpt-multiplicity (Số bản sao nhân số phép giữ yên)
Hãy lấy vị trí đầu tiên $p$ và một bản sao $q$ của nó. Có một phép $A$ đưa $p$ đến $q$. Những phép nào khác cũng làm được thế? Trước hết làm một phép giữ yên $p$, rồi làm $A$. Như vậy cũng đến $q$. Có $h$ phép loại này.

Còn phép nào nữa không? Cho $B$ đưa $p$ đến $q$. Khi ấy "làm $B$ trước, rồi làm ngược $A$" đưa $p$ trở về $p$, nên đó là một trong $h$ phép giữ yên. Vậy $B$ là một phép giữ yên rồi đến $A$, và nó đã được đếm rồi.

Vậy có $h$ phép đi đến mỗi bản sao. Cả $N$ phép được chia đều như thế cho $m$ bản sao, và $m\,h = N$.
:::

Muối cho thấy quy tắc này mạnh đến đâu. $Fm\bar 3m$ có 192 phép trong ô mạng. Một nguyên tử ở $(0,0,0)$ có 48 phép giữ yên, nên nó có $192/48 = 4$ bản sao: đỉnh và ba điểm giữa của các mặt. Tệp của muối chỉ cần hai dòng cho tám ion [@cod9003308].

Vị trí đặc biệt cũng lấy đi một thứ. Trên một trục, các con số bị cố định: nguyên tử ở $(0,0,0)$ không thể nhích sang bên một chút, vì khi ấy nó sẽ thành hai nguyên tử. Vậy một vị trí đặc biệt không có con số tự do nào, hoặc chỉ có một hay hai. Trong rutile, chỉ còn đúng một con số cho cả tinh thể.

::: example ex:rpt-rutile (Hai dòng thành sáu nguyên tử)
*Câu hỏi.* Tệp của rutile, $\mathrm{TiO_2}$, ở 25 °C có $a = 459{,}3$ và $c = 295{,}9$ pm, nhóm $P4_2/mnm$ với 16 phép, và hai dòng: Ti ở $(0,0,0)$ và O ở $(0{,}3051;\ 0{,}3051;\ 0)$ [@cod9004141]. Hãy dựng ô mạng.

*Titanium (titan).* Các phép chỉ đưa $(0,0,0)$ đến thêm một chỗ, $(\tfrac12,\tfrac12,\tfrac12)$. Vậy có 2 bản sao, và mỗi bản sao có 8 phép giữ yên.

*Oxygen.* Viết $x$ thay cho 0,3051. Các phép cho $(x,x,0)$, $(-x,-x,0)$, $(\tfrac12+x,\tfrac12-x,\tfrac12)$ và $(\tfrac12-x,\tfrac12+x,\tfrac12)$. Đó là 4 bản sao, mỗi bản sao có 4 phép giữ yên. Viết bằng số: $(0{,}305;\ 0{,}305;\ 0)$, $(0{,}695;\ 0{,}695;\ 0)$, $(0{,}805;\ 0{,}195;\ 0{,}5)$ và $(0{,}195;\ 0{,}805;\ 0{,}5)$.

*Tổng.* 2 Ti và 4 O. Đó là hai lần $\mathrm{TiO_2}$, nên $Z_\mathrm{f} = 2$. Thể tích là $a^2c = 62{,}42\times 10^6$ pm³, và khối lượng riêng là $2\times 79{,}87/(62{,}42\times 0{,}6022) = 4{,}249$ g/cm³.

*Con số duy nhất kia làm gì.* Hai nguyên tử oxygen trên đáy nằm trên đường chéo, cách titanium ở đỉnh $x\sqrt2\,a = 198{,}2$ pm. Bốn nguyên tử khác cách 194,7 pm. Nếu $x$ nhỏ hơn một chút thì hai nguyên tử kia đến gần hơn, còn bốn nguyên tử này lùi ra. Cả tinh thể chỉ có một cái núm này để vặn.
:::

::: figure fig:rpt-rutile-from-two-lines {fig=m2-02-rutile-from-two-lines width=1}
Rutile ở 25 °C [@cod9004141]. Bên trái: hai nguyên tử của danh sách. Ở giữa: ô mạng với mọi bản sao. Bên phải: vẫn ô ấy nhìn từ trên xuống, với sáu hàng xóm của titanium ở tâm. Hai trong sáu hàng xóm bị che dưới hai nguyên tử khác.
:::

Hãy nhìn xem chuyện gì vừa xảy ra. Tinh thể thì không có điểm dừng, còn ô mạng thì có sáu nguyên tử. Ba con số và một kí hiệu tả được tất cả: $a$, $c$, $x$ và $P4_2/mnm$. Đó là phần thưởng của tính đối xứng, và vì thế tệp của một chất rắn đơn giản mới ngắn như vậy.

::: check chk:one-molecule-fills-the-cell
1. Aspirin thuộc nhóm $P2_1/c$ với bốn phép, và tệp của nó liệt kê 21 nguyên tử, tất cả ở vị trí tổng quát. Trong ô mạng có bao nhiêu nguyên tử và bao nhiêu phân tử?
2. Nhóm của thạch anh có 6 phép. Tệp liệt kê Si, có 2 phép giữ yên, và O, có 1 phép giữ yên. Trong ô mạng có bao nhiêu nguyên tử, và bao nhiêu đơn vị công thức $\mathrm{SiO_2}$?
3. Một phân tử nằm trong $P2_1/c$, và tệp chỉ liệt kê một nửa số nguyên tử của nó. Hình dạng của phân tử phải có điều gì?
:::
